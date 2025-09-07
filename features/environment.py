from playwright.sync_api import sync_playwright

def before_all(context):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=False, slow_mo=500)
    context.context = context.browser.new_context()
    context.page = context.context.new_page()   # <-- This is required

def after_all(context):
    context.browser.close()
    context.playwright.stop()
