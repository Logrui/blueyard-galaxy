from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        try:
            print("Navigating to http://localhost:1234")
            page.goto("http://localhost:1234", timeout=10000)
            print("Page loaded")

            # Phase 1: Loading
            print("Waiting for loading screen...")
            # Wait for the BEGIN button to appear (Phase 2)
            page.wait_for_selector("#begin-btn", state="visible", timeout=20000)
            print("BEGIN button visible. Taking screenshot of Phase 2.")

            # Screenshot Phase 2
            page.screenshot(path="phase2_ready.png")

            # Click BEGIN
            print("Clicking BEGIN...")
            page.click("#begin-btn")

            # Phase 3: Transition and Menu
            print("Waiting for menu...")
            # Wait for menu items to appear
            page.wait_for_selector(".menu-item", state="visible", timeout=10000)

            # Give it a moment for the transition/fade-in
            time.sleep(3)
            print("Menu visible. Taking screenshot of Phase 3.")

            # Screenshot Phase 3
            page.screenshot(path="phase3_menu.png")

        except Exception as e:
            print(f"Error: {e}")
            page.screenshot(path="error_state.png")
        finally:
            browser.close()

if __name__ == "__main__":
    run()
