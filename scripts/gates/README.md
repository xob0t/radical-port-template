# Gameplay routes

Keep useful input scripts here. Choose an action with an observable result, such as entering a level or moving the player.

## Controller example

This example connects a pad before startup, presses a button and moves the stick. Adjust the mapping and timing to suit the game.

```text
frame -1 connect joystick1 "PS Vita"
frame 180 button joystick1 0 down
frame 185 button joystick1 0 up
frame 360 axis joystick1 0 1.0
frame 420 axis joystick1 0 0.0
```

If you save it as `scripts/gates/first-action.txt`, you can replay it with the template's offline build.

```sh
python -I port.py run --frames 900 --route scripts/gates/first-action.txt
```

Check what changed in the game. If the menu might have dismissed itself, try the same route without the button press. A screenshot or a trace of the new scene can help distinguish the two runs.

For a recurring regression, consider adding a gate assertion. A port that emits `PORT_TRACE scene=arena` can use `"traces": ["PORT_TRACE "]` on the game and `"expect": ["scene=arena"]` on the route.

See the [input grammar](https://github.com/xob0t/radical/blob/main/runtime/input/script.cpp), [run harness](https://github.com/xob0t/radical/blob/main/docs/run-harness.md) and [gate registration](https://github.com/xob0t/radical/blob/main/docs/gate.md).
