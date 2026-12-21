"""Pins prefers-color-scheme via DevTools media emulation.

FemtoCrank's dark theme is pure `@media (prefers-color-scheme: dark)`, and
repo-helper reuses one browser session for every capture (and does not apply
the INI `dark` key), so each section pins the scheme explicitly. Media
queries re-evaluate without a reload.
"""
import time


def set_scheme(driver, scheme):
    driver.execute_cdp_cmd(
        "Emulation.setEmulatedMedia",
        {"features": [{"name": "prefers-color-scheme", "value": scheme}]},
    )
    time.sleep(0.3)
