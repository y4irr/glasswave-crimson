"""The icons of Glasswave Crimson, drawn on the 16 px grid of the IDE.

Flat and minimal: one shape, one colour, no tiles and no gradients (only the Kotlin logo has its own).
  code      the logo of the language: solid for a class, outlined for an interface or an abstract class
  files     the sign of the format, or its logo
  folders   one flat shape, with a pale sign when the folder has a job
  members   a thin ring with the first letter"""


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" fill="none">{body}</svg>'


def mix(a, b, k):
    return "".join("%02x" % round(int(a[i:i + 2], 16) * (1 - k) + int(b[i:i + 2], 16) * k) for i in (0, 2, 4))


def line(d, c, w=1.4):
    return f'<path d="{d}" stroke="#{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def fill(d, c):
    return f'<path d="{d}" fill="#{c}"/>'


def dots(c, r, *p):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#{c}"/>' for x, y in p)


# ------------------------------------------------------------ languages
def kotlin(c=None, hollow=False):
    if hollow:
        return svg(line("M3 3h9.600L7.800 8l4.800 5H3z", c, 1.5))
    if c:
        return svg(fill("M2.300 2.300h11.400L8 8l5.700 5.700H2.300z", c))
    return svg('<defs><linearGradient id="k" x1="13.700" y1="2.300" x2="2.300" y2="13.700" gradientUnits="userSpaceOnUse"><stop stop-color="#ff5f7a"/><stop offset=".5" stop-color="#d26bdc"/>'
               '<stop offset="1" stop-color="#8f7bff"/></linearGradient></defs><path d="M2.300 2.300h11.400L8 8l5.700 5.700H2.300z" fill="url(#k)"/>')


def cup(c, hollow=False):
    body = "M3 6.700h7.400v3.600a2.700 2.700 0 0 1-2.700 2.700h-2A2.700 2.700 0 0 1 3 10.300z"
    return svg((line(body, c, 1.3) if hollow else fill(body, c) + line(body, c, .8)) + line("M10.600 7.600h.9a1.600 1.600 0 0 1 0 3.200h-1.100", c, 1.2) + line("M5.300 2.600c-.7.800.7 1.300 0 2.200M8.100 2.600c-.7.800.7 1.300 0 2.200", c, 1.1))


# ------------------------------------------------------------ members
LETTER = {
    "m": "M5.300 10.200V6.700M5.300 7.900a1.350 1.350 0 0 1 2.700 0v2.300M8 7.900a1.350 1.350 0 0 1 2.700 0v2.300", "f": "M9.700 5.300C8.500 4.900 7.700 5.500 7.700 6.600v4.200M6.300 7.700h2.900",
    "v": "M5.900 6.300L8 10.200l2.100-3.900", "p": "M6.500 11.300V6.300h1.600a1.750 1.750 0 0 1 0 3.500H6.500", "c": "M10 6.600A2.500 2.500 0 1 0 10 9.400", "lambda": "M6.200 5.300c1-.1 1.400.3 1.700 1.200l1.700 4M7.900 7.500l-1.700 3.200",
    "t": "M5.900 5.800h4.200M8 5.800v4.600",
}


def ring(letter, c):
    return svg(f'<circle cx="8" cy="8" r="6" stroke="#{c}" stroke-width="1.200"/>' + line(LETTER[letter], c, 1.25))


# ------------------------------------------------------------ folders
SHAPE = "M1.500 4.300A1.500 1.500 0 0 1 3 2.800h2.900c.400 0 .800.160 1.060.440L8.100 4.400H13a1.500 1.500 0 0 1 1.500 1.500v6a1.500 1.500 0 0 1-1.500 1.500H3a1.500 1.500 0 0 1-1.500-1.500z"


def folder(c, sign=None):
    return svg(fill(SHAPE, c) + (sign(mix(c, "ffffff", .78)) if sign else ""))


def signs(d, w=1.2):
    return lambda c: line(d, c, w)


def gear(c):
    return (f'<circle cx="8" cy="8" r="3.500" stroke="#{c}" stroke-width="1.500"/>' + line("M8 2.300v1.600M8 12.100v1.600M2.300 8h1.600M12.100 8h1.600M3.970 3.970L5.100 5.100M10.900 10.900l1.130 1.130M3.970 12.030L5.100 10.900M10.900 5.100l1.130-1.130", c, 1.7)
            + f'<circle cx="8" cy="8" r="1.100" fill="#{c}"/>')


def page(c, inside=""):
    return svg(line("M4.700 2h4.500L12.500 5.300v7.200A1.500 1.500 0 0 1 11 14H4.700a1.500 1.500 0 0 1-1.500-1.500v-9A1.500 1.500 0 0 1 4.700 2zM9 2.200v2.100a1.200 1.200 0 0 0 1.200 1.200h2.100", c, 1.2) + inside)


def build(P):
    """name -> (svg, the paths it replaces)"""
    F, N = "expui/fileTypes/", "expui/nodes/"
    K = "org/jetbrains/kotlin/idea/icons/expui/"
    MV = "images/expui/"
    slate, red, quiet = "857b96", P["red"], P["comment"]
    tags = line("M5.300 4.500L1.900 8l3.400 3.500M10.700 4.500L14.100 8l-3.400 3.500", "%s", 1.5)
    tag = lambda c, mid="": svg(tags.replace("%s", c) + mid)
    square = lambda c, d: svg(f'<rect x="2" y="2" width="12" height="12" rx="1.500" fill="#{c}"/>' + line(d, P["panel"], 1.25))
    sliders = lambda c: line("M5.200 7.700h5.600M5.200 10.500h5.600", c, 1.1) + dots(c, 1.15, (9.300, 7.700), (6.700, 10.500))
    cube = "M8 2.200l5 2.800v6l-5 2.800L3 11V5zM3.200 5.100L8 7.800l4.800-2.700M8 7.800v5.800"
    return {
        # Java: the cup
        "class": (cup(red), [N + "class", N + "classAnonymous", N + "modelClass", F + "javaClass"]), "class-abstract": (cup(red, True), [N + "classAbstract"]), "java": (cup(red), [F + "java"]),
        "interface": (cup(P["ice"], True), [N + "interface"]), "enum": (cup(P["peach"]), [N + "enum"]), "record": (cup(P["magenta"]), [N + "record"]),
        "annotation": (svg(line("M10.600 8a2.600 2.600 0 1 1-5.200 0 2.600 2.600 0 0 1 5.200 0v.700a1.600 1.600 0 0 0 3.200 0V8a5.800 5.800 0 1 0-2.500 4.800", P["sand"], 1.3)), [N + "annotation", K + "annotationKotlin"]),
        "exception": (svg(fill("M9.300 1.500L3.400 9h3.900l-.9 5.500L12.600 7H8.500z", P["alarm"])), [N + "exception", N + "abstractException"]),
        # Kotlin: its logo
        "kotlin": (kotlin(), [K + "kotlin", K + "classKotlin"]), "kt-abstract": (kotlin(P["purple"], True), [K + "abstractClassKotlin"]), "kt-interface": (kotlin(P["ice"], True), [K + "interfaceKotlin"]),
        "kt-enum": (kotlin(P["peach"]), [K + "enumKotlin"]), "kt-object": (kotlin(P["sand"]), [K + "objectKotlin"]), "kt-script": (kotlin(P["blue"]), [K + "kotlinScript"]), "kt-alias": (kotlin(P["magenta"], True), [K + "typeAlias"]),
        # members
        "method": (ring("m", P["blue"]), [N + "method", N + "methodAbstract", N + "methodReference"]), "function": (ring("f", P["blue"]), [N + "function", N + "gvariable", K + "functionKotlin"]),
        "lambda": (ring("lambda", P["iris"]), [N + "lambda", K + "lambda"]), "field": (ring("f", P["blush"]), [N + "field"]), "variable": (ring("v", P["soft"]), [N + "variable"]), "parameter": (ring("p", P["magenta"]), [N + "parameter"]),
        "property": (ring("p", P["blush"]), [N + "property"]), "constant": (ring("c", P["ice"]), [N + "constant"]), "type": (ring("t", P["purple"]), [N + "type", N + "alias"]),
        "kt-val": (ring("v", P["blush"]), [K + x for x in ("fieldValue", "fieldValueKotlin", "value")]), "kt-var": (ring("v", P["magenta"]), [K + "fieldVariable", K + "fieldVariableKotlin"]),
        # build tools
        "gradle": (svg(fill("M1.600 12.700V9.600c0-2.900 2-4.700 4.900-4.700h1.700c.700-1.400 2-2.100 3.500-2.100 1.800 0 3 1.200 3 2.800 0 1.500-1.100 2.500-2.400 2.500-.500 0-.900-.100-1.200-.300v4.900H9.200v-1.900c0-.600-.400-1-.950-1s-.950.400-.950 1v1.900H5.300v-1.900c0-.600-.400-1-.950-1s-.950.400-.950 1v1.900z", "63c5b4")
                        + dots(P["panel"], .65, (10.600, 5.300))), [F + "gradle", "icons/expui/gradle", K + "kotlinGradleScript"]),
        "maven": (svg(line("M2.700 12l1.400-6.500M3.700 7.500c1.100-2.300 4.300-2.700 3.900-.3L6.700 12M7.500 7.500c1.100-2.300 4.300-2.700 3.900-.3l-.7 3.300c-.2 1 .4 1.500 1.500 1.200", red, 1.6)), [MV + "build/mavenProject"]),
        "groovy": (svg(line("M8 2.300l1.700 3.700 4 .450-2.950 2.750.8 3.950L8 11.200l-3.550 1.950.8-3.950L2.300 6.450l4-.450z", P["ice"], 1.3)), [F + "groovy"]),
        # formats
        "json": (svg(line("M6.300 2.800c-1.900 0-2 .9-2 2.200S4.100 8 2.500 8c1.600 0 1.800 1.600 1.800 3s.1 2.200 2 2.200M9.700 2.800c1.900 0 2 .9 2 2.200S11.900 8 13.500 8c-1.600 0-1.800 1.600-1.800 3s-.1 2.200-2 2.200", P["sand"], 1.5)), [F + "json", F + "jsonSchema"]),
        "xml": (tag(P["peach"], line("M9 4L7 12", P["peach"], 1.3)), [F + "xml", F + "xsd", F + "wsdl"]), "html": (tag(red), [F + "html", F + "xhtml"]),
        "css": (svg(line("M6.300 2.800L5 13.200M11 2.800L9.700 13.200M3.200 5.900h10.200M2.600 10.100h10.200", P["blue"], 1.4)), [F + "css"]),
        "javascript": (square(P["sand"], "M7 6.800v3.600a1.300 1.300 0 0 1-2.400.6M12 7.500c-.4-1-2.800-.9-2.800.4 0 1.400 2.900.8 2.900 2.300 0 1.500-2.700 1.500-3.200.4"), [F + "javaScript"]),
        "typescript": (square(P["blue"], "M4.200 6.900h3.400M5.900 6.900v4.600M12 7.500c-.4-1-2.700-.9-2.700.4 0 1.400 2.800.8 2.800 2.300 0 1.500-2.600 1.500-3.100.4"), [F + "typeScript"]),
        "yaml": (svg(line("M6.300 4h7M6.300 8h7M6.300 12h4.500", P["magenta"], 1.5) + dots(P["magenta"], 1.05, (3, 4), (3, 8), (3, 12))), [F + "yaml"]),
        "settings": (svg(gear(P["punct"])), [F + x for x in ("properties", "config", "toml", "editorConfig")]), "i18n": (svg(f'<circle cx="8" cy="8" r="5.800" stroke="#{P["blue"]}" stroke-width="1.300"/>' + line("M2.500 8h11M8 2.300c-3 3.400-3 8 0 11.400 3-3.400 3-8 0-11.400", P["blue"], 1.1)), [F + "i18n", F + "http", N + "resourceBundle"]),
        "shell": (svg(line("M3 4.300L6.800 8 3 11.700M8.500 12h4.800", P["green"], 1.6)), [F + "shell"]),
        "sql": (svg(line("M3.200 4.200c0-2.300 9.600-2.300 9.600 0v7.600c0 2.300-9.600 2.300-9.600 0zM3.200 4.200c0 2.200 9.600 2.200 9.600 0M3.200 8c0 2.200 9.600 2.200 9.600 0", P["ice"], 1.2)), [F + "sql"]),
        "git": (svg(fill("M7.100 1.700a1.270 1.270 0 0 1 1.800 0l5.400 5.400a1.270 1.270 0 0 1 0 1.800l-5.400 5.400a1.270 1.270 0 0 1-1.800 0L1.700 8.900a1.270 1.270 0 0 1 0-1.800z", P["alarm"]) + line("M6.900 5.500v5M6.900 6.300c.4 1.700 3 .6 3 2.200", P["panel"], 1.1) + dots(P["panel"], 1.05, (6.900, 5.200), (6.900, 10.800), (9.900, 8.600))), [F + "gitignore", F + "ignored"]),
        "docker": (svg(fill("M1.500 8.200h11c.3-.9 1-1.400 2.200-1.200-.2 1.200-.9 1.900-2 2-.9 2.600-2.900 3.900-5.800 3.900-3.500 0-5.300-1.600-5.400-4.700z", P["blue"]) + "".join(f'<rect x="{x}" y="{y}" width="1.900" height="1.900" rx=".3" fill="#{P["blue"]}"/>' for x, y in ((2.600, 5.600), (5, 5.600), (7.400, 5.600), (5, 3.200), (7.400, 3.200)))), [F + "docker"]),
        "module-file": (svg(line(cube, slate, 1.2)), [F + "ideaModule"]), "archive": (svg(line("M2.500 5.700h11v6.500a1.300 1.300 0 0 1-1.300 1.300H3.800a1.300 1.300 0 0 1-1.300-1.300zM2 2.700h12v3H2zM6.500 8.300h3", P["sand"], 1.3)), [F + "archive", N + "jarDirectory"]),
        "image": (svg(f'<rect x="2" y="3" width="12" height="10" rx="1.500" stroke="#{P["green"]}" stroke-width="1.300"/>' + line("M2.500 11.500L6 8l2.500 2.500 2-1.700 3 2.700", P["green"], 1.3) + dots(P["green"], 1, (10.700, 5.900))), [F + "image"]),
        "manifest": (page(slate, line("M8 9v2.300", slate, 1.3) + dots(slate, .8, (8, 7))), [F + "manifest"]), "text": (page(quiet, line("M5.700 8h4.500M5.700 10.700h3", quiet, 1.1)), [F + "text"]), "unknown": (page(slate), [F + "unknown", F + "anyType", F + "binaryData"]),
        "markdown": (svg(line("M1.800 11.500v-7l3 3.600 3-3.600v7M12.200 4.500v6.600M9.800 9l2.400 2.500L14.600 9", P["blue"], 1.5)), [F + "markdown"]),
        "patch": (svg(line("M8 2.800v6M5 5.800h6M5 12.700h6", P["green"], 1.5)), [F + "patch"]), "scratch": (svg(line("M3 13l.700-3.200 7-7a1.300 1.300 0 0 1 1.800 0l.700.700a1.300 1.300 0 0 1 0 1.800l-7 7z", P["magenta"], 1.3)), [F + "scratch", F + "scratches"]),
        # folders
        "folder": (folder(slate), [N + "folder", N + "copyOfFolder", N + "extractedFolder"]), "folder-source": (folder("5f8be6", signs("M6.500 7L4.600 8.900l1.900 1.900M9.500 7l1.900 1.900-1.900 1.900")), [N + "sourceRoot"]),
        "folder-test": (folder("4da97b", signs("M5.400 9l1.800 1.800 3.500-3.700", 1.3)), [N + "testRoot", N + "testSourceFolder"]), "folder-resources": (folder("c2994f", sliders), [N + "resourcesRoot"]), "folder-test-resources": (folder("8f9f4d", sliders), [N + "testResourcesRoot"]),
        "folder-generated": (folder("7f78d8", signs("M8 6.700v4.400M5.800 8.900h4.400")), [N + "generatedSource", N + "generatedTestRoot", N + "compiledClassesFolder"]), "folder-excluded": (svg(line(SHAPE, "a8505f", 1.2)), [N + "excludeRoot"]),
        "package": (folder("9277c9"), [N + "package"]), "module": (folder("d94a60", lambda c: f'<rect x="6.300" y="7.200" width="3.400" height="3.400" rx=".6" fill="#{c}"/>'), [N + "module", N + "moduleJava", N + "moduleGroup", N + "ideaProject", MV + "build/mavenModule"]),
        "folder-library": (folder("c2994f", signs("M5.800 7v4M8 7v4M10.200 7v4")), [N + "libraryFolder"]), "folder-home": (folder("5f8be6", signs("M5.300 9L8 6.600 10.700 9M6.300 8.700v2.500h3.400V8.700", 1.1)), [N + "homeFolder"]),
        "folder-web": (folder("4a9fc0", signs("M5 8.900h6M8 6.300c-1.800 1.600-1.800 3.600 0 5.200 1.800-1.600 1.800-3.600 0-5.200", 1)), [N + "webFolder"]),
        "library": (svg(line("M3.300 3v10M6.600 3v10M9.800 3.300l3 9.500", P["sand"], 1.7)), [N + "library"]), "jdk": (cup(P["sand"]), [N + "jdk"]),
        "plugin": (svg(line("M5.800 2.300v3M10.200 2.300v3M3.800 5.500h8.400v1.800a4.200 4.200 0 0 1-8.400 0zM8 11.700v2.200", P["iris"], 1.4)), [N + "plugin"]),
    }
