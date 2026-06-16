"""Stamp every page with the date the handbook was last built.

The whole site is rebuilt and published together, so a single build date is
the most honest "last updated" signal for readers — it tells them how recent
the version they're reading is. No git history or extra plugins required.
"""

from datetime import datetime

# Captured once, when MkDocs imports this hook at the start of the build.
BUILD_DATE = datetime.now().strftime("%B %-d, %Y")


def on_page_markdown(markdown, page, config, files):
    """Append a subtle "Last updated" line to the bottom of every page."""
    return f"{markdown}\n\n---\n\n*Last updated: {BUILD_DATE}*\n"