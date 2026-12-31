#!/usr/bin/env python3
"""Encrypt a post so that it can only be read with a password.

Usage:  python3 bin/lock_post.py 2026-in-review
Needs:  pip install markdown cryptography

Reads _private/<name>.md and _private/images (not tracked by git) and writes
assets/json/<name>.locked.json, which the page in _posts decrypts in the browser.
Run it again after editing the text or to change the password.
"""
import base64, getpass, json, os, re, sys
from pathlib import Path

import markdown
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ITERATIONS = 600_000
ROOT = Path(__file__).resolve().parent.parent


def main():
    if len(sys.argv) != 2 or not re.fullmatch(r"[\w-]+", sys.argv[1]):
        sys.exit(__doc__)
    name = sys.argv[1]
    text = (ROOT / "_private" / f"{name}.md").read_text(encoding="utf-8")
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    body = re.sub(r"\{\{\s*'([^']*)'\s*\|\s*relative_url\s*\}\}", r"\1", body)
    if "{{" in body or "{%" in body:
        sys.exit("Unsupported Liquid tag in the text; only relative_url links work.")
    html = markdown.markdown(body, extensions=["tables", "toc", "sane_lists"])
    # Photos in _private/images are embedded, so they are encrypted with the text.
    html = re.sub(r'src="images/([\w.-]+)\.jpg"', lambda m: 'src="data:image/jpeg;base64,%s"' % base64.b64encode(
        (ROOT / "_private" / "images" / f"{m[1]}.jpg").read_bytes()).decode(), html)
    html = html.replace("<table>", '<table class="table table-hover">')
    html = html.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')

    if sys.stdin.isatty():
        password = getpass.getpass("Password: ")
        if password != getpass.getpass("Repeat password: "):
            sys.exit("The passwords do not match.")
    else:
        password = sys.stdin.readline().rstrip("\n")
    if len(password) < 12:
        print("Warning: a short password is easy to guess, because the encrypted file is public.")

    salt, iv = os.urandom(16), os.urandom(12)
    key = PBKDF2HMAC(hashes.SHA256(), 32, salt, ITERATIONS).derive(password.encode("utf-8"))
    b64 = lambda b: base64.b64encode(b).decode()
    out = ROOT / "assets" / "json" / f"{name}.locked.json"
    out.write_text(json.dumps({
        "iterations": ITERATIONS, "salt": b64(salt), "iv": b64(iv),
        "data": b64(AESGCM(key).encrypt(iv, html.encode("utf-8"), None)),
    }) + "\n")
    print(f"Wrote {out.relative_to(ROOT)}")


main()
