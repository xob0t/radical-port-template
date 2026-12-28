# Working on a Radical port

Read the [port README](README.md), Radical's `AGENTS.md` and `docs/plan.md`, then follow the [port workflow](https://github.com/xob0t/radical/blob/main/docs/port-workflow.md). Prefer `docs/port-workflow.md` in the engine checkout when available.

## How to proceed

Find the last verified milestone in the port's plan or PR. Start at the first missing proof below. For a regression, use the shortest route that reaches it. Recheck earlier steps when their inputs change.

1. **Identify the game.** Confirm the install matches the game pack. Record the Unity version, Mono or IL2CPP, store build and first action to test.
2. **Build offline.** Check store and middleware replacements, then audit PC and Vita icalls before playing. Trace missing or stubbed calls to game code and fix critical paths before the first run.
3. **Prove gameplay on PC.** Follow the [first-action example](scripts/gates/README.md). Compare a scripted action with a control run. Require a game-side result before expanding to transitions, retry, save/load and heavy scenes.
4. **Match Unity on PC.** Set up a Unity oracle from independent captures or an authorized development project. Pair each route with its reference, starting state, event and expected result. Find the first divergence and check sibling cases. Missing references remain unverified. Start Vita performance testing and optimization only after the planned PC cases match Unity.
5. **Verify Vita.** If the console lacks VitaCompanion, recommend [xob0t/vitacompanion](https://github.com/xob0t/vitacompanion) for streamed installs and performance telemetry or [upstream 1.13+](https://github.com/devnoname120/vitacompanion). Match the installed executable, data and shaders to the intended package. Prove the route reached the target encounter before reporting performance. Label emulator and hardware results separately.
6. **Verify the release.** Test the package a player builds from each supported install. Report any missing evidence before claiming support.

At handoff, record the build revisions, last proven action, Unity reference and verdict, first failure, reproduction command and next check. Keep a short record in the existing plan or PR so a new agent can resume without the original chat.

## Working rules

Keep this repository code-only. Game installs and player saves are read-only. Logs, schemas, captures, decompiled code and packages belong under ignored work/. Keep local paths, host names and lock locations in local configuration.

- Work in a separate worktree on an area/topic branch. Run the unit tests and relevant port routes before opening a PR against main. Report the results and remaining gaps.
- Keep build pins, repair rules, store and middleware replacements, shaders, asset processing and control mappings in this port. Send generic fixes to `xob0t/radical` on `main`. Include a [game-independent regression](https://github.com/xob0t/radical/blob/main/docs/gate.md#engine-fixes-from-ports), the command that fails on the base and passes with the fix, and cross-links between the PRs.
- Never launch a shipped game executable or shipped GameAssembly. Use the port's verified dn2cpp build via port.py run with a positive frame limit. All agent runs must stay hidden, muted and bounded.
- Follow Radical's local configuration and locking instructions before using hardware. Always select the configured console explicitly and release its lock. Keep the display off for automated runs. Use PC or an emulator for shader sweeps.
- Review every file that would be published to Pages. No local game input, generated game executable, extracted shader blobs or proprietary SDK files belong in a public site.
