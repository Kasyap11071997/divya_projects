import time

from playwright.sync_api import Page


def test_basics(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/")
    page.get_by_role("link",name="Top Deals").click()
    time.sleep(5)
    




