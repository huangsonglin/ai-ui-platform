#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:56
# @Author  : huangsonglin
# @File    : selector_learning.py
# @Software: PyCharm

import json, os

FILE="selector.json"

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else {}

def save(d):
    json.dump(d, open(FILE,"w"), indent=2)

def update_stat(key, sel, ok):
    db=load()
    db.setdefault(key,{})
    db[key].setdefault(sel,{"s":0,"f":0})

    if ok: db[key][sel]["s"]+=1
    else: db[key][sel]["f"]+=1

    save(db)

def get_best_selector(key):
    db=load().get(key,{})
    best=None; score=-1

    for sel,v in db.items():
        total=v["s"]+v["f"]
        if total==0: continue
        s=v["s"]/total
        if s>score:
            best,score=sel,s

    return best