#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 10:01
# @Author  : huangsonglin
# @File    : report.py
# @Software: PyCharm

import json
from datetime import datetime

def generate_report(results):

    report = {
        "time": str(datetime.now()),
        "total": len(results),
        "pass": sum(results),
        "fail": len(results) - sum(results)
    }

    json.dump(report, open("report.json", "w"), indent=2)