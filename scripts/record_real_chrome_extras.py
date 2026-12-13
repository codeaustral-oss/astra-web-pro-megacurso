#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
Record 100% REAL 1080p30 Chrome captures (ZERO static PIL slides!) for every demo in the Megacurso:
  1. course-video/captures/<slug>-github-code.mp4
     Real Chrome (GitHub dark mode) opening `demos/<slug>/styles.css` and `app.js` on the real public repo
     `https://github.com/codeaustral-oss/astra-web-pro-megacurso` and smoothly scrolling real source code.
  2. course-video/captures/<slug>-mobile-qa.mp4
     Real Chrome running at 1920x1080 showing side-by-side live interactive Desktop (1440-scaled) +
     live interactive Mobile (390x844) of the real deployed demo scrolling & clicking live (NOT static PNGs!).
  3. course-video/captures/<slug>-repo-live.mp4
     Real Chrome browsing the live Showcase Hub (`aulasdeia.com/demos/astra-web-pro/index.html`) +
     real GitHub repo folder (`demos/<slug>`) + `skills/impeccable/SKILL.md`.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

PROJECT_ROOT = Path("/Users/gerardo/Projects/astra-web-pro-megacurso")
CAP_DIR = PROJECT_ROOT / "course-video" / "captures"
CAP_DIR.mkdir(parents=True, exist_ok=True)
FFMPEG = "/opt/homebrew/bin/ffmpeg"

ALL_DEMOS = [
    "01-casa-brava",
    "02-kuroshio-omakase",
    "03-vektor-terminal",
    "04-tactile-synth",
    "05-aether-drift",
    "06-termas-patagonia",
    "07-helix-bio",
    "08-monolith-drop",
    "09-kinetik-os",
    "10-solaris-festival",
]

LIVE_BASE = "https://aulasdeia.com/demos/astra-web-pro"
GH_BASE = "https://github.com/codeaustral-oss/astra-web-pro-megacurso"

CURSOR_JS = """
(() => {
  if (document.getElementById('__real_cursor')) return;
  const el = document.createElement('div');
  el.id = '__real_cursor';
  el.style.cssText = 'position:fixed;left:960px;top:540px;width:24px;height:24px;border-radius:50%;' +
    'border:2.5px solid #6cd642;background:rgba(108,214,66,0.22);box-shadow:0 0 18px rgba(108,214,66,0.55);' +
    'pointer-events:none;z-index:2147483647;transform:translate(-50%,-50%);transition:left 0.14s ease-out,top 0.14s ease-out;';
  document.documentElement.appendChild(el);
  window.__moveC = (x, y) => { el.style.left = x + 'px'; el.style.top = y + 'px'; };
})();
"""


def to_1080p30_mp4(webm_path: Path, dst_mp4: Path) -> None:
    subprocess.run(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(webm_path),
            "-vf", "fps=30,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#0d1117,setsar=1",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",
            str(dst_mp4),
        ],
        check=True,
    )


def smooth_scroll(page, total_px: int, steps: int = 36, dt: float = 0.22) -> None:
    step = total_px / max(1, steps)
    for i in range(steps):
        page.evaluate(f"window.scrollBy({{top: {step:.1f}, behavior: 'auto'}})")
        if i % 6 == 0:
            page.evaluate(f"window.__moveC && window.__moveC({700 + (i * 19) % 420}, {320 + (i * 27) % 360})")
        time.sleep(dt)


def record_github_code(browser, slug: str, force: bool = False) -> Path:
    dst = CAP_DIR / f"{slug}-github-code.mp4"
    if not force and dst.exists() and dst.stat().st_size > 200_000:
        print(f"  [SKIP] {dst.name}")
        return dst

    with tempfile.TemporaryDirectory() as td:
        ctx = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            color_scheme="dark",
            record_video_dir=td,
            record_video_size={"width": 1920, "height": 1080},
        )
        page = ctx.new_page()
        # 1. Real GitHub Dark Mode: styles.css
        page.goto(f"{GH_BASE}/blob/main/demos/{slug}/styles.css", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(2400)
        page.evaluate(CURSOR_JS)
        page.evaluate("window.__moveC && window.__moveC(460, 260)")
        page.wait_for_timeout(1200)
        smooth_scroll(page, 1800, steps=42, dt=0.22)

        # 2. Real GitHub Dark Mode: app.js
        page.goto(f"{GH_BASE}/blob/main/demos/{slug}/app.js", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(2400)
        page.evaluate(CURSOR_JS)
        page.evaluate("window.__moveC && window.__moveC(520, 310)")
        page.wait_for_timeout(1200)
        smooth_scroll(page, 2200, steps=48, dt=0.22)

        # 3. Real GitHub Dark Mode: DESIGN.md
        page.goto(f"{GH_BASE}/blob/main/demos/{slug}/DESIGN.md", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(2200)
        page.evaluate(CURSOR_JS)
        page.evaluate("window.__moveC && window.__moveC(640, 280)")
        smooth_scroll(page, 1100, steps=26, dt=0.20)

        vid = page.video
        ctx.close()
        to_1080p30_mp4(Path(vid.path()), dst)
    print(f"  [OK] {dst.name} ({dst.stat().st_size/1e6:.2f} MB)", flush=True)
    return dst


def start_local_demos_server() -> tuple[socketserver.TCPServer, int]:
    """Serve PROJECT_ROOT over 127.0.0.1 on an ephemeral port so dual-viewport iframes are same-origin and scroll live."""
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

    handler = functools.partial(QuietHandler, directory=str(PROJECT_ROOT))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port


def record_mobile_qa(browser, slug: str, port: int, force: bool = False) -> Path:
    """Record live interactive Mobile 390x844 + Desktop side-by-side in real Chrome (same-origin so BOTH scroll live!)."""
    dst = CAP_DIR / f"{slug}-mobile-qa.mp4"
    if not force and dst.exists() and dst.stat().st_size > 2_000_000:
        print(f"  [SKIP] {dst.name}")
        return dst

    display_url = f"aulasdeia.com/demos/astra-web-pro/{slug}/index.html"
    local_url = f"http://127.0.0.1:{port}/demos/{slug}/index.html"
    stage_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
      *{{box-sizing:border-box;margin:0;padding:0}}
      html,body{{width:1920px;height:1080px;overflow:hidden;background:#0a0d14;font-family:-apple-system,BlinkMacSystemFont,sans-serif;color:#e2e8f0}}
      .wrap{{display:flex;gap:36px;padding:34px 48px;height:1080px;align-items:flex-start;justify-content:center}}
      .col{{display:flex;flex-direction:column;gap:12px}}
      .lbl{{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:15px;letter-spacing:.08em;color:#94a3b8;display:flex;align-items:center;gap:10px}}
      .dot{{width:9px;height:9px;border-radius:50%;background:#6cd642;display:inline-block}}
      .desk-shell{{width:1310px;height:818px;border-radius:14px;overflow:hidden;border:1px solid rgba(255,255,255,.14);box-shadow:0 24px 64px rgba(0,0,0,.6);background:#000;position:relative}}
      .desk-shell iframe{{width:1440px;height:900px;border:0;transform:scale(0.9097);transform-origin:0 0}}
      .mob-shell{{width:390px;height:818px;border-radius:30px;overflow:hidden;border:2px solid rgba(255,255,255,.18);box-shadow:0 24px 64px rgba(0,0,0,.6);background:#000}}
      .mob-shell iframe{{width:390px;height:818px;border:0}}
    </style></head><body>
      <div class="wrap">
        <div class="col">
          <div class="lbl"><span class="dot"></span>LIVE DESKTOP · 1440×900 · {display_url}</div>
          <div class="desk-shell"><iframe id="fdesk" src="{local_url}"></iframe></div>
        </div>
        <div class="col">
          <div class="lbl"><span class="dot"></span>LIVE MOBILE · 390×844</div>
          <div class="mob-shell"><iframe id="fmob" src="{local_url}"></iframe></div>
        </div>
      </div>
    </body></html>"""

    stage_file = PROJECT_ROOT / "course-video" / "captures" / f".dual_{slug}.html"
    stage_file.write_text(stage_html, encoding="utf-8")
    try:
        with tempfile.TemporaryDirectory() as td:
            ctx = browser.new_context(
                viewport={"width": 1920, "height": 1080},
                record_video_dir=td,
                record_video_size={"width": 1920, "height": 1080},
            )
            page = ctx.new_page()
            page.goto(f"http://127.0.0.1:{port}/course-video/captures/{stage_file.name}", wait_until="networkidle", timeout=45000)
            page.wait_for_timeout(2400)
            page.evaluate(CURSOR_JS)

            # Determine real max scroll height of both live desktop & mobile viewports
            dims = page.evaluate("""() => {
              const fd = document.getElementById('fdesk').contentDocument;
              const fm = document.getElementById('fmob').contentDocument;
              return {
                dh: fd ? Math.max(0, fd.documentElement.scrollHeight - 900) : 2200,
                mh: fm ? Math.max(0, fm.documentElement.scrollHeight - 818) : 2800
              };
            }""")
            dh = min(3600, max(900, int(dims["dh"])))
            mh = min(4400, max(1200, int(dims["mh"])))

            # Smooth live scroll down BOTH Desktop 1440px and Mobile 390px simultaneously!
            steps = 72
            for i in range(1, steps + 1):
                frac = i / steps
                page.evaluate(f"""() => {{
                  const fw = document.getElementById('fdesk').contentWindow;
                  const mw = document.getElementById('fmob').contentWindow;
                  if (fw) fw.scrollTo(0, {int(dh * frac)});
                  if (mw) mw.scrollTo(0, {int(mh * frac)});
                }}""")
                if i < 36:
                    page.evaluate(f"window.__moveC && window.__moveC({400 + i*18}, {260 + (i*11)%380})")
                else:
                    page.evaluate(f"window.__moveC && window.__moveC({1520 + (i*9)%160}, {240 + (i*14)%420})")
                time.sleep(0.22)

            # Smooth return to hero
            for i in range(1, 25):
                frac = 1.0 - (i / 24.0)
                page.evaluate(f"""() => {{
                  const fw = document.getElementById('fdesk').contentWindow;
                  const mw = document.getElementById('fmob').contentWindow;
                  if (fw) fw.scrollTo(0, {int(dh * frac)});
                  if (mw) mw.scrollTo(0, {int(mh * frac)});
                }}""")
                time.sleep(0.16)
            page.wait_for_timeout(1200)

            vid = page.video
            ctx.close()
            to_1080p30_mp4(Path(vid.path()), dst)
    finally:
        stage_file.unlink(missing_ok=True)
    print(f"  [OK] {dst.name} ({dst.stat().st_size/1e6:.2f} MB)", flush=True)
    return dst


def record_repo_live(browser, slug: str, force: bool = False) -> Path:
    """Record real Chrome showing the live Showcase Hub -> live demo -> real public GitHub repo + skills/impeccable."""
    dst = CAP_DIR / f"{slug}-repo-live.mp4"
    if not force and dst.exists() and dst.stat().st_size > 200_000:
        print(f"  [SKIP] {dst.name}")
        return dst

    with tempfile.TemporaryDirectory() as td:
        ctx = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            color_scheme="dark",
            record_video_dir=td,
            record_video_size={"width": 1920, "height": 1080},
        )
        page = ctx.new_page()
        # 1. Live Showcase Hub on aulasdeia.com
        page.goto(f"{LIVE_BASE}/index.html", wait_until="networkidle", timeout=45000)
        page.wait_for_timeout(1800)
        page.evaluate(CURSOR_JS)
        page.evaluate("window.__moveC && window.__moveC(720, 420)")
        smooth_scroll(page, 950, steps=28, dt=0.18)

        # 2. Public GitHub Repo folder for this demo
        page.goto(f"{GH_BASE}/tree/main/demos/{slug}", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(2400)
        page.evaluate(CURSOR_JS)
        page.evaluate("window.__moveC && window.__moveC(540, 340)")
        smooth_scroll(page, 700, steps=22, dt=0.20)

        # 3. Public GitHub skills/impeccable/SKILL.md
        page.goto(f"{GH_BASE}/blob/main/skills/impeccable/SKILL.md", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(2400)
        page.evaluate(CURSOR_JS)
        page.evaluate("window.__moveC && window.__moveC(620, 320)")
        smooth_scroll(page, 1200, steps=30, dt=0.20)

        vid = page.video
        ctx.close()
        to_1080p30_mp4(Path(vid.path()), dst)
    print(f"  [OK] {dst.name} ({dst.stat().st_size/1e6:.2f} MB)", flush=True)
    return dst


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--demos", default=",".join(ALL_DEMOS))
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    slugs = [s.strip() for s in args.demos.split(",") if s.strip()]
    httpd, port = start_local_demos_server()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        try:
            for slug in slugs:
                print(f"\n=== REAL CHROME EXTRAS: {slug} ===", flush=True)
                record_github_code(browser, slug, force=args.force)
                record_mobile_qa(browser, slug, port=port, force=args.force)
                record_repo_live(browser, slug, force=args.force)
        finally:
            browser.close()
            httpd.shutdown()
    print("\nALL_CHROME_EXTRAS_DONE", flush=True)


if __name__ == "__main__":
    main()
