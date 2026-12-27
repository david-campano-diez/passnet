"""Build a portable preview plus an unchanged copy of the tracked site."""
import argparse
import base64
import json
import mimetypes
import posixpath
import re
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def bundle(page, files):
    """Inline the local resources used by this static page."""
    def local(url):
        return posixpath.normpath(posixpath.join(posixpath.dirname(page), url))

    def embed(match):
        tag, url = match.group(0), match.group(1)
        if re.match(r"^(?:[a-z]+:|//|#)", url, re.I):
            return tag
        name, _, fragment = url.partition("#")
        path = local(name)
        if path.endswith(".html"):
            target = path if path in files else "404.html"
            return tag.replace('href="' + url + '"', 'href="#' + target +
                               ("#" + fragment if fragment else "") + '" target="_parent"')
        if path not in files:
            if tag.startswith("<img"):
                print("Missing source image:", path)
                return tag
            raise FileNotFoundError(path)
        data = files[path]
        if path.endswith(".css"):
            return "<style>\n" + data.decode("utf-8") + "\n</style>"
        if path.endswith(".js"):
            return "<script>\n" + data.decode("utf-8") + "\n</script>"
        mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
        uri = "data:" + mime + ";base64," + base64.b64encode(data).decode("ascii")
        if path.endswith(".pdf"):
            tag = tag.replace("<a ", '<a download="' + posixpath.basename(path) + '" ', 1)
        return tag.replace('"' + url + '"', '"' + uri + '"', 1)

    pattern = r'<(?:link|img|a|script)\s[^>]*?\b(?:href|src)="([^"]+)"[^>]*>(?:</script>)?'
    return re.sub(pattern, embed, files[page].decode("utf-8"))


def preview(files):
    pages = {name: bundle(name, files) for name in files if name.endswith(".html")}
    # Escape closing tags in page text before placing it in the outer script.
    payload = json.dumps(pages, ensure_ascii=False).replace("<", r"\u003c")
    return """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PassNet</title>
<style>body{margin:0}iframe{display:block;width:100%;height:100vh;border:0}</style>
<iframe title="PassNet"></iframe>
<script>
const pages = """ + payload + """;
const frame = document.querySelector("iframe");
function render() {
  const [name, anchor] = location.hash.slice(1).split("#");
  frame.onload = () => {
    document.title = frame.contentDocument.title;
    if (anchor) frame.contentDocument.getElementById(anchor)?.scrollIntoView();
  };
  frame.srcdoc = pages[name || "index.html"] || pages["404.html"];
}
window.addEventListener("hashchange", render);
render();
</script>
</html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New ZIP file to create")
    output = parser.parse_args().output
    names = git("ls-files", "-z").decode("utf-8").split("\0")
    files = {name: (ROOT / name).read_bytes() for name in names if name}
    home = preview(files)
    with ZipFile(output, "x", ZIP_DEFLATED) as archive:
        archive.writestr("index.html", home)
        for name, data in files.items():
            archive.writestr("passnet/" + name, data)
        archive.writestr("changes.log", git("log", "--format=%h %as %an %s"))
