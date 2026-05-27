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
        time.sleep(30)
        _iframe=page.locator("iframe[title=\"Drag & Drop Tricks\"]")
        box=_iframe.bounding_box()
       # 2. Define the coordinates of the object you want to drag
        # (For example, let's say your shape is located roughly 100px right, 100px down)
        item_start_x = box["x"] + 100
        item_start_y = box["y"] + 100
        
        # 3. Define where you want to drop it
        # (Moving it 200px further right and 150px further down)
        drop_target_x = box["x"] + 300
        drop_target_y = box["y"] + 250
        
        # 4. Perform the drag and drop sequencels
        page.mouse.move(item_start_x, item_start_y)
        page.mouse.down()
        
        # 'steps=10' forces Playwright to move smoothly instead of teleporting.
        # This gives the canvas JavaScript engine time to trigger its 'mousemove' listeners.
        page.mouse.move(drop_target_x, drop_target_y, steps=10)
        
        page.mouse.up()
         #draglocator=page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.locator("div").filter(has_text=re.compile(r"^Javascript$"))
        #dro'plocator=page.locator("iframe[title=\"Drag & Drop Tricks\"]").content_frame.get_by_text("Drop Answer")
        #draglocator.drag_to(droplocator)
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
