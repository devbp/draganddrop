import re
from playwright.sync_api import Playwright, sync_playwright, expect
import pytest
import time

@pytest.mark.parametrize("playwright", ["chromium"], indirect=True)
class TestDragAndDrop:
    
    def test_drag_drop(self, playwright: Playwright) -> None:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://webflow.com/made-in-webflow/website/drag-and-drop-tricks")
        page.wait_for_timeout(3000)
       
        #draglocator=page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$"))
        draglocator=page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Javascript")
        droplocator=page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer")
        draglocator.drag_to(droplocator)
        page.wait_for_timeout(10000)
        #_iframe=page.frame_locator("iframe[title=\"Drag & Drop Tricks\"]")
        #\draglocator=_iframe.content_frame.get_by_text("Javascript")
        #draglocator=page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Javascript")
        #draglocator.click()
        #droplocator=page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer")
        #droplocator.click()
        #draglocator.drag_to(page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer"))
           
        
    # page.locator("#transcend-consent-manager").click()
       
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$")).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$")).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$")).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("CSS").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^CSS$")).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^HTML$")).nth(3).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Javascript").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$")).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^CSS$")).dblclick()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Javascript").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$")).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Javascript").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$")).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Javascript").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text="Drop Answer").nth(4).click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer").click()
    # page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer").click()

    # # ---------------------
        context.close()
        browser.close()
