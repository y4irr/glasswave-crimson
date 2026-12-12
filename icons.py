"""The icons of Glasswave Crimson, drawn on the 16 px grid of the IDE.

Same family as the Glasswave desktop: soft vertical gradient, round corners, one simple glyph.
  disc    things in Java code      tile    things in Kotlin code, and files of code or settings
  sheet   files to read            folder  two tones, coloured by what it holds
The colour of a thing is its colour in the editor: classes purple, functions blue, numbers peach..."""
import colorsys

INK = "#17121d"


def shade(c, k):
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return "#%02x%02x%02x" % tuple(round(v * 255) for v in colorsys.hls_to_rgb(h, min(1, l * k), s * (.5 if k < .7 else .9)))


def svg(body, c, top=1.1, bottom=.84):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{shade(c, top)}"/><stop offset="1" stop-color="{shade(c, bottom)}"/></linearGradient></defs>{body}</svg>')


def line(d, w=1.5, c=INK):
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def dot(*p, r=.95, c=INK):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y in p)


G = {
    "C": line("M10.5 6.2A3 3 0 1 0 10.5 9.800"), "I": line("M6.500 5.300h3M8 5.300v5.400M6.500 10.700h3"), "E": line("M10 5.300H6.400v5.400H10M6.400 8h3"),
    "R": line("M6.200 10.900V5.300h2.200a1.700 1.700 0 0 1 0 3.400H6.200M8.500 8.700l1.700 2.200"), "A": line("M5.500 10.800L8 5.200l2.500 5.600M6.500 9h3"),
    "O": '<circle cx="8" cy="8" r="2.800" stroke="#17121d" stroke-width="1.500"/>', "T": line("M5.500 5.500h5M8 5.500v5.300"),
    "at": line("M9.700 8a1.700 1.700 0 1 1-3.400 0 1.700 1.700 0 0 1 3.400 0v.5a1 1 0 0 0 2 0V8A3.700 3.700 0 1 0 10 11.100", 1.15),
    "f": line("M10 5.200C8.600 4.700 7.800 5.500 7.800 6.700V11M6.200 7.800h3.300"), "m": line("M5 10.500V6.500M5 7.900a1.500 1.500 0 0 1 3 0v2.600M8 7.900a1.500 1.500 0 0 1 3 0v2.600"),
    "p": line("M6.400 11.700V6.200h1.800a1.900 1.900 0 0 1 0 3.800H6.400"), "v": line("M5.600 6L8 10.500 10.400 6"), "lambda": line("M5.900 5.100c1.300-.1 1.700.4 2.100 1.500l1.800 4.200M7.800 7.500L5.900 10.900"),
    "bolt": f'<path d="M8.900 4.200L5.300 8.700h2.200l-.6 3.200 3.800-4.600H8.400z" fill="{INK}"/>', "K": line("M6 5.100v5.800M10.300 5.100L6.200 8.400l4.300 2.500", 1.6),
    "cup": line("M4.900 6.600h5v2.200a2.500 2.500 0 0 1-5 0zM9.900 7.100h.6a1 1 0 0 1 0 2h-.7M6.200 4.400v.4M8.500 4.400v.4", 1.25),
    "braces": line("M6.800 5c-1.100 0-1.200.6-1.200 1.400S5.400 8 4.700 8c.7 0 .9.800.9 1.600S5.700 11 6.800 11M9.200 5c1.100 0 1.200.6 1.200 1.400S10.600 8 11.300 8c-.7 0-.9.800-.9 1.600S10.300 11 9.200 11", 1.3),
    "tags": line("M6.300 5.700L4.200 8l2.100 2.300M9.700 5.700L11.800 8l-2.100 2.300", 1.45), "list": line("M7.200 5.700H11M7.200 8H11M7.200 10.300H9.700", 1.3) + dot((5.100, 5.700), (5.100, 8), (5.100, 10.300), r=.8),
    "sliders": line("M4.600 6.200h6.800M4.600 9.800h6.800", 1.3) + dot((9.300, 6.200), (6.700, 9.800), r=1.550), "shell": line("M4.800 5.800L7 8l-2.200 2.200M8.500 10.300H11.200"),
    "G": line("M10.300 6A3 3 0 1 0 11 8.300H8.600"), "M": line("M5 10.800V5.300l3 3.300 3-3.300v5.500"), "branch": line("M6 6.400v3.400M6 9.200c0-1.800 4-.9 4-2.700", 1.2) + dot((6, 5.300), (6, 10.700), (10, 5.500), r=1.250),
    "hash": line("M7 5l-.7 6M9.900 5l-.7 6M5.100 6.800h6M4.900 9.200h6", 1.2), "star": f'<path d="M8 4.300l1.100 2.400 2.600.3-1.900 1.800.5 2.600L8 10.100l-2.300 1.300.5-2.600L4.300 7l2.600-.3z" fill="{INK}"/>',
    "db": line("M5 5.900c0-1.700 6-1.700 6 0v4.200c0 1.700-6 1.700-6 0zM5 5.900c0 1.600 6 1.600 6 0M5 8c0 1.600 6 1.600 6 0", 1.15), "info": line("M8 7.600v3") + dot((8, 5.300)),
    "zip": line("M8 4.600v.8M8 7v.8", 1.5) + f'<rect x="6.600" y="8.800" width="2.800" height="2.900" rx="1" fill="{INK}"/>', "web": line("M8 4.700a3.300 3.300 0 1 0 0 6.600 3.300 3.300 0 0 0 0-6.600M4.800 8h6.400M8 4.700c-1.900 1.900-1.900 4.700 0 6.600 1.900-1.900 1.900-4.700 0-6.600", 1),
    "js": line("M6.700 5.600v3.700a1.200 1.200 0 0 1-2.200.6M11.300 6.200c-.4-.9-2.600-.9-2.600.5 0 1.400 2.700.7 2.700 2.200 0 1.400-2.500 1.500-3 .3", 1.15), "check": line("M5.200 8.200l2 2 3.700-4.200"),
    "books": line("M5.200 5v6M7.600 5v6M10 5.200l1.400 5.700", 1.4), "cube": line("M8 4.500l3.100 1.700v3.600L8 11.500 4.900 9.800V6.200zM4.900 6.200L8 8l3.100-1.800M8 8v3.500", 1.1),
    "plug": line("M6.600 4.800v1.600M9.400 4.800v1.600M5.400 6.700h5.200v1.200a2.600 2.600 0 0 1-5.200 0zM8 10.600v1.200", 1.25), "ban": line("M8 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6M5.900 10.100l4.200-4.200", 1.25),
    "photo": f'<path d="M3.600 11.400l2.800-3.300 2 2 1.400-1.200 2.700 2.500c-.2.800-.8 1.200-1.600 1.200H5.200c-.8 0-1.400-.4-1.600-1.200z" fill="{INK}"/>' + dot((10.300, 5.700), r=1.100),
}


def disc(g, c):
    return svg(f'<circle cx="8" cy="8" r="6.700" fill="url(#g)"/>{G[g]}', c)


def tile(g, c):
    return svg(f'<rect x="1.500" y="1.500" width="13" height="13" rx="3.900" fill="url(#g)"/>{G[g]}', c)


def sheet(body, c="d8d1e3"):
    return svg('<path d="M5 1.300h4.300L13.200 5v7.700a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3.300a2 2 0 0 1 2-2z" fill="url(#g)"/>'
               f'<path d="M9.300 1.300V3.600A1.400 1.400 0 0 0 10.700 5h2.500z" fill="{shade(c, .72)}"/>{body}', c, 1.04, .92)


def folder(c, g=""):
    return (svg(f'<path d="M1.500 4.200a1.700 1.700 0 0 1 1.700-1.700h2.600c.5 0 .9.200 1.200.5l.9.900h4.900a1.700 1.700 0 0 1 1.700 1.700v3H1.500z" fill="{shade(c, .66)}"/>'
                f'<rect x="1" y="5.600" width="14" height="8.200" rx="2" fill="url(#g)"/>{g}', c, 1.08, .9))


def fg(d, w=1.2):
    return line(d, w)


def build(P):
    """name -> (svg, the paths it replaces)"""
    LINES = line("M5.300 7h5.400M5.300 9.200h5.400M5.300 11.400h3.200", 1.1, "#6f6580")
    F, N = "expui/fileTypes/", "expui/nodes/"
    K = "org/jetbrains/kotlin/idea/icons/expui/"
    MV = "images/expui/"
    grey, plum = "a79db8", "b9a7c9"
    return {
        # Java
        "class": (disc("C", P["purple"]), [N + "class", N + "classAnonymous", N + "modelClass", F + "javaClass"]), "class-abstract": (disc("A", P["purple"]), [N + "classAbstract"]),
        "interface": (disc("I", P["ice"]), [N + "interface"]), "enum": (disc("E", P["peach"]), [N + "enum"]), "record": (disc("R", P["magenta"]), [N + "record"]),
        "annotation": (disc("at", P["sand"]), [N + "annotation"]), "exception": (disc("bolt", P["alarm"]), [N + "exception", N + "abstractException"]),
        "method": (disc("m", P["blue"]), [N + "method", N + "methodAbstract", N + "methodReference"]), "function": (disc("f", P["blue"]), [N + "function", N + "gvariable"]),
        "lambda": (disc("lambda", P["iris"]), [N + "lambda", K + "lambda"]), "field": (disc("f", P["blush"]), [N + "field"]), "variable": (disc("v", P["soft"]), [N + "variable"]),
        "parameter": (disc("p", P["magenta"]), [N + "parameter"]), "property": (disc("p", P["blush"]), [N + "property"]), "constant": (disc("C", P["ice"]), [N + "constant"]),
        "type": (disc("T", P["purple"]), [N + "type", N + "alias"]), "java": (tile("cup", P["peach"]), [F + "java"]),
        # Kotlin
        "kotlin": (tile("K", P["hot"]), [K + "kotlin"]), "kotlin-script": (tile("K", P["magenta"]), [K + "kotlinScript"]), "kotlin-gradle": (tile("G", P["green"]), [K + "kotlinGradleScript"]),
        "kt-class": (tile("C", P["purple"]), [K + "classKotlin"]), "kt-abstract": (tile("A", P["purple"]), [K + "abstractClassKotlin"]), "kt-interface": (tile("I", P["ice"]), [K + "interfaceKotlin"]),
        "kt-enum": (tile("E", P["peach"]), [K + "enumKotlin"]), "kt-object": (tile("O", P["iris"]), [K + "objectKotlin"]), "kt-annotation": (tile("at", P["sand"]), [K + "annotationKotlin"]),
        "kt-function": (tile("f", P["blue"]), [K + "functionKotlin"]), "kt-val": (tile("v", P["blush"]), [K + x for x in ("fieldValue", "fieldValueKotlin", "value")]),
        "kt-var": (tile("v", P["magenta"]), [K + "fieldVariable", K + "fieldVariableKotlin"]), "kt-alias": (tile("T", P["purple"]), [K + "typeAlias"]),
        # files of code and settings
        "gradle": (tile("G", P["green"]), [F + "gradle", "icons/expui/gradle"]), "maven": (tile("M", P["hot"]), [MV + "build/mavenProject", MV + "toolwindow/maven"]),
        "groovy": (tile("star", P["ice"]), [F + "groovy"]), "json": (tile("braces", P["sand"]), [F + "json", F + "jsonSchema"]), "xml": (tile("tags", P["peach"]), [F + "xml", F + "xsd", F + "wsdl"]),
        "html": (tile("tags", P["red"]), [F + "html", F + "xhtml"]), "css": (tile("hash", P["blue"]), [F + "css"]), "javascript": (tile("js", P["sand"]), [F + "javaScript"]),
        "typescript": (tile("T", P["blue"]), [F + "typeScript"]), "yaml": (tile("list", P["magenta"]), [F + "yaml"]), "settings": (tile("sliders", plum), [F + x for x in ("properties", "config", "toml", "editorConfig", "i18n")]),
        "shell": (tile("shell", P["green"]), [F + "shell"]), "sql": (tile("db", P["ice"]), [F + "sql"]), "git": (tile("branch", P["alarm"]), [F + "gitignore", F + "ignored"]),
        "docker": (tile("cube", P["blue"]), [F + "docker"]), "http": (tile("web", P["blue"]), [F + "http"]), "module-file": (tile("cube", plum), [F + "ideaModule"]),
        "archive": (tile("zip", P["sand"]), [F + "archive", N + "jarDirectory"]), "image": (tile("photo", P["ice"]), [F + "image"]), "manifest": (tile("info", plum), [F + "manifest"]),
        # files to read
        "text": (sheet(LINES), [F + "text"]), "unknown": (sheet(dot((5.600, 9.300), (8.100, 9.300), (10.600, 9.300), r=.9, c="#8b8199")), [F + "unknown", F + "anyType", F + "binaryData"]),
        "markdown": (sheet(line("M5.300 11.300V7.700l1.500 1.700 1.500-1.700v3.600M10.700 7.700v3.400M9.600 10.200l1.100 1.100 1.100-1.100", 1.1, "#b5304a")), [F + "markdown"]),
        "patch": (sheet(line("M8 6.600v3.200M6.400 8.200h3.200M6.400 11.800h3.200", 1.2, "#3b7f5c")), [F + "patch"]), "scratch": (sheet(line("M5.800 11.600l.5-2 3.600-3.400 1.400 1.500-3.600 3.400z", 1.1, "#b5304a")), [F + "scratch", F + "scratches"]),
        # folders
        "folder": (folder(grey), [N + "folder", N + "copyOfFolder", N + "extractedFolder"]), "folder-source": (folder(P["blue"], fg("M6.500 8L4.800 9.700l1.700 1.700M9.500 8l1.700 1.700-1.700 1.700")), [N + "sourceRoot"]),
        "folder-test": (folder(P["green"], fg("M5.700 9.800l1.600 1.600 3-3.400")), [N + "testRoot", N + "testSourceFolder"]), "folder-resources": (folder(P["sand"], fg("M5 8.300h6M5 11.100h6", 1.1) + dot((9.300, 8.300), (6.700, 11.100), r=1.2)), [N + "resourcesRoot"]),
        "folder-test-resources": (folder("cbd98e", fg("M5 8.300h6M5 11.100h6", 1.1) + dot((9.300, 8.300), (6.700, 11.100), r=1.2)), [N + "testResourcesRoot"]),
        "folder-generated": (folder(P["iris"], fg("M8 7.700v4M6 9.700h4")), [N + "generatedSource", N + "generatedTestRoot", N + "compiledClassesFolder"]),
        "folder-excluded": (folder("c4566a", fg("M6.500 8.200l3 3M9.500 8.200l-3 3")), [N + "excludeRoot"]), "package": (folder(P["purple"], dot((8, 9.700), r=1.5)), [N + "package"]),
        "module": (folder(P["hot"], '<rect x="6.200" y="8" width="3.600" height="3.600" rx="1" fill="#17121d"/>'), [N + "module", N + "moduleJava", N + "moduleGroup", N + "ideaProject", MV + "build/mavenModule"]),
        "folder-library": (folder(P["sand"], fg("M6 8v3.500M8 8v3.500M10 8v3.500")), [N + "libraryFolder"]), "folder-home": (folder(P["blue"], fg("M5.800 9.900L8 7.900l2.200 2M6.500 9.700v2h3v-2", 1.1)), [N + "homeFolder"]),
        "folder-web": (folder(P["ice"], fg("M5 9.700h6M8 7.400c-1.600 1.500-1.600 3.100 0 4.600 1.600-1.500 1.600-3.100 0-4.600", 1)), [N + "webFolder"]),
        "library": (tile("books", P["sand"]), [N + "library"]), "jdk": (tile("cup", P["hot"]), [N + "jdk"]), "plugin": (tile("plug", P["iris"]), [N + "plugin"]),
    }
