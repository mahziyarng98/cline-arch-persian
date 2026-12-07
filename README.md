# Cline Persian font support for Arch Linux

[فارسی](README.fa.md) · [Upstream PR #16013](https://github.com/cline/cline/pull/16013) · [Repository](https://github.com/mahziyarng98/cline-arch-persian) · [Upstream source patch branch](https://github.com/mahziyarng98/cline/tree/fix/desktop-persian-markdown)

This companion package repackages the upstream Cline 0.0.51 x86_64 Debian release for Arch Linux and applies an application-scoped Fontconfig fallback for Persian text. It includes the font workaround only. The separate source patch fixes mixed-language descendants during Markdown streaming and requires rebuilding Cline; this binary package does not include that patch. This is not a translation catalog or full Persian localization.

A [prebuilt Arch package](https://github.com/mahziyarng98/cline-arch-persian/releases/tag/v0.0.51-1) and checksum are also available. See [validation](docs/validation.md) for the checks and their limits.

## Build and install

Install Arch build tools (`base-devel`), then clone this repository and install [vazirmatn-fonts from AUR](https://aur.archlinux.org/packages/vazirmatn-fonts) before building:

```sh
git clone https://github.com/mahziyarng98/cline-arch-persian.git
cd cline-arch-persian
yay -S vazirmatn-fonts
makepkg -si
```

Use your preferred reviewed AUR workflow instead of `yay` if needed. The font upstream is [Vazirmatn](https://github.com/rastikerdar/vazirmatn). This dependency is not in the configured official pacman repositories; this project does not silently install fonts.

To try only the font fallback with an existing Cline installation, install Vazirmatn, clone and enter this repository, then run:

```sh
FONTCONFIG_FILE="$PWD/fonts.conf" cline-app
```

This command does not replace your installed Cline package.

Launch **Cline (Persian font support)** from the desktop menu, or run `cline-persian`. Directly running `cline-app` does not enable this workaround. The package conflicts with `cline`, `cline-desktop`, and `cline-desktop-bin` because their installed paths can overlap.

The package preserves upstream binaries and payload content. Only its desktop entry is replaced and the wrapper and Fontconfig file are added. The wrapper exports `FONTCONFIG_FILE=/usr/share/cline-persian/fonts.conf` for Cline and its child processes; no user or system Fontconfig configuration is edited. `!strip` preserves appended Bun payloads.

See [applying the source patch](docs/source-patch.md) for the exact patch, base commit, and rebuild steps.

## Evidence and limitations

### Streaming Markdown source fix (requires rebuild)

Streamdown 2.6.0 already resolves per-node direction in static mode. During streaming, mixed-language list, table, and blockquote descendants inherit one top-level direction. The source patch runs its remark transform only during streaming so list items and table cells resolve direction independently; logical alignment also fixes RTL table headers styled `text-left`.

| Baseline streaming renderer | Patched streaming renderer |
| --- | --- |
| ![Baseline MemoizedMarkdown streaming renderer fixture](docs/markdown-before.png) | ![Patched MemoizedMarkdown streaming renderer fixture](docs/markdown-after.png) |

These are actual `MemoizedMarkdown` outputs rendered in streaming mode as static fixtures with the **same Fontconfig configuration**. They are not full app screenshots or a live streaming animation. [Before HTML](docs/markdown-before.html) · [After HTML](docs/markdown-after.html) · [Source patch and instructions](docs/source-patch.md). This fix is not included in the binary package.

### Font fallback only

See [mechanism and fixture instructions](docs/persian-rendering.md). The following images are a standalone WebKitGTK font fixture, not screenshots of Cline or the Markdown source patch:

| Before font fallback | After font fallback |
| --- | --- |
| ![Standalone WebKitGTK fixture before](docs/before.png) | ![Standalone WebKitGTK fixture after](docs/after.png) |

The binary comes from [Cline desktop-v0.0.51](https://github.com/cline/cline/releases/tag/desktop-v0.0.51), with SHA256 `f7d9e7043a6d87db491922475edc88ccdc15ecf19c8a65e990abcd40885629da`. Font substitution depends on installed fonts and does not guarantee every application's typography or every language's directionality.

Companion packaging and documentation are MIT licensed; upstream Cline remains Apache-2.0 licensed. Upstream binaries, dependencies, fonts and notices retain their own licenses. See [LICENSE](LICENSE).
