"""Static preparation validator. Never deploys, executes examples or queries a cluster."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

import jsonschema
import yaml
from openapi_spec_validator import validate_spec

ROOT = Path(__file__).resolve().parent.parent
counts = {'markdown':0,'localLinks':0,'yamlDocuments':0,'jsonFiles':0,'contractExamples':0,'policyCases':0,'runtimeScenariosSpecified':0}
failures = []

def require(ok, message):
    if not ok:
        failures.append(message)

def check_refs(value, file):
    if isinstance(value, dict):
        if '$ref' in value:
            uri, _, fragment = value['$ref'].partition('#')
            if uri.startswith(('http:', 'https:')):
                return
            target = (file.parent / uri).resolve() if uri else file
            require(target.is_file(), f'{file}: missing schema file {uri}')
            if target.is_file():
                parsed = json.loads(target.read_text(encoding='utf-8'))
                try:
                    for part in fragment.strip('/').split('/') if fragment else []:
                        parsed = parsed[part.replace('~1','/').replace('~0','~')]
                except (KeyError, TypeError):
                    failures.append(f'{file}: unresolved ref {value["$ref"]}')
        for child in value.values():
            check_refs(child, file)
    elif isinstance(value, list):
        for child in value:
            check_refs(child, file)

for path in sorted(ROOT.rglob('*')):
    if not path.is_file() or any(p in {'.git','.venv','__pycache__','.validation','node_modules'} for p in path.relative_to(ROOT).parts):
        continue
    if path.suffix in {'.md','.json','.yaml','.yml','.py','.sql','.txt'}:
        text = path.read_text(encoding='utf-8')
        require(not re.search(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\b(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}|\bAKIA[A-Z0-9]{16}\b', text), f'{path}: credential-shaped content')
    if path.suffix=='.md':
        counts['markdown']+=1
        # These specs use standard inline links without nested-parenthesis targets.
        for target in re.findall(r'\]\(([^\s)]+)(?:\s+[^)]*)?\)', text):
            if target.startswith(('https://','http://','mailto:','#')):
                continue
            target = unquote(target.split('#')[0]).strip('<>')
            require((path.parent/target).resolve().exists(), f'{path}: broken local link {target}')
            counts['localLinks']+=1
    elif path.suffix in {'.yaml','.yml'}:
        documents = list(yaml.safe_load_all(path.read_text(encoding='utf-8')))
        counts['yamlDocuments']+=len([d for d in documents if d is not None])
        if '.github/workflows' in path.as_posix():
            wf = yaml.load(path.read_text(encoding='utf-8'), Loader=yaml.BaseLoader)
            require('on' in wf and 'jobs' in wf, f'{path}: invalid workflow shape')
            require(wf.get('permissions')=={'contents':'read'}, f'{path}: preparation workflow has unexpected permissions')
            for job in wf.get('jobs',{}).values():
                for step in job.get('steps',[]):
                    if 'uses' in step:
                        require(bool(re.search(r'@[0-9a-f]{40}$',step['uses'])),f'{path}: action is not SHA-pinned')
        for d in documents:
            if isinstance(d,dict) and 'apiVersion' in d:
                require('kind' in d, f'{path}: document missing kind')
                if not str(d['apiVersion']).startswith('kustomize.config.'):
                    require('metadata' in d, f'{path}: Kubernetes document missing metadata')
                require(d.get('kind')!='Secret', f'{path}: Secret-value manifests are not allowed in preparation examples')
                if d['kind'] in {'Role','ClusterRole'}:
                    for rule in d.get('rules',[]):
                        require(set(rule.get('verbs',[])) <= {'get','list','watch'}, f'{path}: example RBAC exceeds read permissions')
                        require('*' not in rule.get('resources',[]) and 'secrets' not in rule.get('resources',[]),f'{path}: broad/sensitive RBAC resource')
    elif path.suffix=='.json':
        value = json.loads(path.read_text(encoding='utf-8'))
        counts['jsonFiles']+=1
        if path.name.endswith('.schema.json'):
            jsonschema.Draft202012Validator.check_schema(value)
            check_refs(value,path)

contract = ROOT/'contracts/openapi.json'
if contract.exists():
    spec = json.loads(contract.read_text(encoding='utf-8'))
    validate_spec(spec, base_uri=contract.as_uri())
    check_refs(spec,contract)
    operations=[]
    for route, methods in spec['paths'].items():
        require(not any(x in route for x in ['/apply','/exec','/secrets']),f'Unexpected direct action path {route}')
        for method,op in methods.items():
            operations.append(op['operationId'])
            require(op.get('security')==[{'bearerAuth':[]}],f'{route}: missing authentication')
            require(op.get('x-stability-level')=='draft',f'{route}: preparation claims released stability')
            params=op.get('parameters',[])
            require(set(re.findall(r'\{([^}]+)\}',route)) <= {p['name'] for p in params if p['in']=='path'},f'{route}: missing path parameters')
            if method=='post':
                require(any(p['name']=='Idempotency-Key' and p['required'] for p in params),f'{route}: missing idempotency contract')
    require(len(operations)==len(set(operations)),'Duplicate operationId')
    counts['apiOperations']=len(operations)
    domain = json.loads((ROOT/'contracts/domain.schema.json').read_text(encoding='utf-8'))
    projected=json.loads(json.dumps(domain['$defs']).replace('#/$defs/','#/components/schemas/'))
    require(spec['components']['schemas']==projected,'OpenAPI/domain schema drift')
    for example in json.loads((ROOT/'examples/index.json').read_text(encoding='utf-8')):
        value=json.loads((ROOT/example['path']).read_text(encoding='utf-8'))
        example_schema={**domain,'$ref':'#/$defs/'+example['schema']}
        jsonschema.Draft202012Validator(example_schema,format_checker=jsonschema.FormatChecker()).validate(value)
        counts['contractExamples']+=1
    policy = json.loads((ROOT/'fixtures/policy-cases.json').read_text(encoding='utf-8'))
    require(len({p['id'] for p in policy})==len(policy),'Duplicate policy fixture')
    for case in policy:
        e,i=case['egress'],case['ingress']
        combined='denied' if 'denied' in (e,i) else 'unknown' if 'unknown' in (e,i) else 'conditional' if 'conditional' in (e,i) else 'allowed'
        require(case['expectedDecision']==combined,f'Inconsistent policy directions: {case["id"]}')
        require(bool(case['given'] and case['evidenceRequirement']),f'Incomplete policy case {case["id"]}')
    counts['policyCases']=len(policy)
    scenarios=json.loads((ROOT/'fixtures/runtime-scenarios.json').read_text(encoding='utf-8'))
    require(all(s['status']=='notExecuted' for s in scenarios),'Runtime scenario incorrectly marked executed')
    require(len({s['id'] for s in scenarios})==len(scenarios),'Duplicate runtime scenario')
    counts['runtimeScenariosSpecified']=len(scenarios)

backlog=ROOT/'backlog/items.json'
if backlog.exists():
    items=json.loads(backlog.read_text(encoding='utf-8'))
    seen=set()
    for item in items:
        require(set(item['dependsOn'])<=seen,f'Backlog dependencies must precede {item["id"]}')
        require(item['id'] not in seen, f'Duplicate backlog ID {item["id"]}')
        require(item['status']=='planned',f'Unimplemented work marked complete {item["id"]}')
        seen.add(item['id'])
    counts['backlogItems']=len(items)

if failures:
    print('\n'.join(failures),file=sys.stderr)
    sys.exit(1)
print(json.dumps({'status':'passed','counts':counts,'runtimeExecuted':False},indent=2))
