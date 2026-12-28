# Start a Radical port

[Create a repository from this template](https://github.com/xob0t/radical-port-template/generate) for one game. This is a code-only starting point for [Radical](https://github.com/xob0t/radical), a Unity-compatible runtime for PC and PS Vita. No game or proprietary SDK files are included.

## Start with a coding agent

After creating your repository, set `GAME_ROOT` to the installed game folder and point the agent at the port checkout. Give it the build label and one action you want to see. Adapt this prompt to your game.

> Follow AGENTS.md and Radical's port workflow. Use my installed build to get from the title screen into gameplay on PC. Prove that the first controller press works by comparing a scripted run with a control. Compare the result with an independent Unity reference before tuning Vita performance. Report the last verified action, the first failure and how to reproduce it. Keep all game files local.

## First checkout

Use Python 3.11 or newer. Check out Radical beside this repository or set `RADICAL_ROOT`. Keep a clean installed copy outside the repo. Use `GAME_ROOT` for that folder or pass `--game` to commands that need the install.

```sh
python -I -m unittest discover -s tests -v
python -I port.py init --game "<install>" --name example --version "build 1"
python -I port.py check
python -I port.py web
```

The initializer recognizes direct Mono and IL2CPP. It writes relative paths and SHA-256 pins for the managed DLLs or the game binary and metadata. Use `--data Example_Data` if the install has multiple data folders. Review the assembly list, which starts with `Assembly-CSharp`. Add any other identity pins needed for the game. The initializer refuses to replace an existing pack.

The browser checker is now in `work/web-site/`. Serve the directory over localhost or HTTPS. Choose a new output path under `work/` with `--out` when restaging. The checker uses the game pack's build identities and reads files locally.

## Bring up the game

Follow the [Radical port workflow](https://github.com/xob0t/radical/blob/main/docs/port-workflow.md) for the checks at each milestone. [AGENTS.md](AGENTS.md) gives coding agents the same sequence and explains what to record at handoff.

1. Read Radical's [plan](https://github.com/xob0t/radical/blob/main/docs/plan.md), [build instructions](https://github.com/xob0t/radical/blob/main/docs/build.md) and [game pack reference](https://github.com/xob0t/radical/blob/main/docs/game-pack.md). Build the engine. Set `MONO_CECIL` to the required Mono.Cecil assembly. IL2CPP also needs `REWIND_EXE` and `REWIND_SIGNATURES`.
2. Declare the game's offline passes, middleware replacements, shader sources and assembly rules in `recovered/game-pack.json`. Disable store integration in the port before launching. Never run the shipped executable or shipped GameAssembly to test a port.
3. Run `python -I port.py build --unity <unity-version>`. Add `--2d` for ports without Physics3D and navigation. The command builds a Windows x64 dn2cpp package, generates schemas and audits icalls. Rerun the audit with `python -I port.py audit` and the same 2D setting. Trace missing and stubbed calls and fix critical gaps before playtesting.
4. Once the offline package is ready, use `python -I port.py run --frames 120` for a hidden, muted check. Add `--route scripts/gates/<route>` for repeatable input. Logs and generated data stay under `work/`.
5. Set up a Unity oracle using trusted captures or a Unity development project. Match the same PC routes against Unity before starting Vita optimization. Track missing references separately from passing cases.
6. Add the Vita settings, title ID and asset staging required by the game. Configure the [local build host](https://github.com/xob0t/radical/blob/main/docs/local-config.md), then use `python -I port.py vita`. Read [Vita packaging](https://github.com/xob0t/radical/blob/main/docs/vita-game.md) and [console locking](https://github.com/xob0t/radical/blob/main/docs/vita-console.md) before using hardware.

## Publish a browser site

The workflow tests both initializers on synthetic inputs. With a committed game pack it also stages the install checker. Enable GitHub Pages with GitHub Actions as its source, then manually run the workflow on main with **publish** selected. The workflow never publishes on a pull request.

### Build VPKs in the browser

Radical provides the UI, Python worker, .NET loader, ARM compiler workers and streaming VPK writer. IL2CPP ports also need a custom Rewind adapter.

For a direct-Mono port, adapt `web/builder.py` to select the game files and set `packageName` in `web/config.json`. Prepare your port's .NET WASM translator, public toolchain and package metadata as a [format-3 browser base](https://github.com/xob0t/radical/blob/39d565b73c4926214609054ab33e5aea2dd03644/docs/web-builder.md). Install UnityPy and tpk-ar in the staging environment. If the base is in `work/public-base`, stage the site with the following command.

```sh
python -I port.py web --base work/public-base --out work/release-site
```

Test the staged site with your local install. Before publishing, update the workflow to prepare the base and pass `--base` when staging the site.

Pin the engine checkout and reusable Pages workflow to the same tested Radical commit. Keep private setup, game files, recovered sources, binaries and captures out of Git and Pages. Replace this README with the supported builds, controls, installation steps and verification results for your game.
