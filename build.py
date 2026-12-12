#!/usr/bin/env python3
"""Glasswave Crimson, a theme and icon set for IntelliJ. Change the palette below and run:  ./build.py --install
The list of keys (base/) comes from the Catppuccin theme, MIT licence; the colours are ours."""
import colorsys, glob, io, json, math, os, re, shutil, sys, zipfile
import xml.etree.ElementTree as ET

import icons

VERSION = "1.1.0"
HERE = os.path.dirname(os.path.realpath(__file__))
P = dict(
    night="0d0b11", panel="121017", editor="17141d", raised="282230", line2="3d3547", line3="574d63",   # black with a hint of wine
    faint="746b82", comment="978da6", punct="b1a7bf", soft="cdc5d7", text="ece7f2",
    red="ff7587", hot="ff4d64", sand="f0d194", blue="8db6ff", ice="9fd4f2", purple="c5a3ff", magenta="ee9bd0",
    peach="ffb083", green="86dba6", iris="b7b4ff", blush="f3d3d0",
    alarm="ff8a4c", wine="472230", wine2="2d2029", hover="262030", tab="311b26", caretrow="1f1a27",
)
# ------------------------------------------------------------ the waves: which colour does what
SWAP = {"cba6f7": "red", "f38ba8": "hot", "eba0ac": "magenta", "f9e2af": "purple", "fab387": "peach", "89b4fa": "blue", "a6e3a1": "sand",
        "94e2d5": "ice", "74c7ec": "ice", "89dceb": "punct", "b4befe": "iris", "f5c2e7": "magenta", "f2cdcd": "blush", "f5e0dc": "blush",
        "cdd6f4": "text", "bac2de": "soft", "a6adc8": "punct", "9399b2": "comment", "7f849c": "comment", "6c7086": "faint", "585b70": "line3",
        "45475a": "line2", "313244": "raised", "1e1e2e": "editor", "181825": "panel", "11111b": "night"}
KEEP_GREEN = re.compile(r"ADDED|INSERT|GREEN|PASS|SUCCESS|COVERAGE|FULL|CLEAN|ONLINE|RUN_", re.I)
KEEP_YELLOW = re.compile(r"WARN|YELLOW|SEARCH|TODO|PARTIAL", re.I)
PUNCT = re.compile(r"BRAC|PARENTH|COMMA|DOT$|SEMICOLON|OPERATION|OPERATOR")


def tint(old):
    """The few blended backgrounds: same brightness, wine hue."""
    r, g, b = (int(old[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return "%02x%02x%02x" % tuple(round(c * 255) for c in colorsys.hls_to_rgb(0.95, l * .82, min(s, .28))) + old[6:]


def swap(old, name, colors=False):
    k = SWAP.get(old[:6].lower())
    if old[:6].lower() == "a6e3a1" and (colors or KEEP_GREEN.search(name)):
        k = "green"
    if old[:6].lower() == "f9e2af" and (colors or KEEP_YELLOW.search(name)):
        k = "sand"
    return P[k] + old[6:] if k else tint(old)


def attr(fg=None, bg=None, effect=None, kind=None, font=None, stripe=None):
    v = [("FOREGROUND", fg), ("BACKGROUND", bg), ("FONT_TYPE", font), ("EFFECT_COLOR", effect), ("ERROR_STRIPE_COLOR", stripe), ("EFFECT_TYPE", kind)]
    return [(k, P.get(x, x)) for k, x in v if x]


OVERRIDE = {
    "TEXT": attr("text", "editor"),
    "DEFAULT_KEYWORD": attr("red"), "DEFAULT_STRING": attr("sand"), "DEFAULT_NUMBER": attr("peach"), "DEFAULT_CONSTANT": attr("peach"),
    "DEFAULT_CLASS_NAME": attr("purple"), "DEFAULT_CLASS_REFERENCE": attr("purple"), "DEFAULT_INTERFACE_NAME": attr("iris"),
    "DEFAULT_FUNCTION_DECLARATION": attr("blue"), "DEFAULT_FUNCTION_CALL": attr("blue"), "DEFAULT_PARAMETER": attr("magenta", font="2"),
    "DEFAULT_INSTANCE_FIELD": attr("blush"), "DEFAULT_STATIC_FIELD": attr("ice"), "DEFAULT_IDENTIFIER": attr("text"),
    "DEFAULT_METADATA": attr("peach"), "DEFAULT_OPERATION_SIGN": attr("punct"), "DEFAULT_VALID_STRING_ESCAPE": attr("peach"),
    "DEFAULT_DOC_COMMENT_TAG": attr("magenta", font="2"), "DEFAULT_TAG": attr("punct"), "XML_TAG_NAME": attr("red"), "HTML_TAG_NAME": attr("red"),
    "KOTLIN_FUNCTION_LITERAL_BRACES_AND_ARROW": attr("iris"), "KOTLIN_QUEST": attr("peach"), "KOTLIN_EXCLEXCL": attr("alarm"),
    "CONSOLE_RED_OUTPUT": attr("red"), "CONSOLE_CYAN_OUTPUT": attr("ice"), "CONSOLE_YELLOW_OUTPUT": attr("sand"), "CONSOLE_ERROR_OUTPUT": attr("ff8793"),
    "CONSOLE_DARKGRAY_OUTPUT": attr("comment"), "CONSOLE_BLACK_OUTPUT": attr("faint"),
    # errors are orange: red already means "keyword" here
    "ERRORS_ATTRIBUTES": attr(effect="alarm", stripe="alarm", kind="2"),
    "WRONG_REFERENCES_ATTRIBUTES": attr("alarm", effect="alarm", stripe="alarm", kind="2"),
    "WARNING_ATTRIBUTES": attr(effect="d9b45f", stripe="d9b45f", kind="2"),
    "DIFF_INSERTED": attr(bg="1d3429", stripe="3f7a58"), "DIFF_MODIFIED": attr(bg="202c48", stripe="456199"),
    "DIFF_DELETED": attr(bg="3f1d28", stripe="8a3b4c"), "DIFF_CONFLICT": attr(bg="4a2f1b", stripe="a5682f"),
    "TEXT_SEARCH_RESULT_ATTRIBUTES": attr(bg="54411f", stripe="sand"), "SEARCH_RESULT_ATTRIBUTES": attr(bg="54411f", stripe="sand"),
    "WRITE_SEARCH_RESULT_ATTRIBUTES": attr(bg="5a2636", stripe="red"), "IDENTIFIER_UNDER_CARET_ATTRIBUTES": attr(bg="362c43", stripe="iris"),
    "WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES": attr(bg="4b2433", stripe="red"), "MATCHED_BRACE_ATTRIBUTES": attr("ffffff", "5a2636"),
}
COLORS = {"CARET_COLOR": "hot", "CARET_ROW_COLOR": "caretrow", "SELECTION_BACKGROUND": "4a2335", "LINE_NUMBER_ON_CARET_ROW_COLOR": "hot",
          "LINE_NUMBERS_COLOR": "685f76", "GUTTER_BACKGROUND": "editor", "INDENT_GUIDE": "2a2433", "SELECTED_INDENT_GUIDE": "6b3346",
          "RIGHT_MARGIN_COLOR": "241e2c", "CONSOLE_BACKGROUND_KEY": "panel", "ADDED_LINES_COLOR": "4fae78", "MODIFIED_LINES_COLOR": "5f8fe8",
          "DELETED_LINES_COLOR": "c04a5e", "WHITESPACES_MODIFIED_LINES_COLOR": "a98a4e"}


def scheme():
    root = ET.parse(f"{HERE}/base/scheme-keys.xml").getroot()
    root.set("name", "Glasswave Crimson")
    c = root.find("colors")
    for o in c:
        if re.fullmatch("[0-9a-fA-F]{6,8}", o.get("value") or ""):
            o.set("value", swap(o.get("value"), o.get("name"), True))
    for k, v in COLORS.items():
        o = c.find(f"option[@name='{k}']")
        if o is None:
            o = ET.SubElement(c, "option", name=k)
        o.set("value", P.get(v, v))
    a = root.find("attributes")
    for o in a:
        n = o.get("name")
        for x in o.findall("value/option"):
            v = x.get("value") or ""
            if x.get("name").endswith("COLOR") or x.get("name") in ("FOREGROUND", "BACKGROUND"):
                if re.fullmatch("[0-9a-fA-F]{6,8}", v):
                    x.set("value", P["punct"] if PUNCT.search(n) and x.get("name") == "FOREGROUND" else swap(v, n))
            # italics only where they help: comments and parameters
            if x.get("name") == "FONT_TYPE" and v == "2" and not re.search("COMMENT|PARAM|DOC|INLAY", n):
                x.set("value", "0")
    for k, opts in OVERRIDE.items():
        o = a.find(f"option[@name='{k}']")
        if o is None:
            o = ET.SubElement(a, "option", name=k)
        o.attrib.pop("baseAttributes", None)
        for x in list(o):
            o.remove(x)
        v = ET.SubElement(o, "value")
        for n, val in opts:
            ET.SubElement(v, "option", name=n, value=val)
    ET.indent(root)
    return ET.tostring(root, encoding="unicode")


def theme():
    t = json.load(open(f"{HERE}/base/ui-keys.json"))
    t.update(name="Glasswave Crimson", author="Yair Soto", editorScheme="/themes/crimson.xml")
    h = lambda k: "#" + P.get(k, k)
    for k, v in t["colors"].items():
        if v.lstrip("#")[:6] in SWAP:
            t["colors"][k] = "#" + swap(v.lstrip("#"), k, True)
    t["colors"].update(accentColor=h("hot"), secondaryAccentColor=h("sand"), hoverBackground=h("hover"), selectionBackground=h("wine"),
                       selectionInactiveBackground=h("wine2"), separatorColor=h("raised"), searchMatchBackground=h("sand"), tabBackground=h("tab"),
                       textFieldBackground=h("6b3346"), gitLogBackground="#ff4d640d", dragAndDropBackground="#ff4d6426")
    u = t["ui"]
    u["ToggleButton"] = {"buttonColor": h("ffffff"), "offBackground": h("line2"), "offForeground": h("soft"), "onBackground": h("d93a52"), "onForeground": h("ffffff")}
    u["FileColor"] = {"Gray": h("1f1b26"), "Blue": h("1b2438"), "Green": h("1a2a24"), "Orange": h("33231d"), "Rose": h("321c26"), "Violet": h("261f38"), "Yellow": h("1d1920")}
    u["ProgressBar"].update(indeterminateStartColor=h("hot"), indeterminateEndColor=h("purple"), progressColor=h("hot"), failedColor=h("alarm"), failedEndColor=h("peach"),
                            passedColor=h("green"), passedEndColor=h("ice"), trackColor=h("raised"))
    u["Component"].update(errorFocusColor=h("alarm"), inactiveErrorFocusColor=h("alarm"), borderColor=h("line2"), disabledBorderColor=h("raised"), focusedBorderColor=h("hot"),
                          warningFocusColor=h("sand"), inactiveWarningFocusColor=h("sand"))
    u["CompletionPopup"].update(selectionBackground=h("wine"), selectionInactiveBackground=h("wine2"))
    u["List"]["selectionInactiveBackground"] = h("wine2")
    u["Tree"].update(selectionBackground=h("wine"), selectionInactiveBackground=h("wine2"))
    u["Button"].update(startBorderColor=h("line2"), endBorderColor=h("line2"), focusedBorderColor=h("hot"))
    u["Link"].update(activeForeground=h("red"), hoverForeground="#ff8c9b", pressedForeground=h("sand"), visitedForeground=h("red"), secondaryForeground=h("punct"))
    u["RunWidget"].update(pressedBackground=h("line2"), stopBackground=h("c93a50"))
    u["Banner"].update(errorBackground="#ff8a4c1f", errorBorderColor="#ff8a4c40", informativeBackground="#8db6ff1a", informativeBorderColor="#8db6ff33",
                       warningBackground="#f0d1941a", warningBorderColor="#f0d19433")
    for sec in (u["Notification"], u["Notification"]["ToolWindow"], u["ValidationTooltip"]):
        for k in list(sec):
            if k == "errorBorderColor":
                sec[k] = h("alarm")
    u["SearchMatch"] = {"startBackground": h("sand"), "endBackground": h("peach"), "foreground": h("night")}
    u["SpeedSearch"] = {"errorForeground": h("alarm")}
    t["emptyFrameBackground"] = {"image": "themes/waves.png", "transparency": 55, "fill": "scale", "anchor": "center"}
    pal = t["icons"]["ColorPalette"]
    for k, v in pal.items():
        pal[k] = "#" + swap(v.lstrip("#"), k, True)
    pal.update({"Actions.GreyInline": h("punct"), "Actions.GreyInline.Dark": h("punct"), "Actions.Grey": h("punct"), "Objects.Grey": h("punct"), "Actions.Yellow": h("sand"),
                "Objects.YellowDark": h("peach"), "Actions.Red": h("hot"), "Objects.Red": h("hot"), "Objects.RedStatus": h("alarm")})
    for k in [k for k in pal if k.startswith("Checkbox.")]:
        del pal[k]
    pal.update({"Checkbox.Background.Default": h("raised"), "Checkbox.Border.Default": h("line3"), "Checkbox.Background.Selected": h("d93a52"), "Checkbox.Border.Selected": h("d93a52"),
                "Checkbox.Foreground.Selected": h("ffffff"), "Checkbox.Focus.Wide": h("hot"),
                "Checkbox.Background.Disabled": h("editor"), "Checkbox.Border.Disabled": h("raised"), "Checkbox.Foreground.Disabled": h("faint")})
    classic = json.load(open(f"{HERE}/base/classic-paths.json"))   # some icons are still asked for by the name of the old interface
    for name, (_, paths) in icons.build(P).items():
        for p in [x for p in paths for x in [p, *classic.get(p, [])]]:
            t["icons"][f"/{p}.svg"] = f"/icons/crimson/{name}.svg"
    return json.dumps(t, indent=2)


def waves():
    """The desktop's waves at night. Only seen when no file is open."""
    from PIL import Image, ImageDraw, ImageFilter
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H), "#" + P["night"])
    for i, (y, col) in enumerate(((430, "2a1330"), (540, "431a3c"), (650, "6b1d38"), (760, "a12a42"), (860, "d8405a"), (950, "5a1c34"))):
        pts = [(x, y + 46 * math.sin(x / 300 + i * 1.15) + 24 * math.sin(x / 143 + i * 2.1)) for x in range(0, W + 9, 8)]
        sh = Image.new("L", (W, H), 0)
        ImageDraw.Draw(sh).polygon([(a, b - 10) for a, b in pts] + [(W, H), (0, H)], fill=150)
        im.paste(Image.new("RGB", (W, H), "black"), mask=sh.filter(ImageFilter.GaussianBlur(26)))
        big = Image.new("L", (W * 2, H * 2), 0)
        ImageDraw.Draw(big).polygon([(a * 2, b * 2) for a, b in pts] + [(W * 2, H * 2), (0, H * 2)], fill=255)
        im.paste(Image.new("RGB", (W, H), "#" + col), mask=big.resize((W, H), Image.LANCZOS))
    out = io.BytesIO()
    im.save(out, "PNG", optimize=True)
    return out.getvalue()


ICON = """<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40"><defs><clipPath id="c"><rect x="2" y="2" width="36" height="36" rx="9"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="40" height="40" fill="#17141d"/><path d="M0 16c8-6 14 4 22 0s12-4 18-1v25H0z" fill="#8db6ff"/><path d="M0 21c8-5 14 4 22 1s12-5 18-2v20H0z" fill="#f0d194"/>
<path d="M0 25c8-4 14 4 22 2s12-6 18-3v16H0z" fill="#ff4d64"/><path d="M0 32c8-3 14 3 22 1s12-5 18-2v9H0z" fill="#8a2c4c"/></g></svg>"""
XML = f"""<idea-plugin>
  <id>org.glasswave.crimson</id>
  <name>Glasswave Crimson</name>
  <version>{VERSION}</version>
  <vendor>Yair Soto</vendor>
  <idea-version since-build="261"/>
  <description><![CDATA[Dark wine theme with a crimson accent and its own minimal icons, from the waves of the Glasswave desktop: each wave is a role in the code.
  Based on the key list of the Catppuccin theme (MIT, Catppuccin Org).]]></description>
  <depends>com.intellij.modules.platform</depends>
  <extensions defaultExtensionNs="com.intellij">
    <themeProvider id="org.glasswave.crimson" path="/themes/crimson.theme.json" targetUi="islands"/>
    <bundledColorScheme id="org.glasswave.crimson" path="/themes/crimson"/>
  </extensions>
</idea-plugin>
"""


def lum(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]


def contrast(a, b):
    x, y = sorted((lum(P.get(a, a)), lum(P.get(b, b))), reverse=True)
    return (x + .05) / (y + .05)


def check():
    """WCAG: 4.5 is the minimum for text; code colours ask for 7."""
    bad = []
    for c in "red sand blue ice purple magenta peach iris blush text green alarm punct".split():
        for bg, need in (("editor", 7), ("caretrow", 6.5), ("4a2335", 4.5)):
            if contrast(c, bg) < need:
                bad.append(f"{c} on {bg}: {contrast(c, bg):.1f} < {need}")
    for a, b, need in (("comment", "editor", 4.5), ("text", "wine", 7), ("text", "wine2", 7), ("soft", "panel", 7), ("night", "hot", 4.5), ("ffffff", "d93a52", 4), ("text", "54411f", 7)):
        if contrast(a, b) < need:
            bad.append(f"{a} on {b}: {contrast(a, b):.1f} < {need}")
    print("contrast on the editor:", "  ".join(f"{c} {contrast(c, 'editor'):.1f}" for c in "text red sand blue purple magenta peach comment".split()))
    return bad


if __name__ == "__main__":
    bad = check()
    if bad:
        sys.exit("Not readable enough:\n  " + "\n  ".join(bad))
    os.makedirs(f"{HERE}/dist", exist_ok=True)
    jar = f"{HERE}/dist/glasswave-crimson.jar"
    with zipfile.ZipFile(jar, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("META-INF/plugin.xml", XML)
        z.writestr("META-INF/pluginIcon.svg", ICON)
        z.writestr("themes/crimson.theme.json", theme())
        z.writestr("themes/crimson.xml", scheme())
        z.writestr("themes/waves.png", waves())
        for name, (image, _) in icons.build(P).items():
            z.writestr(f"icons/crimson/{name}.svg", image)
    print("built", jar, os.path.getsize(jar) // 1024, "KB")
    if "--install" in sys.argv:
        after = sys.argv[sys.argv.index("--install") + 1:]
        found = sorted(glob.glob(os.path.expanduser("~/.local/share/JetBrains/I*20*")))
        if not after and not found:
            sys.exit("No IntelliJ plugin folder found. Give it: ./build.py --install FOLDER")
        dst = after[0] if after else found[-1]
        os.makedirs(f"{dst}/glasswave-crimson/lib", exist_ok=True)
        new = f"{dst}/glasswave-crimson/lib/.new"
        shutil.copyfile(jar, new)
        os.replace(new, f"{dst}/glasswave-crimson/lib/glasswave-crimson.jar")   # safe while the IDE is open
        print("installed in", dst)
