# Tiny Factory

Tiny Factory is a way to run one work order with a lead agent and a team of specialists. The lead assigns work, reviews results, sends focused revisions, and brings scope decisions to you. The interactive simulator shows how that workflow compares with a solo run in tokens and estimated API cost.

[Open the live ChatGPT Sites demo](https://tiny-software-factory.promptsolutions.chatgpt.site) · [Browse the exported site source](site/index.html)

## Use it

1. Open the live demo or open `site/index.html` locally in a browser.
2. Choose 3–5 members, reading per member, and each seat's model and effort. Compare **Cost** and **Tokens**.
3. Click **Send work order** and step through assignment, revision, and human approval. The demo simulates a CSV export work order entirely in your browser.
4. To run real tasks, open this repository in Codex and ask it to use `$tiny-factory` with your work order. Review the proposed team and estimate before dispatch. The [Claude entry point](CLAUDE.md) and [tool-neutral agent briefs](agents/README.md) describe the same workflow for other runtimes.

Build an interactive factory with up to 30 seats using the [custom factory guide](docs/custom-factory.md). See [pricing assumptions](docs/pricing.md) and the provider rates. [OpenAI API pricing](https://developers.openai.com/api/docs/pricing) · [Claude API pricing](https://platform.claude.com/docs/en/about-claude/pricing)

Factories of any size, alternative orchestration methods, new examples, and small fixes are all welcome. See [Contributing](CONTRIBUTING.md). Released under the [MIT License](LICENSE).
