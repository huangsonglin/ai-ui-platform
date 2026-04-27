#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:56
# @Author  : huangsonglin
# @File    : retry.py
# @Software: PyCharm

def retry(func, times=3):

    for i in range(times):
        try:
            return func()
        except:
            pass

    raise Exception("失败")