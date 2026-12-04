#!/usr/bin/env python3
"""FactGuard Server Compatibility Wrapper.

Delegates directly to backend.web.create_app() and run.py.
"""

from backend.web import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
