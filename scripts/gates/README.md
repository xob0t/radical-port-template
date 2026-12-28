# Prove the first playable action

Pick an action you can observe in the game, such as dismissing the title screen and moving the player. Record the expected scene, screen or state before running. Use the same clean sandbox, game build, frame budget and fixed timestep for both runs.

## Create two input files

Save this example as `scripts/gates/first-action.txt`. Replace the pad name, button, axis and frames with values measured for this port. The example connects the pad before startup, presses and releases a button, then moves and releases a stick.

```text
frame -1 connect joystick1 "PS Vita"
frame 180 button joystick1 0 down
frame 185 button joystick1 0 up
frame 360 axis joystick1 0 1.0
frame 420 axis joystick1 0 0.0
```

Make `scripts/gates/control.txt` from the same file by removing only the button down and up lines. Keeping the axis events in both runs tests whether the button actually allowed the player to enter gameplay. For a movement test, keep the button events and omit the stick movement instead.

## Run and check

From the port root, set `GAME_ROOT` and build the verified offline package first. Run these commands separately. Archive `work/run/` under a distinct ignored directory after each run and reset the test sandbox to the same starting state before the next run.

```sh
python -I port.py run --frames 900 --route scripts/gates/control.txt
python -I port.py run --frames 900 --route scripts/gates/first-action.txt
```

Check `radical.log` and `icall-report.txt`. Use `RADICAL_RENDER_SHOT=170,350,450` for matching before and after frames, or emit a port trace when the game enters the target state. If the control also passes, check for autoplay, a saved checkpoint or a shortcut. If neither reaches the target, inspect startup timing, the pad map and the first unhandled call.

Commit the adapted route and its assertion in the port. Keep logs, captures and saves under `work/`. For example, a port that emits `PORT_TRACE scene=arena` can register `"traces": ["PORT_TRACE "]` on the game and `"expect": ["scene=arena"]` on the action route. Check the control separately for the absence of that marker. Use a port test for ordered events or changing values.

## Compare with Unity

Keep an independent Unity reference for each case. Record the build, starting save fixture, pad identity, input timing and the observed event used to align the runs. Compare the menu state, number of confirmation events and resulting movement at that point. Keep raw captures in `work/` and commit the comparison logic with the route. A matching pair of Radical runs alone establishes repeatability.

See the [input grammar](https://github.com/xob0t/radical/blob/main/runtime/input/script.cpp), [run harness](https://github.com/xob0t/radical/blob/main/docs/run-harness.md) and [gate registration](https://github.com/xob0t/radical/blob/main/docs/gate.md).
