"""Subset three variable Noto Sans fonts. Usage: python tools/subset_fonts.py <font-dir>
Requires fonttools and brotli. The website has no build-time dependency on them.
"""
import argparse
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

SITE = Path(__file__).resolve().parents[1] / "site"


def build(font_dir):
    html = (SITE / "index.html").read_text(encoding="utf-8")
    js = (SITE / "home.js").read_text(encoding="utf-8")
    shared = "·，。"
    translations = {
        "SC": html,
        "TC": "繁體中文" + js.split("'zh-Hant': {", 1)[1].split("\n    }", 1)[0],
        "JP": "日本語" + js.split("ja: {", 1)[1].split("\n    }", 1)[0],
    }
    # Extra lettering in the GitHub cover and teacher guide links.
    translations["SC"] += "教师指南上互动课"
    translations["TC"] += "教師指南上互動課"
    translations["JP"] += "ガイド授業ホワイトボード"
    options = subset.Options()
    options.hinting = False
    options.name_IDs = ["*"]
    options.layout_features = ["ccmp", "kern", "liga", "clig", "mark", "mkmk"]
    options.drop_tables += ["BASE", "vhea", "vmtx"]
    for region, copy in translations.items():
        points = {ord(c) for c in shared + copy if ord(c) > 255 or c == "·"}
        output = SITE / "fonts" / f"noto-sans-{region.lower()}.woff2"
        with TTFont(font_dir / f"NotoSans{region}.ttf", recalcTimestamp=False) as font:
            missing = points - set(font.getBestCmap())
            if missing:
                raise ValueError(f"{region} lacks " + "".join(map(chr, sorted(missing))))
            cut = subset.Subsetter(options=options)
            cut.populate(unicodes=points)
            cut.subset(font)
            font.flavor = "woff2"
            font.save(output)
        with TTFont(output) as check:
            assert not (points - set(check.getBestCmap()))
            assert "gvar" in check and check["fvar"].axes[0].axisTag == "wght"
        print(region, len(points), "codepoints,", output.stat().st_size, "bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("font_dir", type=Path)
    build(parser.parse_args().font_dir)
