---
name: feishu-doc-writer
description: Use when creating, importing, updating, or verifying Feishu/Lark cloud documents or wiki pages from Markdown or rich HTML widgets, especially when the user asks to generate a Feishu doc, write a colorful/richly styled Feishu doc or sharing page, write under a wiki node, use a Feishu MCP URL, follow a Feishu doc style guide, or read back a created document.
---

# Feishu Doc Writer

## Overview

Create Feishu/Lark documents from Markdown with the user's preferred document style, then verify the created document by reading it back. Prefer MCP tools over browser/manual instructions whenever a Feishu MCP server or Lark MCP tools are available.

## Required References

Before writing a Feishu document, read:

```text
references/feishu-doc-style-guide.md
references/rich-styling-guide.md
```

- `feishu-doc-style-guide.md` is the source of truth for document structure, tone, tables, Archify diagram preference, and "do not invent" rules.
- `rich-styling-guide.md` defines the two visual styling modes and copy-ready Feishu rich-syntax recipes.

## Visual & Styling Modes

Choose the styling mode before drafting:

1. **Mode A — Native Rich Feishu Markdown (Default)**
   - Use for collaborative docs (tech specs, PRDs, review docs, meeting notes, bug reports, weekly reports) written directly via `create-doc` / `update-doc`.
   - Actively apply Feishu MCP extended syntax from `references/rich-styling-guide.md` instead of plain black-and-white Markdown:
     - Inline status and metric highlights where useful: `<text color="..." background-color="..."> 已通过 </text>`
     - Semantic multi-color `<callout emoji="..." background-color="..." border-color="...">` (TL;DR, tips, warnings, risks)
     - Multi-column card grids: `<grid cols="2|3">` + `<column width="...">` containing `<callout>` cards (column widths must sum to 100; blank lines inside `<column>`)
     - `<lark-table>` when table cells need lists or structured multi-line blocks
   - Start the body with a short summary or a conclusion callout. Omit a standalone opening row of keyword or category badges by default. Include one if the user requests it or the template they ask to follow includes one.
   - Use Feishu's default color for headings, e.g. `## 章节标题`. Apply heading color only when requested by the user or specified by their chosen template. Use color sparingly in callouts and inline highlights.
2. **Mode B — Feishu HTML Widget Mode (Webpage-Grade Interactive Visuals)**
   - Use when the user asks for webpage-level rich styling, gradient hero sections, light/dark toggle, interactive simulators/tabs, multi-SVG technical sharing pages, or references a Feishu doc built with the HTML add-on (`<add-ons component-type-id="blk_6358a421bca0001c190a9805" .../>`).
   - Because `<add-ons>` is a **read-only block type** in `feishu-docs` MCP (`create-doc` / `update-doc` cannot create `<add-ons>` directly):
     1. Generate a self-contained single-file HTML (Tailwind CSS CDN, light/dark mode, inline SVGs, interactive JS, copy-to-clipboard toast) following `references/rich-styling-guide.md` Mode B, saved locally (e.g., `D:\Claire\gemini\<slug>\<slug>.html`).
     2. If a Feishu target (`wiki_node` / `folder_token`) is given, create the Feishu doc shell via `create-doc` (intro prose, `<mention-doc>` links, native styled context, and a `<callout emoji="🧩" background-color="light-purple">` placeholder marking where to insert the HTML widget).
     3. Give the user the local HTML path and concise 3-step paste instructions (`/HTML` → insert HTML widget → paste HTML).

## Diagram Routing

- **Feishu whiteboard or editable diagram.** For a new board, follow [Editable whiteboards](references/editable-whiteboards.md). Design and preview a polished SVG, then use the official Lark CLI to import it into an embedded board as editable nodes. Use the same route for diagrams outside Archify's supported types when a whiteboard fits. Respect any explicitly requested format. For existing boards, use the official edit workflow and preserve unaffected content.
- **Ordinary document illustration.** For new or materially changed architecture, workflow, sequence, data-flow, and lifecycle/state diagrams, use the installed [archify](../archify/SKILL.md) and [diagram verification](references/diagram-verification.md). Deliver a verified PNG and retain the local specification and HTML.
- Preserve existing resources during text-only edits. If the selected path is unavailable, retain the source and report the specific gap before changing formats or installing tools.

## Workflow

1. Identify the target:
   - `wiki_node`: a Feishu wiki URL or wiki node token when the user says "挂在这个下方" or gives a wiki page.
   - `folder_token`: only when the user explicitly gives a folder.
   - no location: create in the default personal space only if the user did not provide a target.
2. Prepare content:
   - Choose **Mode A (Native Rich Feishu Markdown, default)** or **Mode B (HTML Widget Mode)** per `references/rich-styling-guide.md`.
   - Follow `references/feishu-doc-style-guide.md` for structure, clarity, and "do not invent" rules.
   - Put the document title in the MCP `title` field and remove any matching first-level `# Title` from the Markdown body to avoid duplicate titles.
   - Do not hand-write a table of contents.
   - In Mode A, author Feishu native extended syntax directly (`{color="..."}`, `<text>`, `<callout>`, `<grid>` + `<column>`, `<lark-table>`) and convert any GitHub callouts like `> [!IMPORTANT]` into Feishu `<callout>` blocks. Never put code blocks, tables, or images inside `<callout>`.
   - Apply Diagram Routing before drawing (in Mode A; in Mode B, inline SVGs live inside the HTML widget). Record each diagram's section, source files, intended output, and expected count. Check the selected image or board write path before writing.
3. Write the document:
   - If an exposed Lark/Feishu MCP tool exists, use its document creation/import tool.
   - If the user provides a Feishu MCP server URL, call it directly with MCP HTTP JSON-RPC.
   - Prefer the MCP tool named `create-doc` when available because it supports `wiki_node`.
4. Verify:
   - Read the created document back with `fetch-doc` or the available document-read tool.
   - Confirm the title, non-empty body, and requested sections/tables. Read the relevant scope in full, including later diagrams; a truncated first-page response is not complete verification.
   - For diagrams, reconcile each write's returned image/board resource IDs, blocks, and warnings with the source inventory, then inspect the final document's corresponding diagrams. If IDs/counts are unavailable, use actual read-back evidence; do not infer completeness from the body or an absent warning.
   - Fix a failed diagram only in its uniquely identified location, preserve unrelated content, and read back again. Report the final Feishu link, verified diagram count when applicable, and any pending issue; partial diagram conversion is not complete delivery.

## Connection and Uncertain Writes

- If tools are missing, disconnected, or unauthorized, help the user reconnect through the available entry point; cloud-document renewal may use `https://open.feishu.cn/page/mcp`. Preserve the target and progress, and distinguish permission/scope errors from expired authorization. After user authorization, verify the original target with a read-only MCP call before resuming; browser login alone does not prove MCP recovery.
- If a write returns `task_id`, query that task's status with the available tool instead of submitting the write again. On a timeout or uncertain result, inspect the original target before retrying; an unresolved result stays pending, not failed or completed.
- Do not create a replacement document or duplicate append to recover a diagram. Keep the original document ID/URL and update only confirmed missing or failed content within the user's approved scope.

## MCP HTTP Pattern

Use this pattern when the user gives a URL like `https://mcp.feishu.cn/mcp/...` and the normal tool surface has stale credentials or lacks `create-doc`.

- Use an available MCP-compatible HTTP client that handles both JSON and SSE responses, session state, and initialization. Do not treat a raw `text/event-stream` body as JSON or build a second authentication system.
- Initialize the connection and list tools to inspect their current schemas before calling them. Keep credential-bearing server URLs out of reports, artifacts, and logs.
- Call the available creation tool with the requested `title`, `markdown`, and mutually exclusive location argument such as `wiki_node`. Preserve the returned document/task ID, then read back the original document with `fetch-doc` or its equivalent without an arbitrary short character limit.
- If no compatible client is available, help reconnect the built-in MCP tools instead of installing dependencies or retrying raw writes whose results cannot be interpreted safely.

## Markdown Preparation Notes

Use UTF-8 file reads for Chinese content. If PowerShell pipelines corrupt Chinese text into question marks, avoid inline Chinese scripts and read titles/content from files instead.

Minimal title/body split:

```js
let markdown = fs.readFileSync(markdownPath, "utf8");
const firstLine = markdown.split(/\r?\n/, 1)[0] || "";
const title = firstLine.replace(/^#\s*/, "").trim() || fallbackTitle;
markdown = markdown.replace(/^#\s+[^\r\n]+\r?\n\r?\n?/, "");
```

Callout conversion:

```js
function convertCallout(md, tag, emoji, bg) {
  const pattern = new RegExp("> \\\\[!" + tag + "\\\\]\\\\n> ([^\\\\n]*(?:\\\\n> [^\\\\n]*)*)", "g");
  return md.replace(pattern, (_, body) =>
    `<callout emoji="${emoji}" background-color="${bg}">\n${body.replace(/^> /gm, "")}\n</callout>`
  );
}
```

## Quick Reference

| User request | Action |
|---|---|
| "生成飞书文档" | Read style & rich-styling guides, apply Mode A native rich syntax, call `create-doc`, read back |
| "写一篇彩色/精美/网页风/交互式飞书分享文档" | Use Mode B: generate standalone HTML widget file + optional Feishu doc shell via `create-doc` + paste guide |
| "挂在这个 wiki 下方" | Pass the wiki URL/token as `wiki_node` |
| "我给你飞书 MCP URL" | Use HTTP JSON-RPC, list tools if needed, call `create-doc` |
| "重新完善飞书文档" | Create/update content using the embedded style guide, then verify |
| "写开发文档，必要时配图" | Invoke installed `archify` for supported diagrams, validate and export PNG, insert through a supported image path, then read back |
| "画个好看、可编辑的飞书白板" | Follow [Editable whiteboards](references/editable-whiteboards.md) to design, import, and verify editable nodes |
| "确认写进去了没" | Read back the requested content; verify corresponding diagrams when present |

## Common Mistakes

| Mistake | Fix |
|---|---|
| Duplicating the H1 title in the body | Put the title in `title`; remove matching first body H1 |
| Using stale built-in Lark tools after the user provides a new MCP URL | Call the provided MCP URL directly |
| Claiming the doc is written without verification | Always read back with `fetch-doc` |
| Treating a successful body read-back as proof all diagrams converted | Check the source inventory, returned boards/warnings, and final diagram content |
| Retrying a timed-out create/append immediately | Query the task or original target first; do not duplicate content |
| Treating `.env.local` or secrets as doc content | Never include secrets unless the user explicitly asks and it is safe |
| Putting code blocks, tables, or images inside `<callout>` | Keep `<callout>` to text, headings, lists, and quotes only |
| `<grid>` column widths not summing to 100 or missing blank lines | Ensure `<column width="...">` sums to 100 and leave blank lines before/after inner content |
| Attempting to write `<add-ons>` HTML widgets directly via `create-doc` | `<add-ons>` is read-only in MCP; deliver a standalone HTML file + optional doc shell and paste instructions |
| Letting PowerShell corrupt Chinese script literals | Read Chinese from UTF-8 files or encode literals safely |

## Success Report

End with:

- the Feishu URL returned by the tool,
- whether read-back verification succeeded,
- expected versus verified diagrams, when diagrams were requested,
- the local source file path if one was generated,
- any missing permission or unsupported tool capability if blocked.
