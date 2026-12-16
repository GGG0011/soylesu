# Собирает index.html из src/template.html и src/data.json
import json, pathlib
root = pathlib.Path(__file__).parent
t = (root / 'src/template.html').read_text(encoding='utf-8')
d = json.loads((root / 'src/data.json').read_text(encoding='utf-8'))
(root / 'index.html').write_text(t.replace('__DATA__', json.dumps(d, ensure_ascii=False, separators=(',', ':'))), encoding='utf-8')
print('index.html собран')
