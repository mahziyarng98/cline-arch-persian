# Applying the Markdown direction fix

Upstream review: [cline/cline#16013](https://github.com/cline/cline/pull/16013).

The source patch is `patches/persian-markdown.patch`, prepared against upstream `cline/cline` main commit `fa6a3452b84b64cf6b04c59aebdb42f1386c540a`. It includes the implementation, regression tests, shared Markdown CSS, and the chat test command update. It does not modify the downloaded Debian binary.

To inspect and apply the exact patch to that revision:

```sh
git clone https://github.com/cline/cline.git cline-source
cd cline-source
git switch --detach fa6a3452b84b64cf6b04c59aebdb42f1386c540a
# Substitute the actual path to this companion checkout:
git apply --check ../cline-arch-persian/patches/persian-markdown.patch
git apply ../cline-arch-persian/patches/persian-markdown.patch
```

Use Bun 1.4.2 and Node >=22 as specified by Cline's `AGENTS.md`. Install workspace dependencies and build the internal packages before the desktop tests:

```sh
bun install --frozen-lockfile
bun run build:sdk
cd apps/examples/desktop-app
bun run test:chat-ui
bun run typecheck
```

A distributable native desktop build additionally requires Rust and the Tauri/WebKitGTK build dependencies described in the upstream desktop README. Follow upstream's build instructions for your platform. The companion binary release adds only the scoped font fallback; rebuilding the app from patched source is required to include this Markdown change.

## Scope and behavior

Streamdown 2.6.0 already resolves per-node direction in **static mode**. The regression affects **streaming mode**: mixed-language list, table, and blockquote descendants inherit one top-level block direction. The custom remark transform runs only during streaming, assigning each list item and table cell its own RTL or LTR direction from the majority script in its prose, excluding code. Shared CSS uses logical `text-align: start`, including RTL table headers otherwise styled `text-left`; inline and fenced code remain LTR with `unicode-bidi: isolate`.

The integration regression checks actual renderer output: baseline `li`, `th`, and `td` have no per-node direction, while patched list items resolve `rtl, ltr, rtl` and header/data cells resolve `rtl, ltr, rtl, ltr`. This does not claim static prose was broken.

[Before HTML](markdown-before.html) and [after HTML](markdown-after.html) contain actual `MemoizedMarkdown` output rendered in streaming mode as static fixtures, with the same Fontconfig configuration for both. Their PNG screenshots are renderer fixtures, not full app screenshots or a live streaming animation. See the [README comparison](../README.md).

The font fallback and this direction fix solve separate rendering problems. Neither changes model output language, translates UI strings, nor turns the entire application layout RTL. The binary package includes only the font fallback; including this source fix requires rebuilding Cline.
