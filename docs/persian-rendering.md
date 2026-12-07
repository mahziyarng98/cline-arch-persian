# Persian text rendering: two separate changes

## Included: application-scoped font fallback

`cline-persian` exports `FONTCONFIG_FILE=/usr/share/cline-persian/fonts.conf` and executes `/usr/bin/cline-app` with all original arguments. The XML first includes `/etc/fonts/fonts.conf`, preserving the normal system configuration, then prepends Vazirmatn with a strong binding when a requested family list contains Noto Naskh Arabic or Noto Nastaliq Urdu. It does not globally redefine sans-serif or monospace. Latin/UI and monospace configuration are preserved, although actual glyph fallback remains dependent on the installed fonts and matching family list. The environment applies to Cline and its children only.

The package replaces the upstream desktop entry to invoke the wrapper. Direct `cline-app` launches do not use this override. No files in the user's configuration directory are written.

## Separate source patch: streaming Markdown descendants

Streamdown 2.6.0 already handles per-node direction in static mode. In streaming mode, mixed-language list, table, and blockquote descendants inherit one top-level block direction. The [source branch](https://github.com/mahziyarng98/cline/tree/fix/desktop-persian-markdown) applies a remark transform **only during streaming**: each list item and table cell resolves RTL or LTR independently from the majority script in its prose, excluding code. Logical `text-align: start` also fixes RTL table headers styled `text-left`; code stays LTR with `unicode-bidi: isolate`.

This requires rebuilding Cline and is not included in the binary package. See [source patch instructions and regression evidence](source-patch.md).

`markdown-before.html` / `markdown-after.html` and their PNG screenshots show actual `MemoizedMarkdown` output rendered in streaming mode as static fixtures, with **the same Fontconfig configuration** on both sides. They are renderer fixtures, not full app screenshots or a live streaming animation. They are separate from the font-only fixtures below.

## Standalone WebKitGTK font fixture

`sample.html`, `render.py`, `before.png`, and `after.png` were recovered from the original local font experiment. They are standalone WebKitGTK font-fixture assets, not app screenshots and not evidence of the separate Markdown source patch. The fixture explicitly sets some direction CSS itself; it cannot establish that Cline automatically determines block direction.

To reproduce in a graphical GTK session, install Python GObject/GTK3/WebKit2 4.1 bindings and Cairo integration (`python-gobject`, `python-cairo`, `gtk3`, `webkit2gtk-4.1`) and the relevant fonts, then from the repository root run:

```sh
env -u FONTCONFIG_FILE python docs/render.py docs/sample.html /tmp/cline-font-before.png
FONTCONFIG_FILE="$PWD/fonts.conf" python docs/render.py docs/sample.html /tmp/cline-font-after.png
```

Font installation or system font preferences can change the outcome. The original script waits briefly after page load for its snapshot, exits after 20 seconds if needed, and expects a working graphical session. Verify that an output image was actually created.

The Debian asset checksum is pinned in PKGBUILD. Binary stripping is disabled because compiled Bun executables may store payload data after the ELF sections. Debian contents are unpacked unchanged; wrapper, font configuration, and replacement launcher are the only behavioral additions.
