# Codex CLI seats

Discover the CLI in the shell that would run the members. On PowerShell use `Get-Command codex`, on POSIX use `command -v codex`. Check `codex --version`, `codex --help` and `codex exec --help`. Read the installed version's model catalog when available (for example, `codex debug models`). Use the catalog's exact selectable GPT IDs and supported efforts. A bundled catalog or remembered ID alone does not establish account access.

Test the likely choice with one tiny non-interactive read-only request in an empty temporary directory. Ask only for the literal word READY and no tools. Require a successful exit and the expected final answer. On failure, mark the CLI route unavailable for the failed selection. For model-specific failures, another catalog-listed choice can be probed. For authentication or runner failures, use working native seats or offer briefs. Advertise only verified CLI models. To expand the list on request, probe additional catalog candidates before offering them. Account for reported probe usage separately.

With CLI versions that support these flags, pass the probe or member brief through stdin:

```text
codex -a never exec -C <isolated-directory> -s read-only -m <verified-id> -c model_reasoning_effort=<supported-effort> --ephemeral --json -
```

Use arguments appropriate to the installed version. Add `--skip-git-repo-check` for an intentional non-repo directory when required. Keep shell interpolation out of the brief by piping literal text or a file. For writers, pass `workspace-write` and the member's isolated workspace. Restrict tools and external effects to the scope of the brief. Capture the terminal result, exit status and reported usage from the event stream; use the final member message as the handoff. Never treat partial output after an error as completion.

If the CLI rejects an effort, choose the nearest supported lower level, disclose the change and revise the estimate before work at the new setting. If no lower level is available, return to seat selection. Keep the same logical seat and run ledger when a CLI revision needs a fresh process. Include the prior artifact, failing check and corrected brief.
