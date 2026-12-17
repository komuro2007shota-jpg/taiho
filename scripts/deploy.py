"""Publish the static site over explicit FTPS, without deleting remote files."""
import ftplib
import io
import os
from pathlib import Path
import ssl
from uuid import uuid4


def site_files():
    assets = sorted(p for p in Path("assets").rglob("*") if p.is_file()
                    and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".ico", ".avif"})
    paths = assets + sorted(Path(".").glob("*.js")) + [
        Path(name) for name in ("style.css", "robots.txt", "sitemap.xml", "index.html")]
    for path in paths:
        if (path.resolve() != path.absolute() or not path.stat().st_size
                or any(c in str(path) for c in "\r\n")):
            raise ValueError(f"Invalid file: {path}")
    return {str(p): p.read_bytes() for p in paths}


def read(ftp, name):
    buf = io.BytesIO()
    ftp.retrbinary("RETR " + name, buf.write)
    return buf.getvalue()


def deploy(ftp, files, publish):
    home = read(ftp, "index.html")
    if "元祖塩ホルモン大豊".encode() not in home or b"0249338650" not in home:
        raise ValueError("大豊のページを確認できません。FTP_DIR を確認してください。")
    changes = {}
    for name, data in files.items():
        try:
            current = home if name == "index.html" else read(ftp, name)
        except ftplib.error_perm as exc:
            if not str(exc).startswith("550"):
                raise
            current = None
        if current != data:
            print("変更候補", name)
            changes[name] = data
    print("公開" if publish else "確認のみ", len(changes), "件")
    if not publish:
        return
    for name, data in changes.items():
        tmp = name + "." + uuid4().hex + ".tmp"
        ftp.storbinary("STOR " + tmp, io.BytesIO(data))
        if read(ftp, tmp) != data:
            raise IOError("転送内容の不一致 " + name)
        ftp.rename(tmp, name)
        if read(ftp, name) != data:
            raise IOError("公開後の不一致 " + name)
        print("確認済み", name)


if __name__ == "__main__":
    for key in ("FTP_HOST", "FTP_USER", "FTP_PASSWORD", "FTP_DIR"):
        if not os.getenv(key):
            raise SystemExit(key + " が未設定です")
    files = site_files()
    with ftplib.FTP_TLS(context=ssl.create_default_context(), timeout=30) as ftp:
        ftp.connect(os.environ["FTP_HOST"], 21)
        ftp.login(os.environ["FTP_USER"], os.environ["FTP_PASSWORD"])
        ftp.prot_p()
        ftp.cwd(os.environ["FTP_DIR"])
        deploy(ftp, files, os.getenv("PUBLISH") == "true")
