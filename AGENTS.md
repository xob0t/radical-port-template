# Working on a Radical port

Read the README and the engine's AGENTS.md and docs/plan.md first. Keep this repository code-only. Game installs and player saves are read-only. Logs, schemas, captures, decompiled code and packages belong under ignored work/. Keep local paths, host names and lock locations in local configuration.

- Work in a separate worktree on an area/topic branch. Run the unit tests and relevant port routes before opening a PR against main. Report the results and remaining gaps.
- Keep build pins, repair rules, store and middleware replacements, shaders, asset processing and control mappings in this port. Put generic engine fixes in Radical and cross-reference the PRs.
- Before playtesting, audit every referenced Unity icall on PC and Vita. Trace missing or stubbed calls to game callers and fix critical gaps. Adapt the offline platform passes before launch.
- Never launch a shipped game executable or shipped GameAssembly. Use the port's verified dn2cpp build via port.py run with a positive frame limit. All agent runs must stay hidden, muted and bounded.
- Follow Radical's local configuration and locking instructions before using hardware. Always select the configured console explicitly and release its lock. Keep the display off for automated runs. Use PC or an emulator for shader sweeps.
- Review every file that would be published to Pages. No local game input, generated game executable, extracted shader blobs or proprietary SDK files belong in a public site.
