"""CLI regression tests using original, synthetic PPTX parts (MIT)."""
import json
from pathlib import Path
from struct import pack
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile
import zlib

CLI = Path(__file__).with_name("audit_pptx.py")
BASE = "http://schemas.openxmlformats.org"
REL = f"{BASE}/officeDocument/2006/relationships"
PML = f"{BASE}/presentationml/2006/main"
DML = f"{BASE}/drawingml/2006/main"
TYPE = "application/vnd.openxmlformats-officedocument.presentationml"
CONTENT_REUSE = [([1, 2], ["ppt/media/copy.png", "ppt/media/one.png"])]
CASES = {
    "unique": (("one.png",), ("two.png",)),
    "reused": (("one.png",), ("copy.png",)),
    "logo": (("one.png", "logo.png"), ("two.png", "logo.png")),
    "mixed": (("one.png", "logo.png"), ("copy.png", "logo.png")),
}


def png(*rows):
    """Encode a 4 x 4 grayscale pattern with unfiltered scanlines."""
    def chunk(tag, data):
        return pack(">I", len(data)) + tag + data + pack(">I", zlib.crc32(tag + data))

    pixels = b"".join(b"\0" + bytes(255 * int(bit) for bit in row) for row in rows)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", pack(">2I5B", 4, 4, 8, 0, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b""))


def relationships(kind, targets):
    links = "".join(f'<Relationship Id="rId{i}" Type="{REL}/{kind}" Target="{target}"/>'
                    for i, target in enumerate(targets, 1))
    return f'<Relationships xmlns="{BASE}/package/2006/relationships">{links}</Relationships>'


def picture(i, name):
    x, size = (0, 3000000) if i == 1 else (4000000, 400000)
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="{i + 1}" name="{name}"/><p:cNvPicPr/>'
            f'<p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="rId{i}"/>'
            '<a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm>'
            f'<a:off x="{x}" y="0"/><a:ext cx="{size}" cy="{size}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


def write_fixture(path, slides):
    media = {"one.png": png("1100", "1100", "1100", "1100"),
             "two.png": png("1111", "1111", "0000", "0000"),
             "logo.png": png("1001", "0110", "0110", "1001")}
    media["copy.png"] = media["one.png"]
    with ZipFile(path, "x") as z:
        z.writestr("[Content_Types].xml", f'<Types xmlns="{BASE}/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="png" ContentType="image/png"/>'
                   f'<Default Extension="xml" ContentType="{TYPE}.slide+xml"/>'
                   f'<Override PartName="/ppt/presentation.xml" ContentType="{TYPE}.presentation.main+xml"/></Types>')
        z.writestr("_rels/.rels", relationships("officeDocument", ["ppt/presentation.xml"]))
        z.writestr("ppt/presentation.xml", f'<p:presentation xmlns:p="{PML}" xmlns:r="{REL}">'
                   '<p:sldIdLst><p:sldId id="256" r:id="rId1"/><p:sldId id="257" r:id="rId2"/></p:sldIdLst>'
                   '<p:notesSz cx="6858000" cy="9144000"/></p:presentation>')
        z.writestr("ppt/_rels/presentation.xml.rels",
                   relationships("slide", ["slides/slide1.xml", "slides/slide2.xml"]))
        for n, names in enumerate(slides, 1):
            pictures = "".join(picture(i, name) for i, name in enumerate(names, 1))
            z.writestr(f"ppt/slides/slide{n}.xml",
                       f'<p:sld xmlns:p="{PML}" xmlns:a="{DML}" xmlns:r="{REL}"><p:cSld><p:spTree>'
                       '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
                       f'<p:grpSpPr/>{pictures}</p:spTree></p:cSld></p:sld>')
            z.writestr(f"ppt/slides/_rels/slide{n}.xml.rels",
                       relationships("image", [f"../media/{name}" for name in names]))
        for name in sorted(set().union(*slides)):
            z.writestr(f"ppt/media/{name}", media[name])


class TestImageReuse(unittest.TestCase):
    def check_report(self, case, code, status, unique, reused, allow_logo=False):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / f"{case}.pptx"
            write_fixture(path, CASES[case])
            args = ["--allow-reuse-media", "ppt/media/logo.png"] if allow_logo else []
            result = subprocess.run([sys.executable, "-X", "utf8", str(CLI), str(path), *args],
                                    capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, code, result.stderr or result.stdout)
        report = json.loads(result.stdout)
        self.assertEqual(report["status"], status)
        self.assertEqual(report["slide_count"], 2)
        self.assertEqual(report["broken_image_references"], [])
        self.assertEqual(report["unique_content_images"], unique)
        self.assertEqual([(r["slides"], r["media_parts"]) for r in report["reused_images"]], reused)
        uses = report["image_uses"]
        pages = [1, 1, 2, 2] if case in ("logo", "mixed") else [1, 2]
        self.assertCountEqual([u["slide"] for u in uses], pages)
        self.assertEqual(report["allowed_reuse_media"], ["ppt/media/logo.png"] if allow_logo else [])
        allowed = [(u["slide"], u["media"]) for u in uses if u["allowed_reuse"]]
        logo_uses = [(1, "ppt/media/logo.png"), (2, "ppt/media/logo.png")]
        self.assertCountEqual(allowed, logo_uses if allow_logo else [])

    def test_unique_content(self):
        self.check_report("unique", 0, "pass", 2, [])

    def test_same_bytes_different_names(self):
        self.check_report("reused", 2, "needs_review", 1, CONTENT_REUSE)

    def test_logo_requires_explicit_permission(self):
        self.check_report("logo", 2, "needs_review", 3, [([1, 2], ["ppt/media/logo.png"])])
        self.check_report("logo", 0, "pass", 2, [], allow_logo=True)

    def test_logo_permission_does_not_hide_content_reuse(self):
        self.check_report("mixed", 2, "needs_review", 1, CONTENT_REUSE, allow_logo=True)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--write-fixtures":
        folder = Path(sys.argv[2])
        folder.mkdir(parents=True)
        for case, slides in CASES.items():
            write_fixture(folder / f"{case}.pptx", slides)
    else:
        unittest.main()
