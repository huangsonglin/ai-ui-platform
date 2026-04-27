#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:59
# @Author  : huangsonglin
# @File    : case.py
# @Software: PyCharm

from fastapi import APIRouter
from core.storage import load_cases, save_cases

router = APIRouter()

@router.get("/")
def list_cases():
    return load_cases()

@router.post("/")
def add_case(case: dict):
    cases = load_cases()
    cases.append(case)
    save_cases(cases)
    return {"msg": "ok"}