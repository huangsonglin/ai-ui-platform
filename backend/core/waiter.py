#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:56
# @Author  : huangsonglin
# @File    : waiter.py
# @Software: PyCharm

import time

def wait_for(fn, timeout=10):

    start = time.time()

    while time.time() - start < timeout:
        try:
            if fn():
                return True
        except:
            pass

    return False