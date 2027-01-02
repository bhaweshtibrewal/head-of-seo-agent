<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Head of SEO Agent: See which AI assistants can open your site and what shuts the others out. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Head of SEO: find out what hides your site from Google and AI

AI SEO strategy agent: an AI agent skill for any AI assistant or agent.

<h3>See which AI assistants can open your site and what shuts the others out.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.5" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/head-of-seo-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of ai_doors.py on an invented site: ten assistants are checked, seven can come in and three are shut out, each with the line or status that does it." width="100%"></picture></p>

</div>

**Head of SEO Agent** is a free, open-source AI agent skill. It checks ten AI assistants against your robots.txt, page tags and server log, says what shuts each one out and plans search and AI visibility by evidence with a monthly readout. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The one change that opens it</h3>

<img align="right" src="assets/row-1.svg" alt="The one change that opens it: quoted from the worked example" width="470">

Each closed door comes with what to change, and what would change nothing.

<br clear="all">

<h3>Work ranked by what it moves</h3>

<img align="right" src="assets/row-2.svg" alt="Work ranked by what it moves: quoted from the worked example" width="470">

You get a short list with the biggest gap first, not a long list of every possible fix.

<br clear="all">

<h3>A move that keeps its traffic</h3>

<img align="right" src="assets/row-3.svg" alt="A move that keeps its traffic: quoted from the worked example" width="470">

A URL map is tested on staging and checked again four weeks after the release.

<br clear="all">

<h3>A readout with the next step</h3>

<img align="right" src="assets/row-4.svg" alt="A readout with the next step: quoted from the worked example" width="470">

Each month ends with one headline result and the one thing to do next.

<br clear="all">

**What it won't do:** repeating the weekly checks (use the [SEO Specialist Agent](https://github.com/bhaweshtibrewal/seo-specialist-agent)) or writing the pages (use the [Content Writer Agent](https://github.com/bhaweshtibrewal/content-writer-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

1. Checks ten AI assistants against your robots.txt, page tags, headers and server log.
2. Gives three robots.txt files to paste and shows where the switches in Search Console and the CDN are.
3. Ranks at most three moves by evidence and names the tactics that do nothing, with the engine's own words.
4. Builds a question bank from what buyers type and hands the best ones to the writer.
5. Reviews titles, descriptions, canonicals, internal links and Core Web Vitals.
6. Runs a move to a new domain or new URLs on a checklist.
7. Writes the monthly page from runs that can be compared.
8. Keeps a register of sources for a plan with many claims.
9. **Self-setup.** It reads `.crew/profile.md` and `.crew/head-of-seo-agent.md` if they exist and asks at most 3 questions with defaults (never a secret, never over your edits).

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-seo-agent
cd head-of-seo-agent/skills/head-of-seo-agent/scripts/sample-site
python3 ../ai_doors.py --robots robots.txt --page home.html --log access.log | head -13
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/head-of-seo-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only head-of-seo-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by every crew
member) and `.crew/head-of-seo-agent.md` if they exist, asks at most 3 short questions with defaults and offers to save the
answers. Skip any question, or say "reconfigure" later. No secrets are stored.

## How it works

1. The skill is one folder: `skills/head-of-seo-agent/SKILL.md` plus 8 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Never invent facts, numbers or quotes. Open every number at its source before you use it.
- What an engine does: its own page decides, never a majority of blog posts.
- An open door is not a ranking. Say so.
- Never send a crawler's name from your own machine to test. CDNs check the address, so it proves nothing.
- You plan and review. You contact nobody, submit nothing and publish nothing without the owner's yes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Set up our SEO and AI visibility plan for launch."
- "Why do AI assistants never mention our site?"
- "Should we let AI crawlers read our site?"
- "What should we write next to show up in AI assistants' answers?"
- "Review these page titles and descriptions."
- "Read out this month's search and AI-answer results."
- "Which directories and mentions matter most for us?"
- "We are moving to a new domain" or "we are changing our URL structure."

## Example prompts

```text
Set up an SEO and AI visibility plan for example.com before launch. We want AI answer engines to name us.

Should we block AI training crawlers but allow AI search crawlers? Show me how to prove our site does what we decide.

Review the titles and descriptions of our ten newest pages and give me a fix table.

We move the blog from /resources/ to /blog/ next month. Build the migration plan and URL map.

Build our SEO source library from these three research reports and grade every source.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`ai_doors.py` does not see the switch in Google Search Console, and an open door is not a ranking. What each bot does is quoted from its
owner's page, read on 31 December 2026.

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Head of SEO Agent is one folder in the open Agent Skills format (`skills/head-of-seo-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/head-of-seo-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install head-of-seo-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/head-of-seo-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only head-of-seo-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/head-of-seo-agent
mkdir -p ~/.agents/skills && cp -R head-of-seo-agent/skills/head-of-seo-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Head of SEO Agent?

Head of SEO Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It plans search and AI visibility by evidence: crawler policy, search consoles, question bank, metadata standards, earned mentions and a monthly readout.

### Does Head of SEO Agent work with my AI assistant?

Yes. Head of SEO Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Head of SEO Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Head of SEO Agent installed?

Run `npx skills add bhaweshtibrewal/head-of-seo-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Head of SEO Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install head-of-seo-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/head-of-seo-agent
/plugin install head-of-seo-agent@head-of-seo-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/head-of-seo-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/head-of-seo-agent
cp -R head-of-seo-agent/skills/head-of-seo-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/head-of-seo-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/head-of-seo-agent/SKILL.md          the workflow (Agent Skills format)
skills/head-of-seo-agent/references/   playbooks, templates and checklists the skill loads on demand
skills/head-of-seo-agent/scripts/          the script that checks the doors, with a sample site
tests/                            plain-assert tests (python3 tests/run_all.py)
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/head-of-seo-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/head-of-seo-agent/issues/new?template=agent-got-it-wrong.yml&agent=Head%20of%20SEO%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/head-of-seo-agent/edit/main/skills/head-of-seo-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Head of SEO Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
