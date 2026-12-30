<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" alt="Product Marketing Manager Agent: Positioning, claims tied to proof and release briefs. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Product Marketing Manager Agent: AI product marketing agent

[![license: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-3B82F6?style=flat-square)](LICENSE) [![version: 0.1.0](https://img.shields.io/badge/version-0.1.0-8B5CF6?style=flat-square)](CHANGELOG.md) [![Checks](https://img.shields.io/github/actions/workflow/status/bhaweshtibrewal/product-marketing-manager-agent/check.yml?style=flat-square&label=checks)](https://github.com/bhaweshtibrewal/product-marketing-manager-agent/actions/workflows/check.yml) [![GitHub stars](https://img.shields.io/github/stars/bhaweshtibrewal/product-marketing-manager-agent?style=flat-square&logo=github&color=E8B25B)](https://github.com/bhaweshtibrewal/product-marketing-manager-agent/stargazers) [![Last commit](https://img.shields.io/github/last-commit/bhaweshtibrewal/product-marketing-manager-agent?style=flat-square&color=10B981)](https://github.com/bhaweshtibrewal/product-marketing-manager-agent/commits/main) [![format: Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-F97316?style=flat-square)](skills/product-marketing-manager-agent/SKILL.md)

**Works with**

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?style=flat-square&logo=claude&logoColor=white) ![ChatGPT](https://img.shields.io/badge/ChatGPT-10A37F?style=flat-square&logo=openai&logoColor=white) ![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white) ![Codex](https://img.shields.io/badge/Codex-111111?style=flat-square&logo=openai&logoColor=white) ![Cursor](https://img.shields.io/badge/Cursor-000000?style=flat-square&logo=cursor&logoColor=white) ![GitHub Copilot](https://img.shields.io/badge/GitHub%20Copilot-24292F?style=flat-square&logo=githubcopilot&logoColor=white)

[Install](#quick-install) · [MCP](#use-it-over-mcp) · [What it does](#what-it-does) · [First run](#first-run) · [Use it with](#use-it-with) · [Examples](#example-prompts) · [When to use it](#when-to-use-it) · [All crew members](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [Connect with Bhawesh](#about-the-maker)

</div>

**Product Marketing Manager Agent** is a free, open-source AI agent skill. It owns positioning, the Reader Path, the messaging framework and every web page from the homepage on, with a claims register tied to proof, launch kits and sales enablement. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

> **See all 115 AI agents in Bhawesh Tibrewal's AI Crew, led by Frontier Mode:** [the crew hub](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [the website with every agent](https://bhaweshtibrewal.github.io/xtarvrse-skills/)

## Quick install

```bash
npx skills add bhaweshtibrewal/product-marketing-manager-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole crew of 115 AI agents, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add product-marketing-manager -- npx -y bhaweshtibrewal-crew --only product-marketing-manager-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

## What it does

The Product Marketing Manager agent owns one true product story, from the first positioning choice to the live site.

1. **Positioning and story order.** Briefs the Positioning Strategist agent, reviews its Proof Cards against the proof and takes the choice to the owner.
2. **Messaging framework.** Turns the agreed position into the message base every page, deck and talk track uses.
3. **Homepage and web pages.** Runs the chain end to end: site plan, homepage message, page briefs, final words, a claim check, then the build.

4. **Claims register.** Every public claim with its exact wording, proof, condition and where it may appear.
5. **Release briefs.** What changed, for whom, what to say, what not to say and where it goes.
6. **Briefs and changelog.** Briefs for the product, each solution and each use case. One-sentence changelog entries.
7. **AI answer set.** The quotable answers you want AI assistants to give about your product.
8. **Sales support.** Objection answers with proof, an internal alternatives map and one-page battlecards.
9. **Release tiers.** Launch, announce or log, with the rule that picks each.
10. **Win/loss notes.** Three short lines whenever a deal closes or a trial ends, folded into the messaging every month.
11. **Pricing page words.** Who each plan suits, said the way buyers say it. The numbers stay with the pricing owner.
12. **Comparison claims.** A difference matrix with dated sources, plus region and licence checks before any comparison page.
13. **Boilerplate pack.** About text at three lengths, bios and spoken pitches of 15 and 30 seconds.
14. **Outside-reviewer panel.** Blank persona templates that log each reviewer's bias separately from its expertise, run over the whole story.
15. **Tool-neutral copy.** Leads with the general fit, names tools only as tested examples and never claims an untested
   runtime.

It writes Markdown files in your project and a list of claims it could not prove.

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
- "ChatGPT describes us wrongly. What should it say?"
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

## How it works

1. The skill is one folder: `skills/product-marketing-manager-agent/SKILL.md` plus 9 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers, customers, results or quotes.
- A claim that is not in the claims register is not used.
- When the register and the product disagree, the product wins. Fix the register the same day.
- Changes to the core positioning lines are the owner's decision. You propose. You do not publish them.
- Positioning comes before pages. No homepage or page copy starts until the Proof Card is agreed.

## First run

On first use in a project the skill sets itself up. It reads `.crew/profile.md` (shared by every crew member) and
`.crew/product-marketing-manager-agent.md`, or detects what it can from your project and asks at most 5 short questions with suggested
defaults. It reads your docs, release notes and any Proof Card, then asks who the buyer is and which tools have been tested. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## Use it with

Product Marketing Manager Agent is one folder in the open Agent Skills format (`skills/product-marketing-manager-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/xtarvrse-skills` then `/plugin install product-marketing-manager-agent@xtarvrse-skills` or copy `skills/product-marketing-manager-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/product-marketing-manager-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Attach `SKILL.md` to a project or a custom GPT and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/product-marketing-manager-agent
mkdir -p ~/.agents/skills && cp -R product-marketing-manager-agent/skills/product-marketing-manager-agent ~/.agents/skills/
```

## FAQ

### What is Product Marketing Manager Agent?

Product Marketing Manager Agent is a free, open-source AI agent skill published as part of Xtarvrse Skills. It owns positioning, the Reader Path, the messaging framework and every web page from the homepage on, with a claims register tied to proof, launch kits and sales enablement.

### Is Product Marketing Manager Agent a Claude skill?

Yes. Product Marketing Manager Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the Xtarvrse marketplace.

### Does Product Marketing Manager Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On a ChatGPT plan without skills, attach `SKILL.md` to a project or a custom GPT and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Product Marketing Manager Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/product-marketing-manager-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Product Marketing Manager Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Product Marketing Manager Agent installed?

Run `npx skills add bhaweshtibrewal/product-marketing-manager-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Product Marketing Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

## Install

### 1. From the Xtarvrse marketplace (all skills)

```text
/plugin marketplace add bhaweshtibrewal/xtarvrse-skills
/plugin install product-marketing-manager-agent@xtarvrse-skills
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
cp -R product-marketing-manager-agent/skills/product-marketing-manager-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/product-marketing-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

## Repo layout

```text
skills/product-marketing-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/product-marketing-manager-agent/references/       playbooks, templates and checklists the workflow loads
AGENTS.md                         the same workflow for other agents
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           banner and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/product-marketing-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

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

> **See all 115 AI agents in Bhawesh Tibrewal's AI Crew, led by Frontier Mode:** [the crew hub](https://github.com/bhaweshtibrewal/xtarvrse-skills) · [the website with every agent](https://bhaweshtibrewal.github.io/xtarvrse-skills/)
