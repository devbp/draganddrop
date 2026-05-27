import re
from playwright.sync_api import Playwright, sync_playwright, expect
import pytest
import time



@pytest.mark.parametrize("playwright", ["chromium"], indirect=True)
class TestDragAndDrop:
    
    def test_when_email_is_not_filled(self, playwright: Playwright) -> None:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(record_video_dir="videos/",
            record_video_size={"width": 1280, "height": 720})
        context.tracing.start(screenshots=True, snapshots=True, sources=True)  
        page = context.new_page()  
       
        page.goto("https://puikinsh.github.io/login-forms/forms/glassmorphism/")
        page.wait_for_timeout(1000)
       
        #email=page.locator("id=email").fill("toyou.dev@gmail.com")
        #email.clear()
        #page.wait_for_timeout(2000)
        page.locator('.btn-text').click()
        #page.get_by_text("Sign In").click()
        error_message=page.locator("id=emailError")
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Email address is required")
        context.tracing.stop(path="trace.zip")
        context.close()
        browser.close()



    def test_when_email_is_invalid(self, playwright: Playwright) -> None:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://puikinsh.github.io/login-forms/forms/glassmorphism/")
        page.wait_for_timeout(1000)
       
        email=page.locator("id=email").fill("toyou.devgmail.com")
        #email.clear()
        #page.wait_for_timeout(2000)
        page.locator('.btn-text').click()
        #page.get_by_text("Sign In").click()
        error_message=page.locator("id=emailError")
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Please enter a valid email address")
        context.close()
        browser.close()    
    