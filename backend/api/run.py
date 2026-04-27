#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 10:00
# @Author  : huangsonglin
# @File    : run.py
# @Software: PyCharm

from fastapi import APIRouter
from core.executor import run_cases
from core.storage import load_cases

router = APIRouter()

@router.post("/")
def run():
    cases = load_cases()
    result = run_cases(cases)
    return {"result": result}