# Swarm arm planner

Three flocks of light points drift over a canal. Each flock steers one robot arm with a glowing ring. The page checks whether the arm can follow its flock, and a planner switch keeps the arms inside their limits.

A prototype by Pim Brueren. Illustrative model, not a real robot.

**Live page:** https://pimmmmmmm.github.io/swarm-arm-planner/

## What it does

- **Swarm:** three boid flocks (cohesion, alignment, separation) that follow slow orbits, with a pull between flocks. Tempo, cohesion, the pull between flocks and a seed are adjustable. The run is deterministic, 40 s at 30 frames per second, so you can scrub through it.
- **Arms:** three arms with three joints each (turn, shoulder, elbow), links of 3.8 m and 3.6 m, solved with closed-form inverse kinematics. The arm tip goes to the centre of its flock.
- **Checks, per frame and per arm:**
  - out of reach: the flock is further away than the arm can stretch
  - joint at its limit: turn within 75 degrees either way, shoulder -20 to 100, elbow 30 to 166
  - too fast for the joints: any joint faster than the speed limit
  - arms too close: two links closer than 0.45 m
- **Planner (on or off):** keeps each target next to its own arm and in order, inside the reach, clamps the joints to their limits and rate-limits them. The cost is that an arm lags behind its flock. The page reports the mean and worst lag and, with the planner on, how often the swarm asked for too much.
- **Sound:** three oscillators follow the arms. Pitch from tip height, volume from how tight a flock is, stereo from position.
- **Export:** copies the joint angles of all three arms as CSV, 30 rows per second, in degrees.

## Limits

The arms are a simplified model with assumed link lengths and limits, not any real robot. Joint angles come from analytic inverse kinematics for a three-joint arm and ignore payload, acceleration limits and the controller of a real arm. Swap in your own kinematics and limits to use it for real work.

## Build

`python3 build.py` stitches `src/page.tpl.html` and `src/three.min.js` (three.js r147) into the single file `index.html`.
