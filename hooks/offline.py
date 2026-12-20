"""The guide, offline: a bundle Bookshelf downloads and shows in its own viewer.

Bookshelf (Online tools > Bookshelf guide) fetches offline/guide.json, and
offline/bookshelf-guide.zip when that names a guide it does not have yet. The
viewer is KOReader's HTML widget (MuPDF), which reads plain HTML and simple
CSS: no scripts, no flexbox, no background images, no inline SVG, no video.
So each page's article (the content, without Material's own layout) is
rewritten here into what MuPDF draws well:

- links to other pages become bsg:<page>.html#anchor, which the viewer
  follows; links to a heading on the same page stay #anchor; anything else is
  a full web address, which the viewer offers as a QR code
- images are resized for an e-reader (at most IMG_MAX wide) and saved as JPEG,
  or PNG where they have transparency; light/dark pairs keep the light one
- clips show their poster and the step-by-step list the site keeps for screen
  readers; planks become one picture; tabs are laid out one after another;
  inline SVG icons become small image files

The bundle holds pages/<page>.html (body only), img/, style.css and guide.json
(the nav tree, each page's title and headings, the version stamp). Its id is
a hash of the content, so the daily rebuild does not offer the same guide to
devices again. Nothing here changes the website itself.
"""
import hashlib
import io
import json
import logging
import os
import posixpath
import re
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlsplit

from bs4 import BeautifulSoup, NavigableString
from PIL import Image

log = logging.getLogger("mkdocs.hooks.offline")

FORMAT = 1
IMG_MAX = 800          # px; e-reader screens are 1072-1264 wide, less margins
JPEG_QUALITY = 70
ZIP_DATE = (2026, 1, 1, 0, 0, 0)   # fixed, so the same content zips the same

_pages = {}      # src_uri -> {title, url, html, toc}
_nav = []


_skip = False


# `mkdocs serve` rebuilds on every save: the bundle (several seconds of image
# work) is left out there unless OFFLINE_GUIDE=1 asks for it.
def on_startup(command, dirty):
    global _skip
    _skip = command == "serve" and os.environ.get("OFFLINE_GUIDE") != "1"


def on_pre_build(config):
    _pages.clear()
    _nav.clear()


def on_nav(nav, config, files):
    def walk(items):
        out = []
        for it in items:
            if it.is_section:
                out.append({"title": it.title, "children": walk(it.children)})
            elif it.is_page:
                out.append({"title": it.title, "page": page_file(it.file.src_uri)})
        return out
    _nav.extend(walk(nav.items))
    return nav


def on_page_content(html, page, config, files):
    toc = []

    def walk(items, level):
        for t in items:
            toc.append({"id": t.id, "title": t.title, "level": level})
            walk(t.children, level + 1)
    walk(page.toc.items, 1)
    _pages[page.file.src_uri] = {"title": page.title, "url": page.url, "html": html, "toc": toc}
    return html


def page_file(src_uri):
    return re.sub(r"\.md$", ".html", src_uri)


# --- the rewrite -------------------------------------------------------------

# SVG attribute names html.parser lower-cases.
_SVG_CASE = {"viewbox": "viewBox", "preserveaspectratio": "preserveAspectRatio",
             "gradientunits": "gradientUnits", "gradienttransform": "gradientTransform",
             "patternunits": "patternUnits", "clippathunits": "clipPathUnits"}


class Bundle:
    def __init__(self, config):
        self.site = Path(config["site_dir"])
        self.site_url = config.get("site_url") or "/"
        self.files = {}          # zip path -> bytes
        self.img_cache = {}      # site path -> zip path
        self.url_to_page = {}    # "organise/hardcover/" -> "organise/hardcover.html"
        for src, p in _pages.items():
            self.url_to_page[p["url"]] = page_file(src)

    def add(self, path, data):
        self.files[path] = data
        return path

    # A site path ("assets/ui/x.png") to the bundle's copy, or None.
    def image(self, site_path):
        if site_path in self.img_cache:
            return self.img_cache[site_path]
        src = self.site / site_path
        if not src.is_file():
            log.warning("offline: missing image %s", site_path)
            self.img_cache[site_path] = None
            return None
        key = hashlib.sha1(site_path.encode()).hexdigest()[:12]
        if src.suffix.lower() == ".svg":
            out = self.add(f"img/{key}.svg", src.read_bytes())
        else:
            out = self.raster(Image.open(src), key)
        self.img_cache[site_path] = out
        return out

    def raster(self, im, key, max_w=IMG_MAX):
        im.load()
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
        if alpha:
            im.convert("RGBA").save(buf, "PNG", optimize=True)
            return self.add(f"img/{key}.png", buf.getvalue())
        im.convert("RGB").save(buf, "JPEG", quality=JPEG_QUALITY, optimize=True)
        return self.add(f"img/{key}.jpg", buf.getvalue())

    # One picture of a plank: the middle tiled, the two ends laid over it,
    # as the plugin draws it.
    def plank(self, timber, width=IMG_MAX):
        key = f"plank-{timber}-{width}"
        if key in self.img_cache:
            return self.img_cache[key]
        base = self.site / "assets/ui/planks"
        try:
            mid = Image.open(base / f"{timber}-middle.png").convert("RGBA")
            left = Image.open(base / f"{timber}-left.png").convert("RGBA")
            right = Image.open(base / f"{timber}-right.png").convert("RGBA")
        except OSError:
            log.warning("offline: missing plank %s", timber)
            self.img_cache[key] = None
            return None
        h = mid.height
        out = Image.new("RGBA", (width, h), (0, 0, 0, 0))
        x = 0
        while x < width:
            out.alpha_composite(mid, (x, 0))
            x += mid.width
        out.alpha_composite(left, (0, 0))
        out.alpha_composite(right, (width - right.width, 0))
        path = self.raster(out, hashlib.sha1(key.encode()).hexdigest()[:12], max_w=width)
        self.img_cache[key] = path
        return path

    # A link or image address, resolved against the page, to a site path.
    def site_path(self, page_url, href):
        absu = urljoin("/" + page_url, href)
        return urlsplit(absu).path.lstrip("/")

    def rewrite(self, src_uri):
        p = _pages[src_uri]
        soup = BeautifulSoup(p["html"], "html.parser")
        url = p["url"]

        for el in soup.select("a.headerlink, script, style, .bs-wall, noscript"):
            el.decompose()
        # Crumbs: the visible separator stays, the screen-reader copy goes.
        for el in soup.select(".crumbs .bs-sr"):
            el.decompose()
        # MuPDF draws no border round inline text, so the pills read as
        # bold words: the separator gets room either side.
        for el in soup.select(".crumbs .sep"):
            el.string = " \u203a "
        # Buttons side by side are plain links too, and MuPDF ignores margins
        # on inline text: a dot between them keeps them apart.
        for el in soup.select("a.md-button + a.md-button"):
            el.insert_before(" \u00b7 ")

        # Clips: the poster, the title, and the step list made visible.
        for fig in soup.select("figure.clip"):
            video = fig.find("video")
            if video:
                img = soup.new_tag("img", src=video.get("poster", ""), alt="")
                img["class"] = ["poster"]
                video.replace_with(img)
            for sr in fig.select(".bs-sr"):
                sr["class"] = ["steps"]
        for el in soup.select(".bs-sr"):
            el.decompose()
        # MuPDF shrinks a picture to whatever is left of the screen (the
        # second of two stacked stills came out thumbnail-sized), and ignores
        # page-break CSS. A table row is never shrunk: it moves to the next
        # screen whole. So a group of stills goes side by side in a one-row
        # table, as on the site, and every other clip, device screen and
        # screenshot sits in a one-cell table of its own.
        for group in soup.select("div.clips"):
            figs = group.find_all("figure", recursive=False)
            if len(figs) < 2:
                continue
            if all("still" in (f.get("class") or []) for f in figs):
                table = soup.new_tag("table")
                table["class"] = ["stillrow"]
                tr = soup.new_tag("tr")
                table.append(tr)
                for f in figs:
                    td = soup.new_tag("td")
                    td["class"] = ["w%d" % len(figs)]
                    tr.append(td)
                    td.append(f.extract())
                group.replace_with(table)
        for fig in soup.select("figure.clip, figure.device, figure.shot"):
            if fig.find_parent("table") is not None:
                continue
            table = soup.new_tag("table")
            table["class"] = ["picture"]
            tr = soup.new_tag("tr")
            td = soup.new_tag("td")
            table.append(tr)
            tr.append(td)
            fig.replace_with(table)
            td.append(fig)

        # Planks and timber swatches: one composed picture each.
        for div in soup.select("div.timber"):
            plank = div.select_one(".plank")
            timber = self._timber_of(plank)
            tag = div.select_one(".tag")
            new = soup.new_tag("div")
            new["class"] = ["timber"]
            path = self.plank(timber, 300) if timber else None
            if path:
                new.append(soup.new_tag("img", src=path, alt=""))
            if tag:
                new.append(tag)
            div.replace_with(new)
        for div in soup.select("div.plank"):
            timber = self._timber_of(div)
            path = self.plank(timber) if timber else None
            new = soup.new_tag("div")
            new["class"] = ["plankrow"]
            if path:
                new.append(soup.new_tag("img", src=path, alt=""))
            div.replace_with(new)

        # Tabs: each label above its block, one after another.
        for ts in soup.select("div.tabbed-set"):
            labels = [lb.get_text(" ", strip=True) for lb in ts.select(".tabbed-labels label")]
            blocks = ts.select(".tabbed-content > .tabbed-block")
            new = soup.new_tag("div")
            new["class"] = ["tabs"]
            for i, blk in enumerate(blocks):
                lab = soup.new_tag("p")
                lab["class"] = ["tablabel"]
                lab.string = labels[i] if i < len(labels) else ""
                new.append(lab)
                blk.name = "div"
                blk["class"] = ["tabblock"]
                new.append(blk)
            ts.replace_with(new)

        # Collapsible notes: always open, drawn like the other notes.
        for det in soup.find_all("details"):
            det.name = "div"
            cls = [c for c in (det.get("class") or []) if c != "open"]
            det["class"] = ["admonition"] + cls
            det.attrs.pop("open", None)
            summ = det.find("summary")
            if summ:
                summ.name = "p"
                summ["class"] = ["admonition-title"]

        # Inline SVG icons: small image files.
        for svg in soup.find_all("svg"):
            if "xmlns" not in svg.attrs:
                svg["xmlns"] = "http://www.w3.org/2000/svg"
            # html.parser lower-cases attribute names, but SVG's are
            # case-sensitive: without viewBox MuPDF draws nothing.
            for el in [svg] + svg.find_all(True):
                for low, name in _SVG_CASE.items():
                    if low in el.attrs:
                        el.attrs[name] = el.attrs.pop(low)
            data = str(svg).encode()
            key = hashlib.sha1(data).hexdigest()[:12]
            path = self.add(f"img/i{key}.svg", data)
            img = soup.new_tag("img", src=path, alt="")
            img["class"] = ["icon"]
            holder = svg.parent if svg.parent and "twemoji" in (svg.parent.get("class") or []) else svg
            holder.replace_with(img)
            # An icon that opens a link (the step cards' arrows) goes in front
            # of the link, so the underline starts at the words, not a space.
            link = img.parent
            if link is not None and link.name == "a" and link.contents and link.contents[0] is img:
                img.extract()
                text = link.contents[0] if link.contents else None
                if isinstance(text, NavigableString):
                    text.replace_with(text.lstrip())
                link.insert_before(img)
                link.insert_before(" ")
            elif link is not None and link.name == "a" and link.contents and link.contents[-1] is img:
                img.extract()
                text = link.contents[-1] if link.contents else None
                if isinstance(text, NavigableString):
                    text.replace_with(text.rstrip())
                link.insert_after(img)
                link.insert_after(" ")

        # Images.
        for img in soup.find_all("img"):
            src = img.get("src", "")
            if src.startswith("img/"):
                continue
            if src.endswith("#only-dark"):
                img.decompose()
                continue
            src = src.split("#", 1)[0]
            if not src or src.startswith(("http:", "https:", "data:")):
                img.decompose()
                continue
            path = self.image(self.site_path(url, src))
            if not path:
                img.decompose()
                continue
            img["src"] = path
            for a in ("loading", "width", "height", "style", "srcset", "sizes", "decoding"):
                img.attrs.pop(a, None)
        for el in soup.select("source, picture > source"):
            el.decompose()

        # Links.
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if href.startswith(("#", "mailto:")):
                continue
            if re.match(r"^[a-z][a-z0-9+.-]*:", href):
                continue                      # already a full address
            target, frag = urldefrag(href)
            sp = self.site_path(url, target)
            key = sp if sp.endswith("/") or sp == "" else sp
            page = self.url_to_page.get(key) or self.url_to_page.get(key + "/")
            if page:
                a["href"] = f"bsg:{page}" + (f"#{frag}" if frag else "")
            else:
                a["href"] = urljoin(self.site_url, sp) + (f"#{frag}" if frag else "")
            a.attrs.pop("target", None)

        # Attributes MuPDF has no use for.
        for el in soup.find_all(True):
            for at in ("style", "aria-hidden", "data-assets", "data-rows", "onclick", "role"):
                el.attrs.pop(at, None)
        return str(soup)

    @staticmethod
    def _timber_of(plank):
        if not plank:
            return None
        for img in plank.find_all("img"):
            m = re.search(r"planks/([\w-]+)-(?:left|right)\.png", img.get("src", ""))
            if m:
                return m.group(1)
        return None


def _stamp():
    p = _pages.get("reference/whats-new.md")
    m = p and re.search(r"These pages describe Bookshelf ([\w.\-]+)", p["html"])
    return m.group(1) if m else None


def _date(repo):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cI"], capture_output=True, text=True,
                             timeout=10, cwd=repo)
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def on_post_build(config):
    if _skip or not _pages:
        return
    b = Bundle(config)
    pages = {}
    for src in sorted(_pages):
        f = page_file(src)
        b.add(f"pages/{f}", b.rewrite(src).encode())
        pages[f] = {"title": _pages[src]["title"], "toc": _pages[src]["toc"]}
    css = Path(config["config_file_path"]).parent / "hooks" / "offline.css"
    b.add("style.css", css.read_bytes())

    # A section's index page has no nav title of its own: use the page's.
    by_file = {page_file(k): v["title"] for k, v in _pages.items()}

    def fill(nodes):
        for n in nodes:
            if n.get("page") and not n.get("title"):
                n["title"] = by_file.get(n["page"]) or n["page"]
            fill(n.get("children") or [])
    fill(_nav)
    guide = {
        "format": FORMAT,
        "version": _stamp(),
        "home": "index.html",
        "nav": _nav,
        "pages": pages,
    }
    # The id is a hash of everything in the bundle, so a rebuild with nothing
    # new (the daily one) offers devices nothing; the date is not part of it.
    h = hashlib.sha256(json.dumps(guide, sort_keys=True).encode())
    for path in sorted(b.files):
        h.update(path.encode())
        h.update(b.files[path])
    guide["id"] = h.hexdigest()[:16]
    guide["date"] = _date(Path(config["config_file_path"]).parent)
    b.add("guide.json", json.dumps(guide, ensure_ascii=False, indent=1).encode())

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(b.files):
            info = zipfile.ZipInfo(path, ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, b.files[path])
    data = buf.getvalue()

    out = Path(config["site_dir"]) / "offline"
    out.mkdir(parents=True, exist_ok=True)
    (out / "bookshelf-guide.zip").write_bytes(data)
    head = {k: guide[k] for k in ("format", "id", "version", "date")}
    head.update({"size": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                 "zip": "bookshelf-guide.zip", "pages": len(pages)})
    (out / "guide.json").write_text(json.dumps(head, indent=1))
    log.info("offline: %d pages, %d files, %.1f MB, id %s",
             len(pages), len(b.files), len(data) / 1e6, guide["id"])
