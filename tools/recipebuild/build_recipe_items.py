"""Build site-dev/vanilla-recipes.js from the Minecraft 26.4 server jar.

Reads data/minecraft/recipe/*.json and data/minecraft/tags/item/*.json,
expands ingredient tags, and emits per-recipe-type vanilla item lists
(inputs / outputs) restricted to items present in vanilla-data.js.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

TYPES = [
    'crafting_shaped',
    'crafting_shapeless',
    'smelting',
    'blasting',
    'smoking',
    'stonecutting',
]


def short_id(value):
    value = str(value or '').strip()
    return value.split(':', 1)[1] if ':' in value else value


def expand_tag(name, tags, memo, seen):
    key = short_id(name)
    if key in memo:
        return memo[key]
    if key in seen:
        return set()
    seen.add(key)
    out = set()
    for entry in tags.get(key, []):
        if isinstance(entry, dict):
            entry = entry.get('id', '')
        if not isinstance(entry, str) or not entry:
            continue
        if entry.startswith('#'):
            out |= expand_tag(entry[1:], tags, memo, seen)
        else:
            out.add(short_id(entry))
    seen.discard(key)
    memo[key] = out
    return out


def expand_ingredient(value, tags, memo):
    out = set()
    stack = [value]
    while stack:
        item = stack.pop()
        if isinstance(item, str):
            if item.startswith('#'):
                out |= expand_tag(item[1:], tags, memo, set())
            elif item:
                out.add(short_id(item))
        elif isinstance(item, list):
            stack.extend(item)
        elif isinstance(item, dict):
            stack.append(item.get('item') or item.get('id') or '')
    return out


def load_vanilla_order(vanilla_js):
    text = Path(vanilla_js).read_text(encoding='utf-8')
    start = text.find('{')
    end = text.rfind('}')
    if start < 0 or end < 0:
        raise SystemExit('VANILLA_DB object not found in ' + str(vanilla_js))
    db = json.loads(text[start:end + 1])
    return [row[0] for row in db.get('items', []) if row and row[0]]


def main():
    if len(sys.argv) < 4:
        raise SystemExit('usage: build_recipe_items.py <server.jar> <vanilla-data.js> <out.js>')
    jar_path, vanilla_js, out_js = sys.argv[1], sys.argv[2], sys.argv[3]
    order = load_vanilla_order(vanilla_js)
    order_set = set(order)

    with zipfile.ZipFile(jar_path) as zf:
        names = zf.namelist()
        tags = {}
        for name in names:
            prefix = 'data/minecraft/tags/item/'
            if name.startswith(prefix) and name.endswith('.json'):
                tag_name = name[len(prefix):-len('.json')]
                try:
                    data = json.loads(zf.read(name).decode('utf-8'))
                except Exception as exc:
                    print('tag parse failed: ' + name + ' ' + str(exc), file=sys.stderr)
                    continue
                vals = data.get('values', []) if isinstance(data, dict) else []
                tags[tag_name] = vals if isinstance(vals, list) else []

        result = {t: {'inputs': set(), 'outputs': set()} for t in TYPES}
        tag_memo = {}
        recipe_count = {t: 0 for t in TYPES}
        for name in names:
            if not name.startswith('data/minecraft/recipe/') or not name.endswith('.json'):
                continue
            try:
                data = json.loads(zf.read(name).decode('utf-8'))
            except Exception as exc:
                print('recipe parse failed: ' + name + ' ' + str(exc), file=sys.stderr)
                continue
            if not isinstance(data, dict):
                continue
            typ = short_id(data.get('type', ''))
            if typ not in result:
                continue
            recipe_count[typ] += 1
            bucket = result[typ]
            if typ == 'crafting_shaped':
                key = data.get('key', {})
                if isinstance(key, dict):
                    for v in key.values():
                        bucket['inputs'] |= expand_ingredient(v, tags, tag_memo)
            elif typ == 'crafting_shapeless':
                for v in data.get('ingredients', []) or []:
                    bucket['inputs'] |= expand_ingredient(v, tags, tag_memo)
            else:
                if 'ingredient' in data:
                    bucket['inputs'] |= expand_ingredient(data['ingredient'], tags, tag_memo)
            res = data.get('result')
            rid = None
            if isinstance(res, dict):
                rid = res.get('id')
            elif isinstance(res, str):
                rid = res
            if rid:
                bucket['outputs'].add(short_id(rid))

    out = {}
    for typ in TYPES:
        inputs = result[typ]['inputs']
        outputs = result[typ]['outputs']
        missing = sorted((inputs | outputs) - order_set)
        if missing:
            print(str(typ) + ' missing from VANILLA_DB: ' + ', '.join(missing), file=sys.stderr)
        out[typ] = {
            'inputs': [i for i in order if i in inputs],
            'outputs': [i for i in order if i in outputs],
        }
        print('%-20s recipes=%4d inputs=%4d outputs=%4d' % (
            typ, recipe_count[typ], len(out[typ]['inputs']), len(out[typ]['outputs'])))

    js = (
        '/* Generated from Minecraft 26.4 server jar (data/minecraft/recipe + tags/item). '
        'Do not edit by hand; rebuild with tools/recipebuild/build_recipe_items.py. */\n'
        'window.VANILLA_RECIPES = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n'
    )
    Path(out_js).write_text(js, encoding='utf-8', newline='\n')
    print('wrote ' + out_js + ' (' + str(len(js.encode('utf-8'))) + ' bytes)')


if __name__ == '__main__':
    main()
