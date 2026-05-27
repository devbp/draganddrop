import re
from playwright.sync_api import Playwright, sync_playwright, expect
import pytest
import time



@pytest.fixture(scope="function")
def open_page(playwright: Playwright) :
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(record_video_dir="videos/",
            record_video_size={"width": 1280, "height": 720})
        context.tracing.start(screenshots=True, snapshots=True, sources=True)  
        page = context.new_page()  
       
        page.goto("https://puikinsh.github.io/login-forms/forms/glassmorphism/")
        page.wait_for_timeout(1000)
        yield page
        context.tracing.stop(path="trace.zip")
        context.close()
        browser.close()



class DragAndDropPage:
    def __init__(self, page: Page):
        self.page = page
    def enter_email(self,email:str):
        self.page.locator("id=email").fill(email)   


    def when_email_is_not_filled(self) -> None:
        
       
        #email=self.page.locator("id=email").fill("toyou.dev@gmail.com")
        #email.clear()
        #page.wait_for_timeout(2000)
        self.page.locator('.btn-text').click()
        #page.get_by_text("Sign In").click()
        error_message=self.page.locator("id=emailError")
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Email address is required")
     
    def when_password_is_not_filled(self) -> None:  
        self.page.locator("id=email").fill("toyou.dev@gmail.com")
        self.page.locator('.btn-text').click()
        error_message=self.page.locator("id=passwordError") 
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Password is required")

    def when_email_is_invalid(self) -> None:
       
       
        email=self.page.locator("id=email").fill("toyou.devgmail.com")
        #email.clear()
        #page.wait_for_timeout(2000)
        self.page.locator('.btn-text').click()
        #page.get_by_text("Sign In").click()
        error_message=self.page.locator("id=emailError")
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Please enter a valid email address")
       


class TestDragAndDrop:
    
    
    def test_when_email_is_not_filled(self, open_page: Page) -> None:
        
       
        dragdroppage=DragAndDropPage(open_page)
        dragdroppage.when_email_is_not_filled()

    def test_when_email_is_invalid(self, open_page: Page) -> None:
        dragdroppage=DragAndDropPage(open_page)
        dragdroppage.when_email_is_invalid()
   
    def test_when_password_is_not_filled(self, open_page: Page) -> None:
        dragdroppage=DragAndDropPage(open_page)
        dragdroppage.when_password_is_not_filled()