# Changelog

All notable changes to Head of SEO Agent are listed here. Versions follow semantic versioning.

## v0.5.5

- A header such as `X-Robots-Tag: max-image-preview:large, nosnippet` is read in full. Before, the preview size was taken for a bot's name and the `nosnippet` behind it was missed. `max-snippet: 0` with a space counts too.
- `--headers` stops when the file holds a redirect or an error answer. Before, the headers of a redirect gave an all clear for the page. With `curl -sIL` the last answer counts.
- A mistyped rule such as `Disalow: /` is now named with its line. So is a bot's name with a star behind it.
- Logs: a bot's name inside a page address or a referrer no longer counts as a visit of that bot. Fetches of robots.txt are also known in JSON logs that say `request_uri`, `requestUrl` or `request`, so they no longer hide refused pages. A JSON list is read in full. The answers 402, 444 and 451 count as turned away.
- `/café` and `/caf%C3%A9` are the same address.

## v0.5.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.3

- The page has a new title: "Head of SEO: find out what hides your site from Google and AI". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.2

- Fixed: the crew's hub refused v0.5.1, because one table row in `references/crawler-policy.md` looked like a command that runs a download. It says the same in other words now.

## v0.5.1

Fixes to `ai_doors.py`. The results stay the same.

- Fixed: a robots.txt with a long path and a rule with many stars could keep the check busy for minutes or longer.
- Fixed: paths and names from robots.txt went to your screen with hidden characters and screen control codes. They are taken out.

## v0.5.0

- New: `scripts/ai_doors.py` checks ten AI assistants against your robots.txt, page tags, headers and server log. It names the
  line, tag or status that shuts one out, finds bots that robots.txt invites and the server turns away and warns about names
  no owner publishes. Tests and a sample site included.
- New: `references/crawler-policy.md` names every bot with its owner's own sentence and link, read on 31 December 2026, with three
  robots.txt files to paste and the switches no file shows.
- Fixed: the levers claimed things without a source. They now quote Google or say "rule of thumb". The claims that assistants
  build on Bing's index and that mentions beat links are out, because no engine's page we read says so.
- Changed: `SKILL.md` is less than half as long, starts with a result and works for a founder alone.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `head-of-seo-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Upgraded after the crew review: new workflow steps, references, a worked example and named hand-offs.
