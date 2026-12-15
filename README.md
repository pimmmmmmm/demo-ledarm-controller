# Swarm arm planner

Five flocks of light points drift over a canal. Each flock steers one robot arm with a glowing ring. The page checks whether the arm can follow its flock, and a planner switch keeps the arms inside their limits.

A prototype by Pim Brueren. Illustrative model, not a real robot.

**Live page:** https://pimmmmmmm.github.io/demo-ledarm-controller/

## What it does

- **Swarm:** five boid flocks (cohesion, alignment, separation), each led along its own random path (three sine waves per axis with random speeds and phases), with a pull between neighbouring flocks. Tempo, cohesion, the pull between flocks, how far they move front to back and a seed are adjustable. The run is deterministic, 40 s at 30 frames per second, so you can scrub through it.
- **Arms:** five arms with the proportions of the Universal Robots UR10e (6 joints, 1.3 m reach; upper arm 0.6127 m, forearm 0.57155 m, shoulder height 0.1807 m, joint speeds 120, 120 and 180 degrees per second), drawn 5.8 times larger so they fit the canal. All six joints are solved in closed form: base turn, shoulder and elbow place wrist 1, and wrist 1 and 2 point the ring. The ring tip goes to the centre of its flock and the ring faces forward, leaning into the flock's smoothed direction of travel. Wrist 3 only turns the ring slowly about its own axis (a white tab shows it); it is not driven by the swarm.
- **Checks, per frame and per arm:**
  - out of reach: the flock is further away than the arm can stretch
  - joint at its limit: working range chosen for this set-up (turn within 75 degrees either way, shoulder -20 to 100, elbow 30 to 166), to keep the arm off the quay and the water; the real arm turns 360 degrees each way
  - too fast for the joints: any joint faster than its speed limit, set as a percentage of the UR10e's
  - arms too close: two arms (shoulder to ring) closer than 0.6 m
  - wrist singularity: wrist 2 within 10 degrees of straight up the axis of wrist 1 (past 80 degrees), where wrist 1 and wrist 3 line up; the planner keeps wrist 2 inside 75 degrees
- **Planner (on or off):** keeps each target next to its own arm and in order, inside the reach, clamps the joints to their limits and rate-limits them. The cost is that an arm lags behind its flock. The page reports the mean and worst lag and, with the planner on, how often the swarm asked for too much.
- **LEDs:** each ring has 28 LEDs. Their brightness follows how fast the flock moves and how tight it is, stretched over the whole run so each ring goes from nearly dark to blazing, and a chase runs round the ring, faster when the flock is faster. Wrist 3 turns the LEDs about the ring. When the arm has an error the LEDs blink in the colour of that error.
- **Sound:** five oscillators follow the arms. Pitch from tip height, volume from how tight a flock is, stereo from position.
- **Export:** copies the joint angles of all five arms as CSV, 30 rows per second, in degrees.

## Limits

The arms borrow the proportions and joint speeds of a UR10e but are a simplified model, not that robot. Joint angles come from closed-form inverse kinematics for a six-joint arm and ignore payload, acceleration limits and the controller of a real arm. Swap in your own kinematics and limits to use it for real work.

## Build

`python3 build.py` stitches `src/page.tpl.html` and `src/three.min.js` (three.js r147) into the single file `index.html`.

## Views

Overview (orbit), from the quay (eye height 1.7 m on the quay) and from a boat on the water, over a night canal with houses on both banks, quay lamps and reflections of the lights.
