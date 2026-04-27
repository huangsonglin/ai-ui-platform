#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:54
# @Author  : huangsonglin
# @File    : main.py
# @Software: PyCharm

from fastapi import FastAPI
from api import case, run, report

app = FastAPI()

app.include_router(case.router, prefix="/case")
app.include_router(run.router, prefix="/run")
app.include_router(report.router, prefix="/report")