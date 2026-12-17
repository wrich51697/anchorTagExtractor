# Anchor Tag Extractor — User Guide

1. Install the dependencies and run `python main.py` from the project folder.
2. Enter a complete HTTP or HTTPS URL.
3. Select **Process URL**. Fetching runs in the background; the status bar reports progress or failure.
4. Review the opening anchor tags. Successful results are appended to `hyperlinks_storage.db` in the working directory with UTC timestamps.
5. **Clear Output** clears the display only; existing database records remain.
6. **Exit** or the window close button closes the database connection and application.

The app processes static HTML only. It does not execute JavaScript or crawl linked pages. An empty result is different from a fetch error. Repeated requests may store duplicate tags. Back up your database before removing it.
