import json,sys
L=json.load(open(sys.argv[1]));o=int(sys.argv[2])
q=lambda s:"$q$"+s+"$q$"
rows=[f"({q(f['slug'])},{q(f['nome'])},{q(f['familia'])},{q(f['descricao'])},{q(f['glsl'])},{q(json.dumps(f['params']))}::jsonb,{o+i},'tela',{str(f['interativo']).lower()})" for i,f in enumerate(L)]
print("insert into public.fundos (slug,nome,familia,descricao,glsl,params,ordem,modo,interativo) values\n"+",\n".join(rows)+"\non conflict (slug) do nothing returning slug;")
