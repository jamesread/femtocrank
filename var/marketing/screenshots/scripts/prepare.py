"""Waits for the page, fonts and images to finish loading, then scrolls to the top."""
import time


def run(driver):
    deadline = time.time() + 10
    while time.time() < deadline:
        ready = driver.execute_script(
            "return document.readyState === 'complete' && document.fonts.status === 'loaded';"
        )
        if ready:
            break
        time.sleep(0.25)
    driver.execute_script("window.scrollTo(0, 0);")
