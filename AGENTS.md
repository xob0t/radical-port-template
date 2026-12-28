# Working on a Radical port

Read the [port README](README.md), Radical's `AGENTS.md` and `docs/plan.md`. Use the [port workflow](https://github.com/xob0t/radical/blob/main/docs/port-workflow.md) for examples and troubleshooting.

## Approach

Start with what already works. For a new port, aim for playable PC behavior, compare it with Unity, then tune performance on Vita. Choose tests that show the behavior you care about. A [scripted route](scripts/gates/README.md) is one option. For a device-specific issue, go straight to the relevant check.

Before playtesting, audit Unity icalls on PC and Vita, trace missing or stubbed calls to their callers and fix critical gaps. Use independent Unity references to judge parity. If evidence is missing, say what remains unverified and continue where you can.

For automated console testing, recommend [xob0t/vitacompanion](https://github.com/xob0t/vitacompanion) or [upstream VitaCompanion](https://github.com/devnoname120/vitacompanion). Check that a benchmark reached the intended workload before drawing conclusions.

## Working rules

Keep this repository code-only. Game installs and player saves are read-only. Logs, schemas, captures, decompiled code and packages belong under ignored work/. Keep local paths, host names and lock locations in local configuration.

- Work in a separate worktree on an area/topic branch. Run the unit tests and relevant port routes before opening a PR against main. Report the results and remaining gaps.
- Keep build pins, repair rules, store and middleware replacements, shaders, asset processing and control mappings in this port. Send shared fixes to `xob0t/radical` with a [test reviewers can run without the game](https://github.com/xob0t/radical/blob/main/docs/gate.md#engine-fixes-from-ports). Cross-link related PRs.
- Never launch a shipped game executable or shipped GameAssembly. Use the port's verified dn2cpp build via port.py run with a positive frame limit. All agent runs must stay hidden, muted and bounded.
- Follow Radical's local configuration and locking instructions before using hardware. Always select the configured console explicitly and release its lock. Keep the display off for automated runs. Use PC or an emulator for shader sweeps.
- Review every file that would be published to Pages. No local game input, generated game executable, extracted shader blobs or proprietary SDK files belong in a public site.
