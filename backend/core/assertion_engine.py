#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:55
# @Author  : huangsonglin
# @File    : assertion_engine.py
# @Software: PyCharm

def evaluate_assertion(driver, step):

    target = step.get("target")
    source = driver.get_source()

    return target in source