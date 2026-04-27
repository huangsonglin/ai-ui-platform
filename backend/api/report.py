#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 10:00
# @Author  : huangsonglin
# @File    : report.py
# @Software: PyCharm

from fastapi import APIRouter
import json

router = APIRouter()

@router.get("/")
def get_report():
    try:
        return json.load(open("report.json"))
    except:
        return {}