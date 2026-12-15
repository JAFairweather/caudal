#!/usr/bin/env python3
"""Builds project/i18n.js from the translation tables. Run after editing tr_a.py / tr_b.py:  python3 build.py
tr_a.py is keyed by position in en-extracted.json (the English strings as the browser reports them); tr_b.py by English string."""
import json, os
H=os.path.dirname(os.path.abspath(__file__))
ns={}; exec(open(H+'/tr_a.py',encoding='utf-8').read(),ns); exec(open(H+'/tr_b.py',encoding='utf-8').read(),ns)
en=json.load(open(H+'/en-extracted.json',encoding='utf-8'))
D={'es':{},'fr':{},'de':{}}
for i,t in ns['A'].items():
    for l,v in zip(('es','fr','de'),t): D[l][en[i]]=v
for k,t in ns['B'].items():
    for l,v in zip(('es','fr','de'),t): D[l][k]=v
json.dump(D,open(H+'/strings.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
core=open(H+'/../project/i18n-core.js',encoding='utf-8').read()
open(H+'/../project/i18n.js','w',encoding='utf-8').write('window.CAUDAL_I18N='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n'+core)
print({l:len(D[l]) for l in D})
