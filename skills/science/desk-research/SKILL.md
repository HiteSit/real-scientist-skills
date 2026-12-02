---
name: desk-research
description: Answer a science question by reading existing sources (papers, software documentation, reviews, database documentation) and keep the answer in the repo's shared library, .science/library/. Use when framing a study needs reading, or when a question needs reading before a probe can be chosen or run.
license: MIT
---

# Desk Research

**Desk research** answers a question by reading existing sources: academic papers, software and tool documentation, reviews, database documentation, standards. For a chat-only answer, consult sources read-only and answer with citations. The library workflow below is for reading the user wants to keep, including an overview or bibliography.

Keep saved reading in the **library**, `.science/library/`: one shared collection for the whole repo. Studies link to pages; pages never name a study, so later studies can reuse them. Read the index first, append searches and page changes to the log, and keep the raw search outputs beside the pages they support.

Desk research reads; it downloads no data. When the answer points to data a probe will load (a database export, a published dataset, a model checkpoint), the page names it with its source, release and licence, and the probe that needs it fetches it into its own folder (see **Data** in `lab-notebook`).

Read `.science/SETUP.md` for the domain.

## The library

```
.science/library/
  index.md                  one line per page, grouped by topic; read first, before any new search
  log.md                    append-only record of every search and page change
  <slug>.md                 one page per research question or topic
  searches/
    <YYYY-MM-DD>-<slug>/    one per search run with a tool
      query.md              tool, exact query, filters, date, number of hits, what was kept and why
      results.json          the tool's output, saved as returned (or .csv, whatever it returns)
      references.bib        the kept papers, with DOIs
```

**Page**, named by slug, flat at the library root:

```markdown
# <title>

**Question:** <what this page answers>
**Updated:** <YYYY-MM-DD>

## Answer
<the answer, each claim cited to its source by DOI or URL>

## Evidence
- [searches/<date>-<slug>](searches/<date>-<slug>/query.md): <what that search contributed>
- <a database, dataset or checkpoint the answer points to>: <source, release, licence, how to fetch it>

## Gaps
<what could not be found or verified, and secondary sources used in place of primary ones>
```

A page grows: a later question on the same topic extends it instead of starting a new one, and **Updated** moves.

**index.md** groups pages under `## <topic>` headings, one line each: `- [<title>](<slug>.md): <one-line answer>`.

**log.md** is append-only, one entry per event, so `grep '^## \[' log.md` lists the history: `## [YYYY-MM-DD] search | <slug>: <tool>, <hits> hits, <kept> kept (for <study>)`, `## [YYYY-MM-DD] page | <slug>: new`, `## [YYYY-MM-DD] update | <slug>: <what changed>`. The `(for <study>)` note is the only place a study is named.

**Primary sources first**: the paper, the official database, the tool's own documentation, never a write-up of them. Follow every claim back to the source that owns it, and name data by the database or the authors' release, at a pinned version. A secondary source is used only when no primary one is reachable, and is marked as such under **Gaps**.

## Literature tools

When a question is bibliographic (finding, reading or checking papers), use the literature tools this harness exposes before generic web search: literature MCP servers (Scite, Semantic Scholar, publisher servers such as Wiley, and the like) and skills or APIs such as OpenAlex. Check which are available at the start of every run, since they differ by harness, and name them in each subagent's brief.

With those tools:

- search with the domain's own vocabulary and several queries per question;
- save every search run under `searches/`, the tool's output exactly as returned;
- cite only papers the tools actually returned, by DOI;
- check retractions and corrections where the tool reports them.

If no literature tool is available, use web search on primary sources and say so under **Gaps**.

## Look up

Every question starts here. Read `index.md` and open the pages that look relevant. When a page already answers the question, report it with its link, and stop: nothing is searched twice. When a page answers it in part, the research below extends that page.

## Research

1. **Collect the questions** the look-up left open.
2. **Start one research subagent per question**, all at once, in the background, each with a fresh context window. They work in this checkout, on this branch, and leave git to you. Each writes only its own `searches/<date>-<slug>/` folders, so they never collide. Brief each with **context pointers**, not copies: the question and slug, `.science/SETUP.md`, the library layout above, any existing page it extends, and the literature tools available. Each reports back a draft answer with its citations.
3. **Keep working while they read.** The caller goes on with whatever does not depend on the answer.
4. **Check each report**: every claim cited, every search saved as returned, every data source the answer points to named with its release and licence. Send anything missing back to the same subagent.
5. **Write the page yourself.** You alone write pages, `index.md` and `log.md`, so parallel subagents and parallel studies never collide on the shared files. Write or extend the page, add or update its index line, append the log entries.
6. **Checkpoint the library**: use `library: <slug>` for the verified page, search receipts and relevant index/log changes under **Commits and tags** in `lab-notebook`.

Done when each saved answer has a page with sources and provenance, an index line and an authorized checkpoint or reported blocker. Return each page's link. With a saved study and write scope, link it from the opening **Background**, the notebook's **Library** or the relevant probe's **Builds on**. Without a saved study, the link is enough.
