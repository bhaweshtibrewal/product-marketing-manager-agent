# Changelog

All notable changes to Product Marketing Manager are listed here. Versions follow semantic versioning.

## v0.5.3

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `claims_scan.py` missed user counts written with million or thousand ("Over 2.5 million users"). They are now claims, and two pages that count the same thing differently are compared at their full size.
- Fixed: the word "report" on its own counted as a named source. A report now counts only as "report from", "report by" or "report dated".
- Fixed: a Markdown link to a page of the same site, such as `[See the study](/study)`, was not seen as a link beside the claim.
- Fixed: a claim repeated in one file was listed once with no word about the other places. It is still listed once, now with every other line it is on.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Product Marketing Manager: tell your product's story with claims you can prove". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `references/one-sitting-rewrite.md`. Paste a homepage, get the claims table and a new top of the page, shown before and after on
  an invented company.
- New: `scripts/claims_scan.py` lists claims of nine kinds with their exact words, says whether a proof stands beside them and finds
  the same thing counted differently on two pages.
- Changed: page copy no longer waits for an agreed Proof Card from another agent. The chain for a team is in `references/story-to-pages.md`.
- `SKILL.md` is less than half as long and gives a first result before it asks anything.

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
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `product-marketing-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
- Upgraded after the crew review: new workflow steps, references, a worked example and named hand-offs.
- Grew into the whole product story: positioning and story order through Positioning Strategist Agent, the messaging framework, the homepage and every web page through Homepage Messaging Strategist Agent and Website Strategist Agent, plus comparison claim checks, a boilerplate pack and an outside-reviewer panel.
