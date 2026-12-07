# Validation

Validated on 2026-12-07. Source base: `cline/cline` main `fa6a3452b84b64cf6b04c59aebdb42f1386c540a`; source fix: `2faf23a`. Bun 1.4.2, Node 26.13.1, lockfile unchanged.

| Check | Result |
| --- | --- |
| `bun run build:sdk` | Passed, all SDK packages built |
| Desktop `bun run test:chat-ui` | 260 tests passed in 12 files |
| Desktop `bun run typecheck` | Passed |
| From `sdk/`, `bun -F @cline/ui test` | 494 tests passed in 45 files |
| Biome check of all six changed source files | Passed |
| `git diff --check` and reverse-application check of the published patch | Passed |
| Nested streaming list/table test against the unmodified baseline renderer | Failed as expected: list item has no `dir` |
| Same regression test against the patched renderer | Passed as part of the chat suite |
| `makepkg --nodeps --noconfirm` | Produced `cline-desktop-persian-bin-0.0.51-1-x86_64.pkg.tar.zst` |
| Package payload comparison against the pinned upstream Debian archive | All 114 original payload files other than the deliberately replaced desktop entry matched byte-for-byte |
| Wrapper and PKGBUILD shell syntax, desktop-entry and XML checks | Passed |
| Scoped `fc-match` for Noto Naskh Arabic / Noto Nastaliq Urdu | Both resolved to Vazirmatn on this machine |
| Scoped `fc-match monospace` | Kept the existing JetBrains Mono Nerd Font on this machine |

The package build skipped pacman dependency checks because Vazirmatn is installed as a font locally without an installed `vazirmatn-fonts` package record. Users must install the declared AUR dependency before installing the package. The package was built and inspected, not installed over the existing application.

The complete monorepo suite, native Rust/Tauri rebuild, and authenticated agent conversations were not run. The binary release is the official upstream 0.0.51 payload with the font wrapper; it does not contain the separate source fix.

The `markdown-before` / `markdown-after` HTML and images use actual `MemoizedMarkdown` output with `streaming=true`, rendered as static WebKitGTK fixtures with the same font configuration. The CSS includes the equivalent `text-left` utility for the table-header comparison. They demonstrate nested direction/alignment, not the complete application or animation over time. The older `before.png` / `after.png` files separately show the original font fallback experiment.
