import argparse
import collections
import json
import re
import subprocess
import time

OWNER = 'Ivanov1979'
REPO = OWNER + '/trayectoria-matematica-next'
PROJECT = 'PVT_kwHODRS1mc4BuyRq'


def gh(*args):
    return subprocess.check_output(['gh', *args], text=True)


def read_items():
    data = json.loads(gh('project', 'item-list', '1', '--owner', OWNER, '--limit', '200', '--format', 'json'))
    items = data['items']
    if len(items) != 142 or data['totalCount'] != 142:
        raise ValueError('Expected exactly 142 project items')
    issues = json.loads(gh('issue', 'list', '--repo', REPO, '--state', 'open', '--limit', '200', '--json', 'number,title'))
    expected = {x['number']: x['title'] for x in issues if re.match(r'^(EP-|US-)', x['title'])}
    actual = {}
    counts = collections.Counter()
    ids = set()
    for item in items:
        c = item['content']
        m = re.match(r'^(EP-\d{2}|US-\d{2}\.\d{2})\s+—\s+', c['title'])
        if not m or c['type'] != 'Issue' or c['repository'] != REPO or c['number'] in actual or m[1] in ids:
            raise ValueError('Unexpected or duplicate item: ' + c['title'])
        actual[c['number']] = c['title']
        ids.add(m[1])
        counts['Epic' if m[1].startswith('EP-') else 'User Story'] += 1
    if actual != expected or counts != {'Epic': 16, 'User Story': 126}:
        raise ValueError('Project does not match open repository backlog')
    return items


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if gh('project', 'view', '1', '--owner', OWNER, '--format', 'json', '--jq', '.id').strip() != PROJECT:
        raise ValueError('Unexpected project ID')
    fields = {f['name']: f for f in json.loads(gh('project', 'field-list', '1', '--owner', OWNER, '--limit', '50', '--format', 'json'))['fields']}
    def plan(items):
        changes = []
        for item in items:
            rid = item['content']['title'].split()[0]
            kind = 'Epic' if rid.startswith('EP-') else 'User Story'
            values = {'Requirement ID': rid, 'Item Type': kind}
            if kind == 'User Story' and not item.get('test Status') and not item.get('test status'):
                values['Test Status'] = 'Not Started'
            for name, value in values.items():
                # gh JSON field names use a lower-case initial letter; accept other casing too.
                current = next((v for k, v in item.items() if k.casefold() == name.casefold()), None)
                if name == 'Test Status' and current:
                    continue
                if current == value:
                    continue
                if current not in (None, ''):
                    raise ValueError(f'Conflicting value for {rid}: {name}={current}')
                f = fields[name]
                if name == 'Requirement ID':
                    flag, val = '--text', value
                else:
                    flag = '--single-select-option-id'
                    val = next(o['id'] for o in f['options'] if o['name'] == value)
                changes.append((item['id'], f['id'], flag, val, rid, name, value))
        return changes
    changes = plan(read_items())
    for _, _, _, _, rid, name, value in changes:
        print(f'{rid}: {name} -> {value}')
    print(f'Validated 142 items; {len(changes)} pending updates.')
    if not args.apply:
        print('DRY RUN: no GitHub changes.')
        return
    if input('Type CONFIGURE to apply: ') != 'CONFIGURE':
        print('Cancelled.')
        return
    for i, (item, field, flag, val, rid, name, value) in enumerate(changes, 1):
        print(f'{i}/{len(changes)} {rid}: {name}', flush=True)
        gh('project', 'item-edit', '--id', item, '--project-id', PROJECT, '--field-id', field, flag, val)
        time.sleep(2)
    remaining = plan(read_items())
    if remaining:
        raise ValueError(f'Verification failed: {len(remaining)} updates remain')
    print('Verified all 142 project items.')


if __name__ == '__main__':
    main()
