<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Product Marketing Manager Agent: Find the claims on your homepage you cannot back up, then rewrite it from what is true. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Product Marketing Manager: tell your product's story with claims you can prove

AI product marketing agent: an AI agent skill for any AI assistant or agent.

<h3>Find the claims on your homepage you cannot back up, then rewrite it from what is true.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/product-marketing-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of claims_scan.py on an invented homepage: 12 claims without a proof beside them. Two pages give two different user counts." width="100%"></picture></p>

</div>

**Product Marketing Manager Agent** is a free, open-source AI agent skill. It lists every claim on your homepage with its exact words and the proof it lacks, writes a new top of the page from what is true and keeps the claims register, launch briefs and sales answers in step. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>What to do about each one</h3>

<img align="right" src="assets/row-1.svg" alt="What to do about each one: a captured run" width="470">

Every claim comes with its line, its kind and what would make it true.

<br clear="all">

<h3>A new top of the page</h3>

<img align="right" src="assets/row-2.svg" alt="A new top of the page: quoted from the worked example" width="470">

It is written only from the claims that stay.

<br clear="all">

<h3>Sales gets answers from lost deals</h3>

<img align="right" src="assets/row-3.svg" alt="Sales gets answers from lost deals: quoted from the worked example" width="470">

A battlecard says where the alternative is strong and gives a question to ask the buyer.

<br clear="all">

<h3>Say who it is not for</h3>

<img align="right" src="assets/row-4.svg" alt="Say who it is not for: quoted from the worked example" width="470">

The position includes the buyer you turn away, taken from your own lost deals.

<br clear="all">

**What it won't do:** price numbers (use the [Pricing Analyst Agent](https://github.com/bhaweshtibrewal/pricing-analyst-agent)) or the launch ladder and posts (use the [Launch Planner Agent](https://github.com/bhaweshtibrewal/launch-planner-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Product Marketing Manager agent makes one product story true and plain.

1. **Homepage in one sitting.** Every claim with keep, soften or cut, then a new top of the page from what stays.
2. **Claims scan.** A script that lists claims of nine kinds with their exact words and finds counts that disagree.
3. **Claims register.** What you may say, with proof, date and where it may stand.
4. **Message base.** One line, today's way, at most three pillars and words to use.
5. **Releases.** Launch, announce or log, with one sentence for each place.
6. **Answers.** For objections, and for AI assistants that describe you wrongly.
7. **Comparison claims.** Only what the rival's own page says, dated, with region and licence checks.
8. **Win and loss notes.** Three lines per deal and a one-page battlecard per alternative.
9. **About text and pitches.** Three lengths, bios and spoken pitches of 15 and 30 seconds.
10. **For a team.** Who writes which page in which order and a panel of outside readers.

It drafts and lists what it could not prove. It does not publish.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/product-marketing-manager-agent
cd product-marketing-manager-agent/skills/product-marketing-manager-agent/scripts/sample
python3 ../claims_scan.py home-before.html about.txt | grep -E "^[0-9]+[.]|^TWO|^Claims"
python3 ../claims_scan.py home-before.html | sed -n 7,9p
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/product-marketing-manager-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only product-marketing-manager-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by
every crew member) and `.crew/product-marketing-manager-agent.md` if they exist, asks at most 3 short questions with
defaults and offers to save the answers. They are who the page is for, which claims they can prove and which words they
never want to read. Skip any question, or say "reconfigure" later. No secrets are stored, only environment variable
names.

## How it works

1. The skill is one folder: `skills/product-marketing-manager-agent/SKILL.md` plus 10 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- A claim stays only when you saw the proof today, or the founder says where it is.
- Their exact words in quotation marks. Never check a claim you have already softened.
- Never invent a number, a customer, a quote or a result.
- Live features only. Beta is called beta. Planned is not on the page.
- "Secure", "private" and "compliant" never stand alone: say how. Only certificates they hold.
- "Works with", never "partner", unless a contract says so.
- Name tools as tested examples. Never claim one that nobody has tried.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Write our positioning" or "our messaging is all over the place."
- "Rewrite our homepage" or "plan the messages for every page on the site."
- "Check the claims on our comparison page before it goes live."
- "Write our About text, founder bios and a 30-second pitch."
- "We ship this feature next week. What do we say?"
- "Is this claim on the homepage still true?"
- "Sales keeps hearing the same objection. Give them an answer."
- "Write the product brief" or "a use case brief for this industry."
- "AI assistants describe us wrongly. What should they say?"
- "Write the changelog entry for this release."

## Example prompts

```text
Build our claims register and message base. The product is an invoicing tool for freelancers.
Here is the homepage and the feature list: <paste>.

We ship recurring invoices on Monday. Write the release message brief and the changelog entry.

Sales keeps hearing "we already use spreadsheets". Write the objection answer.

Which tier is each of these three releases? Then write the tier 1 brief.

Here are this month's win/loss notes: <paste>. Roll them up and tell me what to change.

Rewrite our homepage end to end. Get the position agreed first, then run the homepage and site work.

Check every claim on our comparison page against the register and list the legal checks still open.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`claims_scan.py` does not see words in pictures, text that loads later or whether a proof is true.

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Product Marketing Manager Agent is one folder in the open Agent Skills format (`skills/product-marketing-manager-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/product-marketing-manager-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install product-marketing-manager-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/product-marketing-manager-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only product-marketing-manager-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/product-marketing-manager-agent
mkdir -p ~/.agents/skills && cp -R product-marketing-manager-agent/skills/product-marketing-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Product Marketing Manager Agent?

Product Marketing Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It owns positioning, the Reader Path, the messaging framework and every web page from the homepage on, with a claims register tied to proof, launch kits and sales enablement.

### Does Product Marketing Manager Agent work with my AI assistant?

Yes. Product Marketing Manager Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Product Marketing Manager Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Product Marketing Manager Agent installed?

Run `npx skills add bhaweshtibrewal/product-marketing-manager-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Product Marketing Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install product-marketing-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/product-marketing-manager-agent
/plugin install product-marketing-manager-agent@product-marketing-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/product-marketing-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/product-marketing-manager-agent
cp -R product-marketing-manager-agent/skills/product-marketing-manager-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/product-marketing-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/product-marketing-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/product-marketing-manager-agent/references/       playbooks, templates and checklists the workflow loads
skills/product-marketing-manager-agent/scripts/   the script the skill runs, with sample data beside it
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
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
python3 tests/run_all.py   # the tests: standard library only, no network
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/product-marketing-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/product-marketing-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Product%20Marketing%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/product-marketing-manager-agent/edit/main/skills/product-marketing-manager-agent/SKILL.md), change it and press the green button. GitHub makes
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

Product Marketing Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
