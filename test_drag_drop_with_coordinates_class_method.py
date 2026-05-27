import re
from playwright.sync_api import Playwright, sync_playwright, expect
import pytest
import time


@pytest.fixture(scope="function")
def open_page(playwright: Playwright) :
      browser=playwright.chromium.launch(headless=False)
      context=browser.new_context(record_video_dir="videos/",   record_video_size={"width": 1280, "height": 720})
      context.tracing.start(screenshots=True, snapshots=True, sources=True)
      page=context.new_page()
      page.goto("https://webflow.com/made-in-webflow/website/drag-and-drop-tricks")
      #page.wait_for_timeout(1000)
      yield page  
      context.tracing.stop(path="trace.zip")
      page.close()   
      context.close()


class DragAndDropPage:
    def __init__(self,page:Page):
        self.page=page
        self.box=self.page.locator("iframe[title=\"Drag & Drop Tricks\"]").bounding_box()
    def drag_and_drop_with_coordinates(self): 
        item_start_x = self.box["x"] + 100
        item_start_y = self.box["y"] + 100
        
        # 3. Define where you want to drop it
        # (Moving it 200px further right and 150px further down)
        drop_target_x = self.box["x"] + 300
        drop_target_y = self.box["y"] + 250
        
        # 4. Perform the drag and drop sequencels
        self.page.mouse.move(item_start_x, item_start_y)
        self.page.mouse.down()
        
        # 'steps=10' forces Playwright to move smoothly instead of teleporting.
        # This gives the canvas JavaScript engine time to trigger its 'mousemove' listeners.
        self.page.mouse.move(drop_target_x, drop_target_y, steps=10)
        
        self.page.mouse.up()

    def draw_on_canvas(self):
        # 1. Get the bounding box of the canvas element
        #box = self.page.locator("canvas").bounding_box()
        
        
            # Calculate your target
        target_x = self.box["x"] + 250
        target_y = self.box["y"] + 200

        # Inject a tiny red dot onto the webpage at those coordinates to visually verify
        self.page.evaluate("""
            ([x, y]) => {
                const div = document.createElement('div');
                div.style.position = 'absolute';
                div.style.left = x + 'px';
                div.style.top = y + 'px';
                div.style.width = '6px';
                div.style.height = '6px';
                div.style.background = 'red';
                div.style.borderRadius = '50%';
                div.style.zIndex = '100000';
                div.style.pointerEvents = 'none'; // Ensure it doesn't block mouse clicks
                document.body.appendChild(div);
            }
        """, [target_x, target_y])

        # Proceed with your click or drag action
        self.page.mouse.move(target_x, target_y)   
        self.page.mouse.down()
        self.page.mouse.move(target_x + 100, target_y + 100)  #
        self.page.mouse.up()
        self.page.wait_for_timeout(5000)

@pytest.mark.parametrize("playwright", ["chromium"], indirect=True)
class TestDragAndDrop:
    
    def test_drag_drop(self, open_page) -> None:
        drag_and_drop_page=DragAndDropPage(open_page)
        drag_and_drop_page.draw_on_canvas()
        drag_and_drop_page.drag_and_drop_with_coordinates()
        
        