#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/4/27 09:57
# @Author  : huangsonglin
# @File    : web_driver.py
# @Software: PyCharm

from playwright.sync_api import sync_playwright

class WebDriver:

    def __init__(self):
        self.p = sync_playwright().start()
        self.browser = self.p.chromium.launch()
        self.page = self.browser.new_page()

    def run_step(self, step):

        a = step["action"]
        t = step.get("target")
        v = step.get("value")

        if a == "open":
            self.page.goto(v)

        elif a == "click":
            self.page.locator(f"text={t}").click()

        elif a == "fill":
            self.page.fill(f"text={t}", v)

    def get_source(self):
        return self.page.content()

    def close(self):
        self.browser.close()
        self.p.stop()