#!/usr/bin/env python3
"""Trayectoria Matemática backlog importer. Default: read-only GitHub preview."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
from pathlib import Path

REPO = 'Ivanov1979/trayectoria-matematica-next'
ROOT = Path(__file__).resolve().parent.parent
COUNTS = [6,8,6,5,6,7,16,9,7,12,7,10,7,5,8,7]
ID = re.compile(r'^(EP-\d{2}|US-\d{2}\.\d{2})(?=\s|$)')

def gh(*args):
    return subprocess.run(['gh', *args], cwd=ROOT, check=True, text=True, stdout=subprocess.PIPE).stdout

def api(path, *args):
    return json.loads(gh('api', '--hostname', 'github.com', f'repos/{REPO}/{path}', *args))

def pages(path):
    return [item for page in api(path, '--paginate', '--slurp') for item in page]

def require(ok, message):
    if not ok:
        raise ValueError(message)

def documents():
    result = {}
    base = ROOT / 'docs/backlog'
    for i, count in enumerate(COUNTS, 1):
        epic = f'EP-{i:02}'
        result[epic] = (base / epic / 'epic.md', None)
        for j in range(1, count+1):
            key = f'US-{i:02}.{j:02}'
            result[key] = (base / epic / f'{key}.md', epic)
    require(set(base.rglob('*.md')) == {p for p,_ in result.values()}, 'Unexpected or missing Markdown paths')
    docs = {}
    for key,(path,parent) in result.items():
        body = path.read_text(encoding='utf-8-sig')
        require(bool(body.strip()), f'Empty document: {path}')
        require(len(body)<=65536, f'Issue body exceeds GitHub limit: {path}')
        docs[key] = dict(path=str(path.relative_to(ROOT)), parent=parent, body=body, sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    return docs

def inventory(docs):
    found = {}
    for item in pages('issues?state=all&per_page=100'):
        if 'pull_request' in item:
            continue
        match = ID.match(item['title'])
        if item['number']==25:
            require(item['state']=='closed' and match and match[1]=='EP-04', 'Known duplicate #25 changed; review manually')
            continue
        if not match:
            continue
        key = match[1]
        require(key in docs, f'Unexpected backlog ID: {key}')
        require(key not in found, f'Duplicate issue ID: {key}')
        found[key] = item
    return found

def plan(docs, found):
    children = {}
    for key,item in found.items():
        if docs[key]['parent'] is None:
            for child in pages(f"issues/{item['number']}/sub_issues?per_page=100"):
                require(child['number'] not in children, 'Duplicate parent relationship')
                children[child['number']] = key
                match = ID.match(child['title'])
                require(match and match[1] in docs and docs[match[1]]['parent']==key, f'Unexpected child #{child["number"]} under {key}')
    create, attach = [], []
    for key,doc in docs.items():
        if key in found:
            item = found[key]
            doc['title'] = item['title']
            if item['state']=='closed':
                print(f'Preserving closed issue #{item["number"]}: {key}')
        else:
            heading = doc['body'].splitlines()[0].strip().lstrip('#').strip()
            match = ID.match(heading)
            require(match and match[1]==key and len(heading)>len(key), f'Invalid title heading: {doc["path"]}')
            doc['title'] = heading
            create.append(key)
        if doc['parent'] and (key not in found or children.get(found[key]['number'])!=doc['parent']):
            attach.append(key)
    return create, attach

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args=parser.parse_args()
    docs=documents()
    actual=json.loads(gh('repo','view','--json','nameWithOwner'))['nameWithOwner']
    require(actual.lower()==REPO.lower(), f'Wrong repository: {actual}')
    found=inventory(docs)
    create,attach=plan(docs,found)
    manifest=[dict(id=k, **{a:b for a,b in d.items() if a!='body'}, issue_number=found[k]['number'] if k in found else None) for k,d in docs.items()]
    (ROOT/'docs/backlog/backlog.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Validated {len(docs)} documents; existing {len(found)}; create {len(create)}; attach {len(attach)}')
    for key in create: print('CREATE',docs[key]['title'])
    for key in attach: print('ATTACH',key,'->',docs[key]['parent'])
    if not args.apply:
        print('DRY RUN: no GitHub changes. Local backlog.json generated.')
        return
    require(input(f'Type IMPORT to create {len(create)} issues and attach {len(attach)} stories: ')=='IMPORT','Cancelled')
    # Create parents first; no automatic retry after ambiguous network failure.
    for key in sorted(create,key=lambda k:(docs[k]['parent'] is not None,k)):
        doc=docs[key]
        item=api('issues','--method','POST','-f',f'title={doc["title"]}','-F',f'body=@{ROOT/doc["path"]}')
        found[key]=item
        print(f'Created {key}: #{item["number"]}',flush=True)
        time.sleep(2)
    for key in attach:
        parent=found[docs[key]['parent']]['number']
        child=found[key]
        api(f'issues/{parent}/sub_issues','--method','POST','-F',f'sub_issue_id={child["id"]}')
        print(f'Attached #{child["number"]} to #{parent}',flush=True)
        time.sleep(2)
    found=inventory(docs)
    create,attach=plan(docs,found)
    require(not create and not attach,'Final verification failed; run dry run again')
    for entry in manifest: entry['issue_number']=found[entry['id']]['number']
    (ROOT/'docs/backlog/backlog.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Verified all 142 backlog issues and 126 parent-child relationships.')

if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError,subprocess.CalledProcessError,KeyboardInterrupt) as exc:
        print(f'STOP: {exc}. Run dry run before resuming.',file=sys.stderr)
        sys.exit(1)
