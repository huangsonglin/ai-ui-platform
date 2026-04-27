#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:55
# @Author  : huangsonglin
# @File    : scheduler_engine.py
# @Software: PyCharm

def sort_cases(cases):

    def score(c):
        base = c.get("priority", 5)
        if c.get("last_fail"):
            base += 5
        return base

    return sorted(cases, key=score, reverse=True)