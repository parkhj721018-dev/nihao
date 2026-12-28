import importlib, os, re, sys
sys.path.insert(0, '/workspace/work/nihao-website/tools')
REQ = ["slug","cat","order","ko_url","checked","title_zh","title_en","crumb_zh","crumb_en","eyebrow_zh","eyebrow_en","h1_zh","h1_en","sub_zh","sub_en","desc_zh","desc_en","lead_zh","lead_en","tags_zh","tags_en","facts_zh","facts_en","secs_zh","secs_en","sources"]
HANGUL = re.compile('[가-힣]')
BAD = ['유학원','중개','대행','broker','agent','中介','代理']
mods = sys.argv[1:]
allslugs = set()
tot = 0
for mod in mods:
    m = importlib.import_module(mod)
    for p in m.PAGES:
        tot += 1
        errs = []
        for k in REQ:
            if k not in p: errs.append('missing '+k)
        if p['slug'] in allslugs: errs.append('dup slug')
        allslugs.add(p['slug'])
        # gather zh/en text
        def walk(x, lang, path):
            if isinstance(x, str):
                if HANGUL.search(x) and x not in ('니하오유학','다음 카페 요강 글','한국어'):
                    # allow label_zh for cafe post
                    if not (path.endswith('label_zh') and 'V6Iw/' in x):
                        errs.append('HANGUL %s/%s: %s' % (lang, path, x[:60]))
                for b in BAD:
                    if b.lower() in x.lower() and not path.endswith('label_zh') and not path.endswith('label_en'):
                        errs.append('BADWORD(%s) %s/%s: %s' % (b, lang, path, x[:80]))
            elif isinstance(x, dict):
                for k,v in x.items(): walk(v, lang, path+'.'+str(k))
            elif isinstance(x, (list, tuple)):
                for i,v in enumerate(x): walk(v, lang, path)
        for k in ('title_zh','crumb_zh','eyebrow_zh','h1_zh','sub_zh','desc_zh','lead_zh','tags_zh','facts_zh','secs_zh'):
            walk(p.get(k), 'zh', k)
        for k in ('title_en','crumb_en','eyebrow_en','h1_en','sub_en','desc_en','lead_en','tags_en','facts_en','secs_en'):
            walk(p.get(k), 'en', k)
        print(p['slug'], p['order'], p['cat'], 'OK' if not errs else 'ERRORS:')
        for e in errs[:40]:
            print('   ', e)
print('total', tot)
