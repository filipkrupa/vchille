import json,re,sys
sk=json.load(open('i18n/sk.json'))
PH=re.compile(r'\{(\w+)\}')
def walk(a,b,path,errs):
    if isinstance(a,dict):
        if not isinstance(b,dict): errs.append(f'{path}: not object');return
        for k in a:
            if k not in b: errs.append(f'{path}.{k}: missing')
            else: walk(a[k],b[k],f'{path}.{k}',errs)
        for k in b:
            if k not in a: errs.append(f'{path}.{k}: extra key')
    elif isinstance(a,list):
        if not isinstance(b,list) or len(a)!=len(b): errs.append(f'{path}: list length {len(a)} vs {len(b) if isinstance(b,list) else type(b).__name__}');return
        for i,(x,y) in enumerate(zip(a,b)): walk(x,y,f'{path}[{i}]',errs)
    elif a is None:
        if b is not None: errs.append(f'{path}: must be null')
    elif isinstance(a,bool):
        if not isinstance(b,bool): errs.append(f'{path}: must be bool')
    elif isinstance(a,str):
        if not isinstance(b,str): errs.append(f'{path}: must be string');return
        if set(PH.findall(a))!=set(PH.findall(b)): errs.append(f'{path}: placeholders {PH.findall(a)} vs {PH.findall(b)}')
        if a.strip() and not b.strip(): errs.append(f'{path}: empty')
        if '<' in b or '>' in b: errs.append(f'{path}: contains < or >')
for f in sys.argv[1:]:
    try: d=json.load(open(f))
    except Exception as e: print(f,'INVALID JSON',e);continue
    errs=[];walk(sk,d,'',errs)
    print(f,'OK' if not errs else f'{len(errs)} errors');[print('  ',e) for e in errs[:40]]
