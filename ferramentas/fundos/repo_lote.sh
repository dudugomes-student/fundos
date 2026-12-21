#!/bin/bash
# uso: repo_lote.sh lote.json ordem_inicial "mensagem"
set -e
L=$(realpath "$1"); O=$2; MSG=$3
AQUI=$(cd "$(dirname "$0")" && pwd)
cd "$AQUI/../.."
python3 - "$L" "$O" <<'PY'
import json,sys
L=json.load(open(sys.argv[1]));o=int(sys.argv[2])
cat=json.load(open('catalogo.json'));slugs={f['slug'] for f in cat}
for i,f in enumerate(L):
    g={'nome':f['nome'],'familia':f['familia'],'descricao':f['descricao'],'ordem':o+i,'params':f['params'],'slug':f['slug'],'modo':f.get('modo','tela'),'interativo':f['interativo'],'glsl':f['glsl']}
    assert g['slug'] not in slugs,g['slug'];cat.append(g)
    meta={k:g[k] for k in ('nome','familia','descricao','ordem','params')}
    open(f"src/{g['slug']}.glsl",'w').write('// '+json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n'+g['glsl'])
cat.sort(key=lambda f:f['ordem']);json.dump(cat,open('catalogo.json','w'),ensure_ascii=False,indent=1);print('catalogo',len(cat))
PY
SLUGS=$(python3 -c "import json,sys;print(' '.join(f['slug'] for f in json.load(open('$L'))))")
cp "$AQUI/capas.html" ./_capas.html; (python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 1
timeout 500 python3 "$AQUI/capas.py" $SLUGS 2>&1 | grep -v " ok" | grep -v agent-proxy | grep -v "^- \|^If a\|^Allowed\|^Use the" || true
rm -f _capas.html; pkill -f "http.server 8765" || true
python3 - <<'PY'
import json
from PIL import Image
t=json.load(open('tons.json'))
for f in json.load(open('catalogo.json')):
    im=Image.open(f"capas/{f['slug']}.webp").convert('RGB').resize((64,40));px=list(im.getdata())
    t[f['slug']]=round(sum((.2126*r+.7152*g+.0722*b)/255 for r,g,b in px)/len(px),3)
json.dump(t,open('tons.json','w'),separators=(',',':'),sort_keys=True)
PY
echo capas $(ls capas | wc -l)
git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "$MSG" && git -c push.negotiate=true push 2>&1 | tail -1
