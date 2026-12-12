# Glasswave Crimson

A dark theme and icon set for IntelliJ: nearly black with a hint of wine, and crimson as the accent.
It takes its colours from the waves of the [Glasswave](https://github.com/y4irr/Glasswave) desktop: each wave is one role in the code.

![Java code and the project tree](docs/java.png)

| Colour | In the code |
|---|---|
| Crimson | keywords |
| Sand | strings |
| Blue | functions |
| Purple | classes |
| Magenta | parameters |
| Peach | numbers, constructors, annotations |
| Orange | errors, so they never look like a keyword |

- **Readable red.** Every main code colour has a contrast of 7:1 or more on the editor background, and comments 5.8:1. The build stops if a main colour falls below its limit.
- **Flat, minimal icons.** Kotlin classes carry the Kotlin logo and Java classes the cup: solid for a class, outlined for an
  interface, and another colour for an enum or an object. Files show the sign of their format, and folders what they hold.
- **Waves at night.** Close every file and the desktop's waves appear, in red.

![Every icon](docs/icons.png)

![Kotlin](docs/kotlin.png)

![No file open](docs/waves.png)

## Install

Download `glasswave-crimson.jar` from [Releases](https://github.com/y4irr/glasswave-crimson/releases), then in IntelliJ:
**Settings → Plugins → ⚙ → Install Plugin from Disk…**, restart, and choose **Glasswave Crimson** in
**Settings → Appearance & Behavior → Appearance → Theme**.

Made for 2026.1 and later; tested on IntelliJ IDEA 2026.3.1. If another icon plugin is on (Catppuccin Icons, Atom
Material Icons…), disable it: those plugins win over the icons of a theme.

## Change it

The palette is at the top of `build.py`, and the icons are in `icons.py`. You need Python 3 and Pillow.

```sh
./build.py             # writes dist/glasswave-crimson.jar
./build.py --install   # also puts it in the newest IntelliJ of this user; restart the IDE
python3 sheet.py       # redraws docs/icons.png (needs rsvg-convert)
```

## Only one set of window buttons

On a desktop that draws its own title bars, such as Glasswave, hide the IDE's minimize, maximize and close buttons:
press Shift twice, open **Registry…**, set `ide.linux.window.buttons.config` to `:` and restart.

## Licence

MIT. The list of theme keys in `base/` comes from the [Catppuccin theme](https://github.com/catppuccin/jetbrains), also MIT.
