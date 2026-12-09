"""Daily Vercel cron target (see vercel.json). A tiny real query keeps the
free-tier Supabase project from auto-pausing after a week without traffic,
which took the whole app down in Dec 2026. Returns no data."""
import json
import os
from http.server import BaseHTTPRequestHandler

import httpx

URL = os.environ.get("SUPABASE_URL", "https://qvbdnaeewytfoolmubch.supabase.co")
KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            r = httpx.get(
                f"{URL}/rest/v1/garmin_connections?select=user_id&limit=1",
                headers={"apikey": KEY, "Authorization": f"Bearer {KEY}"},
                timeout=10.0,
            )
            code = r.status_code
        except httpx.HTTPError:
            code = 0
        body = json.dumps({"status": "ok" if code == 200 else "error", "db": code}).encode()
        self.send_response(200 if code == 200 else 502)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)
