# Anchor Tag Extractor

An academic Python desktop utility by William Richmond, originally created for CYBR-260-45 in December 2024. It fetches a user-selected web document, displays opening `<a>` tags, and stores them with UTC timestamps in SQLite.

## What the code demonstrates

- Separate HTTP/HTML extraction, database, and Tkinter interface modules.
- HTML parsing that handles mixed-case and multiline opening tags.
- Background fetching so network waits do not block the Tk event loop.
- Parameterized SQLite writes, reusable schema initialization, and explicit connection cleanup.
- Offline tests using mocked HTTP responses and real temporary databases.

## Setup and run

Use Python 3.10 or newer with Tk support. Tkinter and SQLite are Python libraries, not pip dependencies. Some Linux distributions install Tk separately.

```sh
git clone https://github.com/wrich51697/anchorTagExtractor.git
cd anchorTagExtractor
python -m venv .venv
```

Activate with `.venv\Scripts\activate` on Windows or `source .venv/bin/activate` on macOS/Linux, then:

```sh
python -m pip install -r requirements.txt
python main.py
python -m unittest discover -s tests -v
```

Enter an HTTP or HTTPS URL and select **Process URL**. The app displays opening anchor tags (not full enclosing HTML lines or resolved link destinations). Results are stored in `hyperlinks_storage.db` in the working directory. Repeating a fetch appends records; it does not deduplicate them.

## Limits

This is a single-document coursework utility, not a crawler or browser. It does not execute JavaScript, follow page links, authenticate to websites, or extract JavaScript-generated anchors. Fetches use connect/read timeouts; the application does not impose an overall download-size limit. Use trusted URLs and respect site access rules. Automated tests cover the backend; interactive GUI behavior still needs manual checking.

See [User Guide.md](User%20Guide.md). Original coursework dates remain in the source headers; subsequent maintenance improves reproducibility and error handling.

William Richmond — [portfolio](https://www.wbr.it.com/). MIT license; see LICENSE.
