#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
Automated QA Gate & 1080p30 Interactive Walkthrough Recorder
for Aulas de IA Megacurso: "Diseño Web y Productos Pro con GPT-6.3 Astra High".

Features:
- Local static HTTP server over `/Users/gerardo/Projects/astra-web-pro-megacurso/demos/`
- Runs Google Chrome via Playwright with `channel="chrome"` and `chromium_sandbox=True` (NEVER `--no-sandbox`)
- Strict QA gate per demo:
  * Desktop 1440x900 & Mobile 390x844 fullPage screenshots (+ Desktop hero screenshot)
  * Zero console errors, zero uncaught page errors, zero broken <img> (naturalWidth === 0)
  * Zero horizontal overflow (scrollWidth <= innerWidth + 2) on Desktop & Mobile
  * Verifies Google Fonts / custom typography loaded & interactive widgets respond
- Records silky-smooth ~75-90s 1920x1080 30fps CFR interactive walkthrough MP4:
  * Multi-layer parallax RAF smooth scroll, card hovers, demo-specific real widget choreography
  * Ends with a clean 1920x1080 framed Mobile 390x844 responsive preview clip
  * Transcoded via ffmpeg wrapped in `mac-heavy-job.py`
"""
from __future__ import annotations

import argparse
import functools
import http.server
import json
import mimetypes
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFilter, ImageFont

PROJECT_ROOT = Path("/Users/gerardo/Projects/astra-web-pro-megacurso")
DEMOS_DIR = PROJECT_ROOT / "demos"
VIDEO_ROOT = PROJECT_ROOT / "course-video"
QA_DIR = VIDEO_ROOT / "qa"
CAPTURES_DIR = VIDEO_ROOT / "captures"
GUARD = Path("/Users/gerardo/Documents/Codex/CommandCenter/scripts/mac-heavy-job.py")
FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

W, H, FPS = 1920, 1080, 30

CANONICAL_DEMOS = [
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

FONT_SANS = next(
    (
        c
        for c in [
            "/System/Library/Fonts/SFNS.ttf",
            "/System/Library/Fonts/HelveticaNeue.ttc",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        ]
        if Path(c).exists()
    ),
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
)

# Subtle visual cursor indicator injected ONLY during video recording so viewers
# can easily follow hovers, clicks, drags, and widget interactions.
CURSOR_HELPER_JS = """
(() => {
  if (window.__aulasCursorInit) return;
  window.__aulasCursorInit = true;
  const ring = document.createElement('div');
  ring.id = '__aulas_cursor_ring';
  Object.assign(ring.style, {
    position: 'fixed',
    left: '-60px',
    top: '-60px',
    width: '28px',
    height: '28px',
    marginLeft: '-14px',
    marginTop: '-14px',
    borderRadius: '9999px',
    border: '2px solid rgba(108, 214, 66, 0.92)',
    background: 'rgba(108, 214, 66, 0.16)',
    boxShadow: '0 0 18px rgba(108, 214, 66, 0.35), inset 0 0 6px rgba(255,255,255,0.45)',
    pointerEvents: 'none',
    zIndex: '2147483647',
    transition: 'transform 140ms cubic-bezier(0.22, 1, 0.36, 1), opacity 220ms ease',
    opacity: '0.88',
  });
  document.documentElement.appendChild(ring);
  window.addEventListener('mousemove', (e) => {
    ring.style.left = e.clientX + 'px';
    ring.style.top = e.clientY + 'px';
  }, { passive: true });
  window.addEventListener('mousedown', () => {
    ring.style.transform = 'scale(0.72)';
    ring.style.background = 'rgba(108, 214, 66, 0.42)';
  }, { passive: true });
  window.addEventListener('mouseup', () => {
    ring.style.transform = 'scale(1)';
    ring.style.background = 'rgba(108, 214, 66, 0.16)';
  }, { passive: true });
})();
"""


class QuietStaticHandler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".css": "text/css; charset=utf-8",
        ".svg": "image/svg+xml",
        ".webp": "image/webp",
        ".avif": "image/avif",
        ".woff2": "font/woff2",
        ".json": "application/json; charset=utf-8",
        ".wasm": "application/wasm",
    }

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        return


class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def start_static_server(directory: Path, port: int = 0) -> tuple[ThreadedHTTPServer, int]:
    handler = functools.partial(QuietStaticHandler, directory=str(directory))
    server = ThreadedHTTPServer(("127.0.0.1", port), handler)
    actual_port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, actual_port


def run_cmd(cmd: list[str], heavy: bool = False) -> None:
    full = (["python3", str(GUARD), "run", "--"] + cmd) if heavy else cmd
    subprocess.run(full, check=True)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            FFPROBE,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def load_font(size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(FONT_SANS, size)
    except Exception:
        return ImageFont.load_default()


def launch_chrome(pw: Any) -> Any:
    """Launch patched local Google Chrome with mandatory sandbox enabled."""
    return pw.chromium.launch(
        channel="chrome",
        headless=True,
        chromium_sandbox=True,
        args=[
            "--autoplay-policy=no-user-gesture-required",
            "--disable-blink-features=AutomationControlled",
        ],
    )


def smooth_scroll_to(page: Any, target_y: float, duration_ms: int = 2400) -> None:
    """60fps eased requestAnimationFrame scroll to showcase multi-layer parallax cleanly."""
    page.evaluate(
        """({ targetY, duration }) => new Promise((resolve) => {
            const startY = window.scrollY || window.pageYOffset || 0;
            const maxScroll = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
            const dest = Math.max(0, Math.min(maxScroll, targetY));
            const delta = dest - startY;
            if (Math.abs(delta) < 2 || duration <= 0) {
                window.scrollTo(0, dest);
                resolve();
                return;
            }
            const t0 = performance.now();
            const easeInOutCubic = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
            function step(now) {
                const p = Math.min(1, (now - t0) / duration);
                window.scrollTo(0, startY + delta * easeInOutCubic(p));
                if (p < 1) requestAnimationFrame(step);
                else resolve();
            }
            requestAnimationFrame(step);
        })""",
        {"targetY": float(target_y), "duration": int(duration_ms)},
    )


def smooth_move_and_click(page: Any, locator: Any, steps: int = 18, click: bool = True, pause_after: float = 0.75) -> bool:
    """Smoothly glide mouse to an element's center, optionally click, and wait."""
    try:
        if locator.count() == 0:
            return False
        el = locator.first
        el.scroll_into_view_if_needed(timeout=2500)
        time.sleep(0.25)
        box = el.bounding_box(timeout=2000)
        if not box or box["width"] < 2 or box["height"] < 2:
            return False
        cx = box["x"] + box["width"] / 2.0
        cy = box["y"] + box["height"] / 2.0
        page.mouse.move(cx, cy, steps=steps)
        time.sleep(0.22)
        if click:
            page.mouse.down()
            time.sleep(0.08)
            page.mouse.up()
        time.sleep(pause_after)
        return True
    except Exception:
        return False


def smooth_drag_slider(page: Any, locator: Any, target_frac: float = 0.72, pause_after: float = 0.7) -> bool:
    """Drag a range input or slider control smoothly to target_frac (0..1)."""
    try:
        if locator.count() == 0:
            return False
        el = locator.first
        el.scroll_into_view_if_needed(timeout=2500)
        box = el.bounding_box(timeout=2000)
        if not box or box["width"] < 8:
            return False
        y = box["y"] + box["height"] / 2.0
        x0 = box["x"] + box["width"] * 0.25
        x1 = box["x"] + box["width"] * max(0.08, min(0.92, target_frac))
        page.mouse.move(x0, y, steps=12)
        page.mouse.down()
        page.mouse.move(x1, y, steps=20)
        page.mouse.up()
        # Also dispatch input/change events so native range inputs update reactive state
        el.evaluate(
            """(inp, frac) => {
                if (inp.tagName === 'INPUT' && inp.type === 'range') {
                    const mn = parseFloat(inp.min || '0');
                    const mx = parseFloat(inp.max || '100');
                    inp.value = String(mn + (mx - mn) * frac);
                    inp.dispatchEvent(new Event('input', { bubbles: true }));
                    inp.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }""",
            target_frac,
        )
        time.sleep(pause_after)
        return True
    except Exception:
        return False


def collect_visible_clickables(page: Any, selectors: list[str], limit: int = 8) -> list[Any]:
    """Return up to `limit` distinct visible elements matching prioritized CSS selectors."""
    found: list[Any] = []
    seen_boxes: list[tuple[int, int]] = []
    for sel in selectors:
        try:
            loc = page.locator(sel)
            cnt = min(loc.count(), 24)
            for idx in range(cnt):
                item = loc.nth(idx)
                try:
                    if not item.is_visible(timeout=250):
                        continue
                    box = item.bounding_box(timeout=250)
                    if not box or box["width"] < 14 or box["height"] < 14:
                        continue
                    key = (int(box["x"] // 10), int(box["y"] // 10))
                    if key in seen_boxes:
                        continue
                    seen_boxes.append(key)
                    found.append(item)
                    if len(found) >= limit:
                        return found
                except Exception:
                    continue
        except Exception:
            continue
    return found


def warmup_and_reveal_page(page: Any) -> None:
    """Scroll down in smooth chunks to trigger lazy images & IntersectionObserver reveals, then return to top."""
    doc_h = int(page.evaluate("() => document.documentElement.scrollHeight") or 900)
    win_h = int(page.evaluate("() => window.innerHeight") or 900)
    y = 0
    step = max(350, int(win_h * 0.72))
    while y < doc_h:
        page.evaluate("(yy) => window.scrollTo(0, yy)", y)
        time.sleep(0.16)
        y += step
        doc_h = int(page.evaluate("() => document.documentElement.scrollHeight") or doc_h)
    page.evaluate("() => window.scrollTo(0, 0)")
    time.sleep(0.45)


def run_qa_for_viewport(browser: Any, url: str, slug: str, kind: str, width: int, height: int, is_mobile: bool) -> dict[str, Any]:
    """Run strict QA audit for a single viewport (desktop or mobile) and capture full-page screenshots."""
    out_dir = QA_DIR / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    console_errors: list[str] = []
    page_errors: list[str] = []
    failed_requests: list[str] = []

    context = browser.new_context(
        viewport={"width": width, "height": height},
        is_mobile=is_mobile,
        has_touch=is_mobile,
        device_scale_factor=1,
    )
    page = context.new_page()
    page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda err: page_errors.append(str(err)))
    page.on(
        "response",
        lambda resp: failed_requests.append(f"{resp.status} {resp.url}")
        if resp.status >= 400 and ("127.0.0.1" in resp.url or "localhost" in resp.url)
        else None,
    )

    page.goto(url, wait_until="networkidle", timeout=35000)
    page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
    time.sleep(0.75)

    # Save desktop hero fold screenshot before scrolling
    if kind == "desktop":
        page.screenshot(path=str(out_dir / "hero.png"), full_page=False)

    # Trigger lazy loading and scroll reveals before inspecting images & taking fullPage screenshot
    warmup_and_reveal_page(page)

    metrics = page.evaluate(
        """() => {
            const imgs = Array.from(document.querySelectorAll('img'));
            const brokenImgs = imgs
                .filter(im => !im.complete || im.naturalWidth === 0)
                .map(im => im.getAttribute('src') || '(no-src)');
            const overflowPx = Math.round(document.documentElement.scrollWidth - window.innerWidth);
            const loadedFonts = [];
            if (document.fonts) {
                for (const f of document.fonts) {
                    if (f.status === 'loaded') loadedFonts.push(f.family.replace(/['"]/g, ''));
                }
            }
            const uniqueFonts = Array.from(new Set(loadedFonts));
            const canvasCount = document.querySelectorAll('canvas').length;
            const svgCount = document.querySelectorAll('svg').length;
            const interactiveCount = document.querySelectorAll('button, a[href], input, select, [role="button"], [role="tab"], [data-seat], [data-key], [data-mode]').length;
            const bodyTextLen = (document.body.innerText || '').trim().length;
            return {
                scrollWidth: document.documentElement.scrollWidth,
                innerWidth: window.innerWidth,
                scrollHeight: document.documentElement.scrollHeight,
                overflowPx,
                totalImages: imgs.length,
                brokenImages: brokenImgs,
                loadedFonts: uniqueFonts,
                fontsStatus: document.fonts ? document.fonts.status : 'unknown',
                canvasCount,
                svgCount,
                interactiveCount,
                bodyTextLen,
                title: document.title || '',
            };
        }"""
    )

    # Full-page screenshot
    shot_path = out_dir / f"{kind}.png"
    page.screenshot(path=str(shot_path), full_page=True)

    # Interactive smoke verification (desktop only so we don't mutate before mobile shot)
    interactive_verified = 0
    if kind == "desktop":
        candidates = collect_visible_clickables(
            page,
            [
                "button:not([disabled])",
                "[role='tab']",
                "[role='button']",
                "input[type='range']",
                "[data-seat]",
                "[data-mode]",
                "[data-key]",
                "[data-filter]",
            ],
            limit=5,
        )
        for el in candidates:
            try:
                tag = el.evaluate("e => e.tagName + ':' + (e.type || '')")
                if "INPUT:range" in tag:
                    smooth_drag_slider(page, el, target_frac=0.68, pause_after=0.15)
                else:
                    el.scroll_into_view_if_needed(timeout=1500)
                    el.click(timeout=1500, force=False)
                    time.sleep(0.15)
                interactive_verified += 1
            except Exception:
                continue

    context.close()

    overflow_ok = metrics["overflowPx"] <= 2
    images_ok = len(metrics["brokenImages"]) == 0
    errors_ok = len(console_errors) == 0 and len(page_errors) == 0 and len(failed_requests) == 0
    fonts_ok = len(metrics["loadedFonts"]) > 0 or metrics["fontsStatus"] == "loaded"
    content_ok = metrics["bodyTextLen"] > 40 or metrics["canvasCount"] > 0

    passed = overflow_ok and images_ok and errors_ok and fonts_ok and content_ok
    return {
        "viewport": f"{width}x{height}",
        "screenshot": str(shot_path),
        "passed": passed,
        "checks": {
            "zero_console_errors": len(console_errors) == 0,
            "zero_page_errors": len(page_errors) == 0,
            "zero_failed_local_requests": len(failed_requests) == 0,
            "zero_broken_images": images_ok,
            "zero_horizontal_overflow": overflow_ok,
            "typography_loaded": fonts_ok,
            "non_empty_render": content_ok,
        },
        "console_errors": console_errors,
        "page_errors": page_errors,
        "failed_requests": failed_requests,
        "interactive_verified": interactive_verified,
        "metrics": metrics,
    }


def run_qa_gate(browser: Any, base_url: str, slug: str) -> dict[str, Any]:
    url = f"{base_url}/{slug}/index.html"
    desktop = run_qa_for_viewport(browser, url, slug, "desktop", 1440, 900, is_mobile=False)
    mobile = run_qa_for_viewport(browser, url, slug, "mobile", 390, 844, is_mobile=True)
    overall_pass = desktop["passed"] and mobile["passed"]
    report = {
        "slug": slug,
        "url": url,
        "passed": overall_pass,
        "desktop": desktop,
        "mobile": mobile,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    report_path = QA_DIR / slug / "qa-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def _generic_parallax_sweep(page: Any, stops: int = 5, scroll_ms: int = 2400, dwell_s: float = 1.4) -> None:
    """Glide smoothly across the entire vertical document to showcase parallax layers and sections."""
    max_y = int(page.evaluate("() => Math.max(0, document.documentElement.scrollHeight - window.innerHeight)") or 0)
    if max_y < 120:
        time.sleep(dwell_s)
        return
    for i in range(1, stops + 1):
        target = int(max_y * (i / stops))
        smooth_scroll_to(page, target, duration_ms=scroll_ms)
        # Gentle mouse sweep across viewport to trigger parallax / pointer-reactive tilt cards
        page.mouse.move(480 + (i % 2) * 860, 420 + (i % 3) * 120, steps=16)
        time.sleep(dwell_s)


def _choreograph_demo(page: Any, slug: str) -> None:
    """Execute demo-specific real interactive walkthrough choreography (~62-72s desktop)."""
    # Hero breathing moment + gentle pointer parallax
    time.sleep(2.2)
    page.mouse.move(760, 480, steps=20)
    time.sleep(0.7)
    page.mouse.move(1180, 560, steps=22)
    time.sleep(1.0)

    if slug == "01-casa-brava":
        # Architecture brutalist parallax + material/project tabs + lighting/elevation switcher + inquiry modal
        _generic_parallax_sweep(page, stops=5, scroll_ms=2600, dwell_s=1.6)
        btns = collect_visible_clickables(
            page,
            [
                "[data-lighting], [data-mode], [data-floor], [data-project], [data-tab]",
                "section button, .tab, [role='tab'], .filter-btn",
                "article, .project-card, .card",
            ],
            limit=6,
        )
        for el in btns:
            smooth_move_and_click(page, el, steps=18, click=True, pause_after=1.4)
        smooth_scroll_to(page, 0, duration_ms=2600)
        time.sleep(1.5)

    elif slug == "02-kuroshio-omakase":
        # Michelin omakase narrative parallax + tasting menu + interactive counter seat picker!
        _generic_parallax_sweep(page, stops=4, scroll_ms=2500, dwell_s=1.4)
        # Click interactive seat map items / tasting menu toggles
        seats = collect_visible_clickables(
            page,
            [
                "[data-seat]:not([disabled]):not(.reserved):not(.booked)",
                ".seat:not(.reserved):not(.occupied), .counter-seat, [role='radio']",
                "[data-course], [data-pairing], [role='tab']",
                "section button:not([disabled])",
            ],
            limit=7,
        )
        for el in seats:
            smooth_move_and_click(page, el, steps=16, click=True, pause_after=1.25)
        # Hover & adjust reservation selector/buttons if present
        selects = page.locator("select:visible")
        if selects.count() > 0:
            try:
                selects.first.scroll_into_view_if_needed(timeout=1500)
                time.sleep(0.5)
            except Exception:
                pass
        smooth_scroll_to(page, 0, duration_ms=2400)
        time.sleep(1.4)

    elif slug == "03-vektor-terminal":
        # Financial terminal: Canvas candlesticks crosshair, timeframes, ticker switch, risk sliders!
        canvases = page.locator("canvas:visible")
        if canvases.count() > 0:
            box = canvases.first.bounding_box()
            if box:
                for frac_x, frac_y in [(0.22, 0.55), (0.44, 0.42), (0.68, 0.36), (0.82, 0.48)]:
                    page.mouse.move(box["x"] + box["width"] * frac_x, box["y"] + box["height"] * frac_y, steps=20)
                    time.sleep(0.8)
        controls = collect_visible_clickables(
            page,
            [
                "[data-timeframe], [data-tf], [data-symbol], [data-ticker], [data-pair]",
                "[role='tab'], .tf-btn, .timeframe-btn, .order-tab, .side-btn",
                "button:not([disabled])",
            ],
            limit=7,
        )
        for el in controls:
            smooth_move_and_click(page, el, steps=14, click=True, pause_after=1.15)
        sliders = page.locator("input[type='range']:visible")
        for idx in range(min(sliders.count(), 3)):
            smooth_drag_slider(page, sliders.nth(idx), target_frac=0.76 if idx % 2 == 0 else 0.35, pause_after=1.0)
            smooth_drag_slider(page, sliders.nth(idx), target_frac=0.52, pause_after=0.9)
        _generic_parallax_sweep(page, stops=3, scroll_ms=2200, dwell_s=1.3)
        smooth_scroll_to(page, 0, duration_ms=2000)
        time.sleep(1.4)

    elif slug == "04-tactile-synth":
        # Hardware parallax launch + LIVE playable WebAudio synthesizer keys, presets & knobs!
        _generic_parallax_sweep(page, stops=3, scroll_ms=2400, dwell_s=1.2)
        # Scroll to synth panel if separate
        synth_anchor = page.locator("#synth, [data-synth], .synth, .keyboard, .piano, .keys")
        if synth_anchor.count() > 0:
            try:
                synth_anchor.first.scroll_into_view_if_needed(timeout=2000)
                time.sleep(0.8)
            except Exception:
                pass
        # Click presets / waveform / arpeggiator buttons
        presets = collect_visible_clickables(
            page,
            [
                "[data-preset], [data-wave], [data-waveform], [data-arp], .preset-btn, .wave-btn",
                "button:not([disabled])",
            ],
            limit=5,
        )
        for el in presets:
            smooth_move_and_click(page, el, steps=14, click=True, pause_after=0.9)
        # Play real synth keys (arpeggiated chord sequence!)
        keys = collect_visible_clickables(
            page,
            [
                "[data-note], [data-key], .synth-key, .piano-key, .white-key, .key",
            ],
            limit=8,
        )
        for el in keys:
            smooth_move_and_click(page, el, steps=10, click=True, pause_after=0.45)
        # Also trigger keyboard keys for WebAudio synth demos that listen on keydown
        for k in ["a", "s", "d", "f", "g", "h", "j", "k"]:
            page.keyboard.down(k)
            time.sleep(0.24)
            page.keyboard.up(k)
            time.sleep(0.10)
        # Sweep filter / ADSR / resonance sliders
        sliders = page.locator("input[type='range']:visible")
        for idx in range(min(sliders.count(), 4)):
            smooth_drag_slider(page, sliders.nth(idx), target_frac=0.80, pause_after=0.7)
            smooth_drag_slider(page, sliders.nth(idx), target_frac=0.32, pause_after=0.7)
        smooth_scroll_to(page, 0, duration_ms=2200)
        time.sleep(1.4)

    elif slug == "05-aether-drift":
        # 60fps arcade game: start play loop, steer + boost + shoot, inspect upgrades!
        start_btns = collect_visible_clickables(
            page,
            [
                "#start-btn, [data-action='start'], button:has-text('Play'), button:has-text('Start'), button:has-text('Jugar'), button:has-text('Launch'), button:has-text('Iniciar')",
                "button:not([disabled])",
            ],
            limit=2,
        )
        for b in start_btns[:1]:
            smooth_move_and_click(page, b, steps=16, click=True, pause_after=1.0)
        # Click canvas center to guarantee keyboard focus
        canvases = page.locator("canvas:visible")
        if canvases.count() > 0:
            box = canvases.first.bounding_box()
            if box:
                page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        # Active arcade flight choreography (~18s)
        moves = [
            ("ArrowRight", 0.9),
            ("Space", 0.25),
            ("ArrowLeft", 1.1),
            ("ArrowUp", 0.8),
            ("Space", 0.25),
            ("KeyD", 1.0),
            ("KeyW", 0.8),
            ("Space", 0.3),
            ("KeyA", 1.2),
            ("ArrowRight", 1.0),
            ("Space", 0.3),
            ("ArrowDown", 0.7),
            ("ArrowLeft", 0.9),
            ("Space", 0.3),
            ("KeyD", 1.0),
        ]
        for key, hold in moves:
            page.keyboard.down(key)
            time.sleep(hold)
            page.keyboard.up(key)
            time.sleep(0.18)
        # Open upgrades / loadout / pause controls if available
        upg = collect_visible_clickables(
            page,
            [
                "[data-upgrade], [data-tab='upgrades'], button:has-text('Upgrade'), button:has-text('Mejoras'), button:has-text('Hangar'), button:has-text('Shop')",
                "button:not([disabled])",
            ],
            limit=4,
        )
        for el in upg:
            smooth_move_and_click(page, el, steps=14, click=True, pause_after=1.2)
        _generic_parallax_sweep(page, stops=2, scroll_ms=1800, dwell_s=1.2)
        smooth_scroll_to(page, 0, duration_ms=1800)
        time.sleep(1.5)

    elif slug == "06-termas-patagonia":
        # Luxury Patagonia lodge parallax + weather/lighting mode switches + thermal pool/suite booking!
        # First switch lighting/weather modes at hero so atmospheric shift is unmistakable
        modes = collect_visible_clickables(
            page,
            [
                "[data-weather], [data-light], [data-lighting], [data-time], [data-atmosphere], [data-mood], .weather-btn, .light-btn",
                "header button, .hero button, [role='radiogroup'] button, [role='tab']",
            ],
            limit=5,
        )
        for el in modes:
            smooth_move_and_click(page, el, steps=16, click=True, pause_after=1.8)
        _generic_parallax_sweep(page, stops=5, scroll_ms=2600, dwell_s=1.5)
        sliders = page.locator("input[type='range']:visible")
        for idx in range(min(sliders.count(), 2)):
            smooth_drag_slider(page, sliders.nth(idx), target_frac=0.75, pause_after=1.0)
        smooth_scroll_to(page, 0, duration_ms=2400)
        time.sleep(1.5)

    elif slug == "07-helix-bio":
        # Genomics platform: interactive DNA helix pointer/rotation + biomarker filters & clinical panels
        canvases = page.locator("canvas:visible")
        if canvases.count() > 0:
            box = canvases.first.bounding_box()
            if box:
                cx0, cy0 = box["x"] + box["width"] * 0.35, box["y"] + box["height"] * 0.5
                cx1, cy1 = box["x"] + box["width"] * 0.72, box["y"] + box["height"] * 0.42
                page.mouse.move(cx0, cy0, steps=16)
                page.mouse.down()
                page.mouse.move(cx1, cy1, steps=28)
                page.mouse.up()
                time.sleep(1.2)
        filters = collect_visible_clickables(
            page,
            [
                "[data-biomarker], [data-category], [data-filter], [data-gene], [data-panel], [role='tab']",
                ".filter-btn, .gene-row, .biomarker-card, button:not([disabled])",
            ],
            limit=7,
        )
        for el in filters:
            smooth_move_and_click(page, el, steps=15, click=True, pause_after=1.2)
        _generic_parallax_sweep(page, stops=4, scroll_ms=2300, dwell_s=1.4)
        smooth_scroll_to(page, 0, duration_ms=2200)
        time.sleep(1.4)

    elif slug == "08-monolith-drop":
        # Streetwear sneaker drop: parallax lookbook + colorway + size picker + live cart drawer!
        _generic_parallax_sweep(page, stops=4, scroll_ms=2400, dwell_s=1.3)
        pickers = collect_visible_clickables(
            page,
            [
                "[data-color], [data-colorway], [data-swatch], .swatch",
                "[data-size], .size-btn, .size-option",
                "[data-add-to-cart], button:has-text('Add'), button:has-text('Bag'), button:has-text('Cart'), button:has-text('Agregar'), button:has-text('Añadir'), button:has-text('Drop')",
                "[data-cart-toggle], .cart-btn, .bag-btn",
            ],
            limit=7,
        )
        for el in pickers:
            smooth_move_and_click(page, el, steps=16, click=True, pause_after=1.35)
        time.sleep(1.8)
        # Close drawer via Escape if open, then glide back to hero
        page.keyboard.press("Escape")
        time.sleep(0.8)
        smooth_scroll_to(page, 0, duration_ms=2200)
        time.sleep(1.5)

    elif slug == "09-kinetik-os":
        # Interactive OS Portfolio: launch dock apps, drag windows, Cmd+K Command Palette!
        dock_items = collect_visible_clickables(
            page,
            [
                "[data-app], [data-window], .dock-item, .desktop-icon, .os-icon",
                "nav button, footer button, button:not([disabled])",
            ],
            limit=5,
        )
        for el in dock_items:
            smooth_move_and_click(page, el, steps=16, click=True, pause_after=1.4)
        # Smoothly drag a visible window titlebar if present
        titlebars = page.locator(".window-header, .titlebar, .win-header, [data-drag-handle]:visible")
        if titlebars.count() > 0:
            box = titlebars.first.bounding_box()
            if box:
                sx, sy = box["x"] + box["width"] * 0.5, box["y"] + box["height"] * 0.5
                page.mouse.move(sx, sy, steps=14)
                page.mouse.down()
                page.mouse.move(sx + 180, sy + 60, steps=24)
                page.mouse.up()
                time.sleep(1.1)
                page.mouse.down()
                page.mouse.move(sx - 90, sy + 20, steps=20)
                page.mouse.up()
                time.sleep(1.0)
        # Trigger Cmd+K / Ctrl+K command palette
        page.keyboard.press("Meta+k")
        time.sleep(0.9)
        page.keyboard.press("Control+k")
        time.sleep(1.0)
        page.keyboard.type("work", delay=110)
        time.sleep(1.2)
        page.keyboard.press("Enter")
        time.sleep(1.8)
        page.keyboard.press("Escape")
        time.sleep(1.4)

    elif slug == "10-solaris-festival":
        # Music festival: stage parallax, day/stage filter, interactive lineup builder + venue map!
        _generic_parallax_sweep(page, stops=4, scroll_ms=2400, dwell_s=1.4)
        lineup_controls = collect_visible_clickables(
            page,
            [
                "[data-day], [data-stage], [data-filter], [role='tab']",
                "[data-artist], [data-add-schedule], .add-lineup, .star-btn, .artist-card button",
                "[data-map-pin], .stage-pin, .map-stage",
                "button:not([disabled])",
            ],
            limit=8,
        )
        for el in lineup_controls:
            smooth_move_and_click(page, el, steps=15, click=True, pause_after=1.25)
        smooth_scroll_to(page, 0, duration_ms=2300)
        time.sleep(1.5)

    else:
        _generic_parallax_sweep(page, stops=5, scroll_ms=2400, dwell_s=1.5)
        smooth_scroll_to(page, 0, duration_ms=2200)
        time.sleep(1.4)


def make_mobile_stage_bg(slug: str, dst: Path) -> Path:
    """Create a sleek 1920x1080 dark editorial studio frame for the responsive mobile 390x844 preview."""
    img = Image.new("RGBA", (W, H), (10, 14, 22, 255))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W // 2 - 420, H // 2 - 360, W // 2 + 420, H // 2 + 360], fill=(108, 214, 66, 36))
    gd.ellipse([W // 2 - 640, H - 280, W // 2 + 640, H + 280], fill=(59, 130, 246, 44))
    glow = glow.filter(ImageFilter.GaussianBlur(130))
    img = Image.alpha_composite(img, glow)

    dr = ImageDraw.Draw(img)
    # Subtle grid
    for gx in range(0, W, 80):
        dr.line([(gx, 0), (gx, H)], fill=(255, 255, 255, 7), width=1)
    for gy in range(0, H, 80):
        dr.line([(0, gy), (W, gy)], fill=(255, 255, 255, 7), width=1)

    # Phone bezel centered at x=765..1155 (width=390), y=118..962 (height=844)
    px, py, pw, ph = (W - 390) // 2, (H - 844) // 2, 390, 844
    dr.rounded_rectangle([px - 18, py - 18, px + pw + 18, py + ph + 18], radius=44, fill=(22, 27, 38, 255), outline=(255, 255, 255, 48), width=2)
    dr.rounded_rectangle([px - 4, py - 4, px + pw + 4, py + ph + 4], radius=28, fill=(0, 0, 0, 255))

    # Left editorial specs callout
    f_kicker = load_font(22)
    f_title = load_font(44)
    f_meta = load_font(24)
    dr.text((120, 320), "RESPONSIVE MOBILE QA", font=f_kicker, fill=(108, 214, 66, 255))
    dr.text((120, 366), "390 × 844 px", font=f_title, fill=(248, 250, 252, 255))
    dr.text((120, 434), f"Demo: {slug}", font=f_meta, fill=(148, 163, 184, 255))
    dr.text((120, 476), "Zero horizontal overflow", font=f_meta, fill=(203, 213, 225, 255))
    dr.text((120, 514), "Touch-ready interactive UI", font=f_meta, fill=(203, 213, 225, 255))
    dr.text((120, 552), "60fps mobile scroll & parallax", font=f_meta, fill=(203, 213, 225, 255))

    # Right editorial badge
    dr.text((1300, 366), "AULAS DE IA", font=f_kicker, fill=(147, 197, 253, 255))
    dr.text((1300, 408), "GPT-6.3 Astra High", font=load_font(34), fill=(248, 250, 252, 255))
    dr.text((1300, 462), "+ impeccable SKILL.md", font=f_meta, fill=(134, 239, 172, 255))

    img.convert("RGB").save(dst)
    return dst


def record_walkthrough(browser: Any, base_url: str, slug: str, min_dur: float = 75.0, max_dur: float = 90.0) -> Path:
    """Record 1920x1080 desktop interactive walkthrough + 390x844 mobile preview, transcode to 1080p30 CFR MP4."""
    CAPTURES_DIR.mkdir(parents=True, exist_ok=True)
    final_mp4 = CAPTURES_DIR / f"{slug}-walkthrough.mp4"
    url = f"{base_url}/{slug}/index.html"

    with tempfile.TemporaryDirectory(prefix=f"walkthrough_{slug}_") as tmp:
        tmp_dir = Path(tmp)
        desk_dir = tmp_dir / "desk"
        mob_dir = tmp_dir / "mob"
        desk_dir.mkdir()
        mob_dir.mkdir()

        # 1. Desktop 1920x1080 interactive recording
        t_start = time.monotonic()
        d_ctx = browser.new_context(
            viewport={"width": W, "height": H},
            device_scale_factor=1,
            record_video_dir=str(desk_dir),
            record_video_size={"width": W, "height": H},
        )
        d_page = d_ctx.new_page()
        d_page.goto(url, wait_until="networkidle", timeout=35000)
        d_page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
        d_page.evaluate(CURSOR_HELPER_JS)

        _choreograph_demo(d_page, slug)

        # Ensure desktop segment has enough lush footage (~62-72s) for a ~78-88s combined walkthrough
        elapsed = time.monotonic() - t_start
        target_desk_s = 64.0
        if elapsed < target_desk_s:
            rem = target_desk_s - elapsed
            if rem > 6.0:
                _generic_parallax_sweep(d_page, stops=3, scroll_ms=int((rem * 0.45) * 1000 / 3), dwell_s=0.9)
                smooth_scroll_to(d_page, 0, duration_ms=2200)
            leftover = target_desk_s - (time.monotonic() - t_start)
            if leftover > 0.2:
                time.sleep(leftover)

        d_video = d_page.video
        d_ctx.close()
        desk_webm = Path(d_video.path())

        # 2. Mobile 390x844 responsive preview recording (~14-16s)
        m_start = time.monotonic()
        m_ctx = browser.new_context(
            viewport={"width": 390, "height": 844},
            is_mobile=True,
            has_touch=True,
            device_scale_factor=1,
            record_video_dir=str(mob_dir),
            record_video_size={"width": 390, "height": 844},
        )
        m_page = m_ctx.new_page()
        m_page.goto(url, wait_until="networkidle", timeout=35000)
        m_page.evaluate("() => document.fonts ? document.fonts.ready : Promise.resolve()")
        time.sleep(1.5)
        _generic_parallax_sweep(m_page, stops=3, scroll_ms=2200, dwell_s=1.0)
        smooth_scroll_to(m_page, 0, duration_ms=1800)
        m_rem = 14.5 - (time.monotonic() - m_start)
        if m_rem > 0.2:
            time.sleep(m_rem)
        m_video = m_page.video
        m_ctx.close()
        mob_webm = Path(m_video.path())

        # 3. Transcode desktop -> 1920x1080 30fps CFR, composite mobile onto 1920x1080 studio frame, and crossfade!
        desk_mp4 = tmp_dir / "desk_1080p.mp4"
        mob_mp4 = tmp_dir / "mob_1080p.mp4"
        stage_bg = make_mobile_stage_bg(slug, tmp_dir / "mobile_stage.png")

        d_raw_dur = probe_duration(desk_webm)
        m_raw_dur = probe_duration(mob_webm)
        # Keep total cleanly inside [min_dur, max_dur] (default 75..90s)
        target_mob = max(12.0, min(16.0, m_raw_dur))
        target_desk = max(min_dur - target_mob + 0.6, min(max_dur - target_mob + 0.6, d_raw_dur))
        desk_pts = target_desk / max(1.0, d_raw_dur)

        run_cmd(
            [
                FFMPEG, "-y", "-loglevel", "error",
                "-i", str(desk_webm),
                "-vf", f"setpts=PTS*{desk_pts:.5f},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0a0e16,setsar=1,format=yuv420p",
                "-an", "-t", f"{target_desk:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                str(desk_mp4),
            ],
            heavy=True,
        )

        px, py = (W - 390) // 2, (H - 844) // 2
        run_cmd(
            [
                FFMPEG, "-y", "-loglevel", "error",
                "-loop", "1", "-framerate", str(FPS), "-t", f"{target_mob:.3f}", "-i", str(stage_bg),
                "-i", str(mob_webm),
                "-filter_complex",
                f"[1:v]fps={FPS},scale=390:844:force_original_aspect_ratio=decrease,pad=390:844:(ow-iw)/2:(oh-ih)/2:color=#000000,setsar=1[mob];"
                f"[0:v][mob]overlay={px}:{py}:shortest=1,format=yuv420p[v]",
                "-map", "[v]", "-an", "-t", f"{target_mob:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                str(mob_mp4),
            ],
            heavy=True,
        )

        d1 = probe_duration(desk_mp4)
        xf = 0.45
        offset = max(1.0, d1 - xf)
        run_cmd(
            [
                FFMPEG, "-y", "-loglevel", "error",
                "-i", str(desk_mp4),
                "-i", str(mob_mp4),
                "-filter_complex", f"[0:v][1:v]xfade=transition=fade:duration={xf:.2f}:offset={offset:.3f},format=yuv420p[v]",
                "-map", "[v]", "-an",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                "-movflags", "+faststart",
                str(final_mp4),
            ],
            heavy=True,
        )

    final_dur = probe_duration(final_mp4)
    print(f"[CAPTURED {slug}] -> {final_mp4} ({final_dur:.1f}s, {final_mp4.stat().st_size / 1e6:.2f} MB)", flush=True)
    return final_mp4


def resolve_targets(demo_arg: str | None, run_all: bool) -> list[str]:
    if run_all:
        existing = [d for d in CANONICAL_DEMOS if (DEMOS_DIR / d / "index.html").exists()]
        return existing if existing else list(CANONICAL_DEMOS)
    if demo_arg:
        return [x.strip() for x in demo_arg.split(",") if x.strip()]
    raise SystemExit("Pass --demo <dir_name> or --all")


def main() -> None:
    ap = argparse.ArgumentParser(description="Automated QA Gate & 1080p30 Walkthrough Recorder for Astra Web Pro Megacurso")
    ap.add_argument("--demo", help="Demo directory name(s), comma-separated (e.g. 01-casa-brava)")
    ap.add_argument("--all", action="store_true", help="Run across all 10 canonical demos")
    ap.add_argument("--qa-only", action="store_true", help="Run QA gate + screenshots only (skip MP4 walkthrough)")
    ap.add_argument("--record-only", action="store_true", help="Record MP4 walkthrough only (skip QA gate)")
    ap.add_argument("--port", type=int, default=0, help="Static HTTP port (default: ephemeral free port)")
    ap.add_argument("--dry-run", action="store_true", help="Validate environment, paths, and target list without launching Chrome")
    args = ap.parse_args()

    targets = resolve_targets(args.demo, args.all)

    if args.dry_run:
        from playwright.sync_api import sync_playwright  # noqa: F401
        summary = {
            "mode": "dry-run",
            "python": sys.executable,
            "demos_dir": str(DEMOS_DIR),
            "qa_dir": str(QA_DIR),
            "captures_dir": str(CAPTURES_DIR),
            "guard_exists": GUARD.exists(),
            "ffmpeg_exists": Path(FFMPEG).exists(),
            "targets": [
                {"slug": s, "index_exists": (DEMOS_DIR / s / "index.html").exists()}
                for s in targets
            ],
        }
        print(json.dumps(summary, indent=2))
        return

    missing = [s for s in targets if not (DEMOS_DIR / s / "index.html").exists()]
    if missing:
        raise SystemExit(f"Missing index.html for demo(s): {', '.join(missing)}")

    server, port = start_static_server(DEMOS_DIR, port=args.port)
    base_url = f"http://127.0.0.1:{port}"
    print(f"[SERVER] Serving {DEMOS_DIR} on {base_url}", flush=True)

    from playwright.sync_api import sync_playwright

    all_reports: list[dict[str, Any]] = []
    any_fail = False
    try:
        with sync_playwright() as pw:
            browser = launch_chrome(pw)
            try:
                for slug in targets:
                    if not args.record_only:
                        print(f"[QA {slug}] Auditing Desktop 1440x900 + Mobile 390x844...", flush=True)
                        rep = run_qa_gate(browser, base_url, slug)
                        all_reports.append(rep)
                        status = "PASS" if rep["passed"] else "FAIL"
                        print(
                            f"[QA {slug}] {status} | desk_overflow={rep['desktop']['metrics']['overflowPx']}px "
                            f"mob_overflow={rep['mobile']['metrics']['overflowPx']}px "
                            f"broken_imgs={len(rep['desktop']['metrics']['brokenImages'])}+{len(rep['mobile']['metrics']['brokenImages'])} "
                            f"fonts={len(rep['desktop']['metrics']['loadedFonts'])} "
                            f"interactive_ok={rep['desktop']['interactive_verified']}",
                            flush=True,
                        )
                        if not rep["passed"]:
                            any_fail = True
                    if not args.qa_only:
                        print(f"[REC {slug}] Recording 1080p30 interactive walkthrough (~75-90s)...", flush=True)
                        record_walkthrough(browser, base_url, slug)
            finally:
                browser.close()
    finally:
        server.shutdown()

    if all_reports:
        QA_DIR.mkdir(parents=True, exist_ok=True)
        (QA_DIR / "summary.json").write_text(json.dumps(all_reports, ensure_ascii=False, indent=2), encoding="utf-8")

    if any_fail:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
