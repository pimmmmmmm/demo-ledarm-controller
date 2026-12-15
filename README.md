# Swarm arm planner

Three flocks of light points drift over a canal. Each flock steers one robot arm with a glowing ring. The page checks whether the arm can follow its flock, and a planner switch keeps the arms inside their limits.

A prototype by Pim Brueren. Illustrative model, not a real robot.

**Live page:** https://pimmmmmmm.github.io/swarm-arm-planner/

## What it does

- **Swarm:** three boid flocks (cohesion, alignment, separation) that follow slow orbits, with a pull between flocks. Tempo, cohesion, the pull between flocks and a seed are adjustable. The run is deterministic, 40 s at 30 frames per second, so you can scrub through it.
- **Arms:** three arms with the proportions of the Universal Robots UR10e (6 joints, 1.3 m reach; upper arm 0.6127 m, forearm 0.57155 m, shoulder height 0.1807 m, joint speeds 120, 120 and 180 degrees per second), drawn 5.8 times larger so they fit the canal. Turn, shoulder and elbow are solved with closed-form inverse kinematics; the wrist is held straight. The arm tip goes to the centre of its flock.
- **Checks, per frame and per arm:**
  - out of reach: the flock is further away than the arm can stretch
  - joint at its limit: working range chosen for this set-up (turn within 75 degrees either way, shoulder -20 to 100, elbow 30 to 166), to keep the arm off the quay and the water; the real arm turns 360 degrees each way
  - too fast for the joints: any joint faster than its speed limit, set as a percentage of the UR10e's
  - arms too close: two links closer than 0.6 m
- **Planner (on or off):** keeps each target next to its own arm and in order, inside the reach, clamps the joints to their limits and rate-limits them. The cost is that an arm lags behind its flock. The page reports the mean and worst lag and, with the planner on, how often the swarm asked for too much.
- **Sound:** three oscillators follow the arms. Pitch from tip height, volume from how tight a flock is, stereo from position.
- **Export:** copies the joint angles of all three arms as CSV, 30 rows per second, in degrees.

## Limits

The arms borrow the proportions and joint speeds of a UR10e but are a simplified model, not that robot. Joint angles come from analytic inverse kinematics for a three-joint arm and ignore payload, acceleration limits and the controller of a real arm. Swap in your own kinematics and limits to use it for real work.

## Build

`python3 build.py` stitches `src/page.tpl.html` and `src/three.min.js` (three.js r147) into the single file `index.html`.
