#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 10:00
# @Author  : huangsonglin
# @File    : storage.py
# @Software: PyCharm

import json, os

CASE_FILE = "data/cases.json"

def load_cases():
    if not os.path.exists(CASE_FILE):
        return []
    return json.load(open(CASE_FILE))

def save_cases(cases):
    json.dump(cases, open(CASE_FILE, "w"), indent=2)