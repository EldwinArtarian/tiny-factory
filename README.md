# Tiny Factory

Tiny Factory is a way to run one work order with a lead agent and a team of specialists. The lead assigns work, reviews results, sends focused revisions, and brings scope decisions to you. The interactive simulator shows how that workflow compares with a solo run in tokens and estimated API cost.

[Open the live ChatGPT Sites demo](https://tiny-software-factory.promptsolutions.chatgpt.site) · [Browse the exported site source](site/index.html)

## Use it

1. Open the live demo or open `site/index.html` locally in a browser.
2. Choose 3–5 members, reading per member, and each seat's model and effort. Compare **Cost** and **Tokens**.
3. Click **Send work order** and step through assignment, revision, and human approval. The demo simulates a CSV export work order entirely in your browser.

## Run a real work order in Codex

Clone this repo and open the checkout as your Codex project. Codex discovers the [bundled skill](.agents/skills/tiny-factory/SKILL.md) under `.agents/skills/` for this checkout. A separate installation is only needed if you want the skill available in unrelated projects. [Codex skill discovery](https://developers.openai.com/codex/skills#where-to-save-skills)

Select **Tiny Factory** in the skill picker or use `$tiny-factory` in the CLI or IDE extension, then give it your work order and the project paths it needs. Review the proposed team and estimate before dispatch. To use the skill from another project, copy the entire `.agents/skills/tiny-factory` folder into that project's `.agents/skills/` or into `~/.agents/skills/` for user-wide access. If it doesn't appear after copying, restart Codex.

## Run a real work order in Claude Code

Clone the repo, start Claude Code in the checkout, and enter `/tiny-factory <your work order>`. Claude Code discovers the [bundled project skill](.claude/skills/tiny-factory/SKILL.md) with no separate installation. It proposes a team and estimate for your approval before dispatch. [Claude Code skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load)

For another project, copy the entire `.claude/skills/tiny-factory` folder into that project's `.claude/skills/`. For all local projects, copy it into `~/.claude/skills/`. The [Claude setup notes](CLAUDE.md) and [tool-neutral agent briefs](agents/README.md) cover the workflow and optional project agents.

Build an interactive factory with up to 30 seats using the [custom factory guide](docs/custom-factory.md). See [pricing assumptions](docs/pricing.md) and the provider rates. [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) · [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)

Factories of any size, alternative orchestration methods, new examples, and small fixes are all welcome. See [Contributing](CONTRIBUTING.md). Released under the [MIT License](LICENSE).
