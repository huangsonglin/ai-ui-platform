#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:55
# @Author  : huangsonglin
# @File    : executor.py.py
# @Software: PyCharm

from core.scheduler_engine import sort_cases
from core.retry import retry
from core.assertion_engine import evaluate_assertion
from core.selector_learning import update_stat, get_best_selector
from runner.web_driver import WebDriver

def run_cases(cases):

    cases = sort_cases(cases)
    results = []

    for case in cases:

        driver = WebDriver()
        ok = True

        for step in case["steps"]:

            key = str(step)

            # selector学习
            best = get_best_selector(key)
            if best:
                step["target"] = best

            try:
                retry(lambda: driver.run_step(step), 3)

                if step["action"] == "assert":
                    assert evaluate_assertion(driver, step)

                update_stat(key, step.get("target"), True)

            except Exception as e:
                ok = False
                update_stat(key, step.get("target"), False)
                print("失败:", e)

        driver.close()
        results.append(ok)

    return results