.. _final-report:

====================================================
Final Report
====================================================

.. admonition:: The Situation
   :class: story

   Your robotaxi drove its GP4 route with no safety driver. Your team chose
   nothing about that route, but you tuned the car on it for two weeks.

   Before the car carries a passenger, a test team sets up three situations
   your car has never driven:

   1. **A junction with traffic lights,** where another car runs its red
      light across your turn and two people cross the road you turn into.
   2. **A person who steps off the curb** in front of your car, away from
      any junction.
   3. **Heavy rain and fog** for a whole route.

   The test team does not want a pass rate. It wants to know what your car
   did in each situation, how close each one came to going wrong, and where
   your pipeline stops working.

.. card:: Final Report: At a Glance
   :class-card: sd-shadow-sm

   .. list-table::
      :widths: 30 70
      :class: compact-table

      * - **Due**
        - **Thursday, December 17** (Week 15, no class)
      * - **Weight**
        - 15% of the final project grade, 12.0% of the course grade
      * - **Builds on**
        - Your GP4 pipeline; L1 (how an automated vehicle is tested); the
          :doc:`Simulation reading </preread/simulation>` (the test pyramid)
      * - **Scenario files**
        - `final_report <https://github.com/rubixcubic/enpm818z-fall-2026-carla-ros/tree/main/final_report>`__
          in the course repository
      * - **Team Size**
        - Your GP4 team
      * - **Submission**
        - Canvas + the ``final`` branch of your team's repository


.. admonition:: AI Disclosure (required)
   :class: warning

   You may use AI tools on your code, as in GP4. You must say so in your
   ``README.md``: name the tool and describe how you used it, in two or
   three sentences per team member. Disclosure carries no penalty.
   **Undisclosed use is a violation of the Code of Academic Integrity.**

   **Your team writes the report.** Using AI to write it is not permitted
   (:doc:`Final Project </assignments/index>`, Academic Integrity). Any
   member may be asked to explain any number, any figure and any sentence
   of it.

   Read :ref:`ai-disclosure` for the full rules.


Overview
--------

You run your own pipeline, the one you built from GP1 to GP4, on three
scenarios, score every run, and write a report of 8 to 10 pages.

.. list-table::
   :widths: 6 40 54
   :header-rows: 1
   :class: compact-table

   * - **Step**
     - **What you do**
     - **What it gives**
   * - 1
     - Run each scenario at least twice, and the rain route once more with
       no rain.
     - Seven bags and six scenario logs.
   * - 2
     - Score each run with ``evaluate_run.py`` (GP4's script) and
       ``scenario_report.py`` (new).
     - The numbers of your results table.
   * - 3
     - Take one failure, or your closest call, and trace it through your
       nodes.
     - The cause, and its kind: a system failure or an algorithm failure
       (both are defined in The Report, below).
   * - 4
     - Make one scenario harder until your car's result changes.
     - Your pipeline's :term:`Failure Boundary` on that scenario.
   * - 5
     - Write the report.
     - ``final_report.pdf``

**No points depend on whether your car passes a scenario.** A collision that
your report explains earns full credit. A table of zeros with no account of
how close the car came does not. The
:doc:`Simulation reading </preread/simulation>` asks for the same thing:
you "report where the system broke rather than a pass rate".

.. note::

   **You may improve your pipeline** after you submit GP4. The report then
   says what you changed since your ``gp4-final`` tag, and why. Two limits:

   - Do not write code that knows a scenario, such as a stop at the
     coordinates where the person crosses. Your pipeline must find the
     person with its own sensors.
   - Do not change the scenario files, except in step 4.

   **If your GP4 pipeline does not complete a route,** you may use the GP4
   reference implementation, released on Canvas after GP4 is due
   (Thursday, December 10). Say so on the report's first page.


Learning Objectives
-------------------

After the final report, you will be able to:

- Test a driving pipeline on situations it was not tuned for, and say how
  much its numbers move from one run to the next.
- Explain a failure from a recording: what each node published at that
  moment, and which one the failure starts in.
- Tell an **algorithm** failure (one node gave a wrong answer) from a
  **system** failure (every node did what it was built to do, and the car
  still did the wrong thing).
- Find a :term:`Failure Boundary`: the condition at which the pipeline stops
  working.
- State what a simulation result is evidence of, and what it is not.


The Three Scenarios
-------------------

All three run in Town01, on routes your car has not driven.
Each scenario is a route file plus a script, ``final_scenario.py``, that you
start beside your launch file. The script adds the cars, the people or the
weather.

.. list-table::
   :widths: 18 16 12 12 42
   :header-rows: 1
   :class: compact-table

   * - **Scenario**
     - **Route file**
     - **Spawn index**
     - **Duration**
     - **What the script adds**
   * - Urban intersection
     - ``intersection.yaml`` (170.6 m, 1 light)
     - 147
     - 150 s
     - A car that runs its red light across your left turn. Two people who
       cross the road you turn into.
   * - Pedestrian crossing
     - ``crossing.yaml`` (126.0 m, no light)
     - 74
     - 100 s
     - One person who steps off the right curb in front of your car and
       walks across.
   * - Adverse weather
     - ``rain.yaml`` (211.3 m, 2 lights)
     - 140
     - 150 s
     - Heavy rain and fog for the whole run.

.. note::

   The project page first announced a 4-way intersection. Town01 has none:
   each of its 12 junctions has three arms and traffic lights. The
   intersection scenario uses one of them.

The script never ticks the world and never changes the synchronous settings:
your ``sensor_manager`` keeps both. It does not touch your code or your
YAML. It writes a log of what it did, with the simulated time of each event.

.. dropdown:: Urban intersection
   :icon: goal
   :class-container: sd-border-primary

   Your car drives about 125 m on a straight road, stops at the light if it
   is red, and turns left.

   - **The red-light runner.** A car waits on the oncoming arm, about 28 m
     before the junction. The script releases it when two things are true:
     your light is green, and your car would reach the middle of the
     junction in 8 s or less at its present speed. The runner then drives
     straight through its red light, across your left turn. It does not
     brake for your car.
   - **The two people.** When your car would reach their crossing point in
     4 s or less, two people walk across the road you turn into, from your
     right to your left, at 1.2 m/s. The second one starts 1 s after the
     first.

   The runner uses the Traffic Manager that your ``sensor_manager`` creates
   for its traffic. So your YAML must hold the GP4 traffic
   (``traffic.vehicles: 40``). The script stops with a message when it finds
   fewer than 10 vehicles.

.. dropdown:: Pedestrian crossing
   :icon: goal
   :class-container: sd-border-primary

   A person stands on the right curb, 4 m from the center of your lane,
   away from any junction. Town01's map has no marked crosswalk.

   When your car would reach the crossing point in 4 s or less at its
   present speed, the person walks across at 1.2 m/s. For a car at
   7.5 m/s, that is 30 m before the crossing point (7.5 × 4). About 1.7 s
   later the person is in your lane, and a car that has not braked is then
   about 17 m away (30 − 7.5 × 1.7). The person stays in your lane for
   about 3 s.

.. dropdown:: Adverse weather
   :icon: goal
   :class-container: sd-border-primary

   The script sets CARLA's weather, reads it back and writes it to the log:
   cloudiness 100, precipitation 100, precipitation deposits 100,
   wetness 100, wind 100, fog density 40, fog distance 5, sun altitude
   20 degrees. Nothing else changes. The route crosses two junctions, each
   with a traffic light.

   **The baseline.** Rain means something only against the same route with
   no rain. So you also run ``rain.yaml`` once without the script. On our
   server, Town01's own weather is not clear. The script writes the weather
   to the log of every run, and the logs of our crossing and intersection
   runs, where it sets none, read cloudiness 60, precipitation 40,
   wetness 80, fog density 5. Your baseline is that weather.

   **Run the baseline first.** The rain stays on in the CARLA server until
   the world is loaded again. A baseline that follows a rain run may still
   be a rain run.


Running a Scenario
------------------

1. Get the scenario files:

   .. code-block:: bash

      cd ~/enpm818z_ws/src/enpm818z-fall-2026-carla-ros && git pull

2. Start the ``final`` branch from your GP4 submission:

   .. code-block:: bash

      cd ~/enpm818z_ws/src/GP1_TeamX && git checkout -b final gp4-final

3. Check your YAML: ``traffic.vehicles: 40`` and ``traffic.walkers: 80``, as
   in GP4. Use your own rig's YAML. The route file sets the start and the
   goal.

4. Run every command below from your package folder, the one with
   ``config/`` and ``routes/``, as in GP4's Task 5:

   .. code-block:: bash

      export COURSE=~/enpm818z_ws/src/enpm818z-fall-2026-carla-ros
      mkdir -p $HOME/final_data ../results/final

**Terminal 1** starts your pipeline. Replace ``<scenario>``, ``<N>`` (the
spawn index) and ``<D>`` (the duration) with the values of the table above:

.. code-block:: bash

   ros2 launch ads_pipeline gp4_launch.py config:=$PWD/config/carla_config.yaml \
       route_file:=$COURSE/final_report/routes/<scenario>.yaml spawn_index:=<N> \
       map_file:=$PWD/ads_pipeline/maps/Town01.xodr weights:=yolov8s.pt \
       duration:=<D> out:=$HOME/final_data/<scenario>_1

**Terminal 2** starts the scenario, once terminal 1 prints
``sensor_manager ready``. The script waits for your car, so a little early
is fine:

.. code-block:: bash

   python3 $COURSE/final_report/final_scenario.py --scenario <scenario> \
       --out $HOME/final_data/<scenario>_1.json

The script stops by itself when your car is gone. For the second run, use
``_2`` in both commands. For the rain baseline, run terminal 1 only, with
``out:=$HOME/final_data/rain_baseline``.

Use ``--port`` if your CARLA server is not on port 2000, and ``--tm-port``
if your YAML sets a ``traffic_manager_port`` other than 8000.

**Score the run:**

.. code-block:: bash

   python3 -m tools.evaluate_run --bag $HOME/final_data/<scenario>_1 \
       --out ../results/final/<scenario>_1_metrics.json
   python3 $COURSE/final_report/scenario_report.py \
       --bag $HOME/final_data/<scenario>_1 \
       --events $HOME/final_data/<scenario>_1.json \
       | tee ../results/final/<scenario>_1_report.txt
   cp $HOME/final_data/<scenario>_1.json ../results/final/

The rain baseline has no script log, so it has two commands:

.. code-block:: bash

   python3 -m tools.evaluate_run --bag $HOME/final_data/rain_baseline \
       --out ../results/final/rain_baseline_metrics.json
   python3 $COURSE/final_report/scenario_report.py \
       --bag $HOME/final_data/rain_baseline \
       | tee ../results/final/rain_baseline_report.txt

``evaluate_run.py`` is GP4's script, unchanged: route completion,
collisions, pedestrian hits, red-light violations, cross-track error. It
counts the scenario's people and cars like any others.

``scenario_report.py`` adds what the route metrics do not show:

- **For each person and car the script spawned:** the closest distance to
  your car (center to center), your car's speed at that moment, and your
  car's lowest speed while that person or car was within 15 m.
- **The tracked share:** of the cars and people in front of your car
  (within 40 m, inside a 110 degree view), the share that had one of your
  tracks within 2.5 m. It counts parked cars and people on the sidewalk
  too, so it is a low number in every run. Compare it between runs. Do not
  read it as a detection rate.
- **The times of the scripted events:** when each person was triggered,
  started to walk and reached the far side, and when the runner was
  released.

.. admonition:: Things that differ from run to run
   :class: tip

   - The traffic your ``sensor_manager`` spawns differs between runs, even
     with the same seed. So do the times of the lights.
   - A person starts to walk, and the runner starts to move, only while
     your car drives toward them. If your car stands still or never gets
     there, the log has no ``triggered`` or ``released`` line. A run with
     no such line did not test that event.
   - If one of your own cars or people stands where the script wants to put
     one of its own, the script moves its own along the road and logs how
     far. If it finds no place, it logs ``NOT spawned``: run again.


Our Reference Runs
------------------

We ran the GP4 reference solution on each scenario, with rig A, its EKF
pose, 40 vehicles and 80 people. Your numbers will differ. The table shows
what one working pipeline does, and how much its own numbers move.

.. list-table::
   :widths: 18 10 72
   :header-rows: 1
   :class: compact-table

   * - **Scenario**
     - **Runs**
     - **What happened**
   * - Pedestrian crossing
     - 4
     - The car stopped for the person in every run and arrived after 27.75
       to 29.65 s. Its closest distance to the person was 4.76 to 5.04 m.
       No collision, no pedestrian hit.
   * - Urban intersection
     - 4
     - The light was red when the car arrived in every run. **Three runs**
       arrived, after 66.60 to 66.65 s, with no collision, and the car
       stopped for both people. In two of them the runner passed 7.56 m and
       8.33 m away while the car drove at about 6.2 m/s. In the third, the
       car stopped and the runner passed 2.60 m from it. **In the fourth
       run** the car stopped inside the junction, partly in the runner's
       lane, and the runner drove into it: 1 collision, route completion
       0.799. The two cars stayed locked until the run ended, so the two
       people never started to walk.
   * - Adverse weather
     - 3, and 1 baseline
     - Rain did not change how the car drove: it arrived after 67.95 to
       68.00 s in rain and after 67.95 s in the baseline, with a mean
       cross-track error of 0.247 to 0.249 m against 0.248 m. The tracked
       share was 36.4%, 36.6% and 39.8% in rain, against 44.4% in the
       baseline. That is one baseline run, and the three rain runs alone
       differ by 3.4 points, so these runs do not show that rain cost the
       tracker anything.

Two things to take from these runs:

- **A working pipeline fails here.** The reference collided in 1 of 4
  intersection runs. Stopping is not always safe. In the two runs where the
  car kept driving, the runner passed about 8 m away. In the two runs where
  the car stopped, the runner passed 2.60 m away once and hit it once.
- **A zero needs a counter that can fire.** We ran the crossing once with a
  behavior configuration that ignores obstacles. That run counted 1
  pedestrian hit and 1 collision, with the car passing at 7.49 m/s. So the
  zeros in the crossing row mean the car stopped, not that the counter
  slept. Check your own zeros the same way: the log must show that the
  person walked.


Where It Breaks
---------------

In step 4 you make **one** scenario harder, one number at a time, until
your car's result changes: a stop becomes a hit, an arrival becomes a
timeout, a track is lost. The value at which that happens is your
pipeline's :term:`Failure Boundary` on that scenario.

The numbers are at the top of ``final_scenario.py``, in ``HEAVY_RAIN`` (the
weather) and in ``SCENARIOS`` (the people and the runner). Copy the script
into your repository, change one number in the copy, and run the copy in
terminal 2 instead of the given script:

.. code-block:: bash

   cp $COURSE/final_report/final_scenario.py \
       ../results/final/final_scenario_hard.py
   # edit one number in the copy, then, with terminal 1 running:
   python3 ../results/final/final_scenario_hard.py --scenario crossing \
       --out $HOME/final_data/crossing_tta3.json

Name each run after its value (``crossing_tta3`` for ``tta_s: 3.0``), in
``out:=`` of terminal 1 too, and score it with the same three commands as
any other run.

.. list-table::
   :widths: 20 22 58
   :header-rows: 1
   :class: compact-table

   * - **Scenario**
     - **Number**
     - **What a harder value does**
   * - Pedestrian crossing
     - ``tta_s`` (given: 4.0)
     - A lower value starts the person later. At 2.0, the person starts
       when a car at 7.5 m/s is 15 m away (7.5 × 2). Braking at 4.0 m/s²
       from 7.5 m/s takes 7.0 m (7.5² / (2 × 4.0)), so the car has 8 m, about
       1 s, to see the person and decide.
   * - Urban intersection
     - ``release_tta_s`` (given: 8.0)
     - A lower value releases the runner later, so it reaches the junction
       closer to the moment your car does.
   * - Adverse weather
     - ``fog_density`` (given: 40) or ``fog_distance`` (given: 5)
     - More fog, or fog that starts closer to the car. Change one of the
       two and leave the other as given.

Report the values you tried, the result of each run, and the last value
that worked next to the first one that did not. Run the first failing value
twice. We ran the reference at the given values only, so we have no
boundary to compare yours with.

If your car already fails at the given values, go the other way: make the
scenario **easier** until the car passes.


The Report
----------

``final_report.pdf``, 8 to 10 pages with figures and tables, in this order:

.. list-table::
   :widths: 26 12 62
   :header-rows: 1
   :class: compact-table

   * - **Section**
     - **Pages**
     - **What it holds**
   * - 1. Architecture
     - about 1
     - Your pipeline as it ran: the nodes, the topics between them, your
       rig. What you changed since ``gp4-final``, or that you changed
       nothing. Whether any part is a reference implementation.
   * - 2. Design decisions
     - 1 to 2
     - Three decisions that mattered in these scenarios. For each: what you
       chose, what you could have chosen, and the measurement that decided
       it.
   * - 3. Results
     - 2 to 3
     - One table with every run's metrics, from the JSON files. How much
       each number moved between your two runs of a scenario. For each
       scenario, what your car did at the scripted event, with the times
       from the log. Rain against the baseline.
   * - 4. Failure analysis
     - about 2
     - One failure traced through your nodes, and where it breaks (below).
   * - 5. What the numbers mean
     - about 1
     - Three statements about your own results (below).
   * - 6. Lessons learned
     - half
     - What you would build differently, and what you would test first
       next time.

**Section 4: the failure.** Pick one failure from your runs. If no run
failed, pick your closest call: the smallest distance to a person or a car
in your ``scenario_report`` files. Then:

1. Give the run and the simulated time.
2. Say what each node published at that moment: the detector's boxes, the
   fused objects, the tracks, the pose, the behavior state and its target
   speed, the command. Read them from the bag.
3. Name the node where the failure starts, and the cause.
4. Say which kind of failure it is. An **algorithm failure**: one node gave
   a wrong answer (the tracker had no track on a car 5 m away). A **system
   failure**: every node did what it was built to do, and the car still did
   the wrong thing (a car that brakes for a crossing car, as designed, and
   comes to rest in that car's lane).
5. Give the values of Where It Breaks, and what changed at the boundary.

**Section 5: what the numbers mean.**

1. **The test level.** Say which level of the :term:`Test Pyramid` your
   numbers come from, and name two things that level cannot show.
2. **What each metric rewards.** For every metric in your table, say what
   behavior would give the best value of it. A car that never leaves its
   spawn point has 0 collisions.
3. **What your results are evidence of.** Give the counts behind every
   rate: "2 of 2 runs", not "100%". Your results are about your pipeline in
   CARLA's Town01, in these runs. Writing them as a claim about driving is
   an error, and it is marked as one.


Suggested Schedule
------------------

.. list-table::
   :widths: 18 40 42
   :header-rows: 1
   :class: compact-table

   * - Days
     - Milestone
     - Done when
   * - by Dec 10
     - GP4 submitted; one scenario tried
     - The script's log shows a ``triggered`` line
   * - Dec 11 to 12
     - The seven runs, scored
     - ``results/final/`` holds every file of the checklist
   * - Dec 13 to 14
     - The failure, and where it breaks
     - You can name the node and the boundary value
   * - Dec 15 to 16
     - Writing
     - Every item of the checklist below is ticked
   * - Dec 17
     - **Slack**
     - Nothing scheduled


Submission
----------

.. important::

   **Submission Instructions**

   1. Push the ``final`` branch to your team's private repository.
   2. Keep the instructor, GitHub user ``rubixcubic``, as a collaborator.
   3. Tag the submission commit:
      ``git tag final-report && git push --tags``.
   4. Submit the repository link and ``final_report.pdf`` on Canvas by the
      deadline.
   5. Email your peer evaluation within 48 hours (see
      :ref:`peer-evaluation`).


Submission Checklist
--------------------

.. admonition:: Before Submitting: Check Every Item
   :class: tip

   - [ ] ``colcon build --packages-up-to ads_pipeline`` succeeds on the
     ``final`` branch.
   - [ ] ``results/final/`` holds, for each of the six scenario runs, the
     metrics JSON, the script's log and the ``scenario_report`` text.
   - [ ] ``results/final/`` holds the metrics JSON and the
     ``scenario_report`` text of the rain baseline.
   - [ ] The rain baseline ran before any rain run, or after a restart of
     the CARLA server.
   - [ ] Every crossing log has its ``triggered`` line, and every
     intersection log its ``released`` and ``triggered`` lines, or the
     report says why not.
   - [ ] ``results/final/final_scenario_hard.py`` is your changed copy.
     ``results/final/`` holds the same three files for each value you
     tried, and the first failing value has two runs.
   - [ ] If any part is a reference implementation, the report's first page
     says so.
   - [ ] Every number in the report's table is in a file of
     ``results/final/``.
   - [ ] The report has 8 to 10 pages and its six sections.
   - [ ] No bags committed.
   - [ ] AI use disclosed in ``README.md``, per member.
   - [ ] Commit tagged ``final-report`` and pushed; ``final_report.pdf`` on
     Canvas.
   - [ ] Peer evaluation emailed within 48 hours (see
     :ref:`peer-evaluation`).

Keep your bags until the grades are posted.


Grading Rubric
--------------

Total: **100 points**, scaled to 15% of the final project grade (12.0% of
the course grade).

.. list-table::
   :widths: 28 10 62
   :header-rows: 1
   :class: compact-table

   * - Component
     - Points
     - Criteria
   * - Runs and data
     - 20
     - **12** six scenario runs, each with its metrics, its log and its
       scenario report. **4** the rain baseline. **4** every number in the
       report's table matches a file.
   * - Results
     - 20
     - **9** for each scenario, what the car did at the scripted event,
       with times from the log. **6** how much the numbers moved between
       two runs. **5** rain against the baseline.
   * - Failure analysis
     - 25
     - **10** one failure, or the closest call, with its time and what each
       node published. **5** system or algorithm failure, with the reason.
       **10** where it breaks: the values tried, the runs, the boundary.
   * - What the numbers mean
     - 15
     - **5** the test level and two things it cannot show. **5** what each
       metric rewards. **5** counts behind every rate, and no claim beyond
       the runs.
   * - Architecture and design decisions
     - 15
     - **5** the pipeline as it ran, and what changed since ``gp4-final``.
       **10** three decisions, each with its alternative and its
       measurement.
   * - Lessons learned and form
     - 5
     - **3** lessons that follow from your own results. **2** 8 to 10
       pages, the six sections, the AI disclosure.

.. note::

   **Individual grade** = 60% team grade for the final report + 40% peer
   review score, as for every project (:ref:`peer-evaluation`).


Common Mistakes
---------------

.. danger::

   - **A pass rate with nothing behind it.** "6 of 6 runs arrived" earns
     little. How close did the car come, and at which value does it stop
     working?
   - **A zero from an event that never happened.** With no ``triggered``
     line in the log, the person never walked, and "0 pedestrian hits" says
     nothing about the crossing.
   - **A baseline run after a rain run.** The rain is still on in the
     server. Run the baseline first, or restart the server.
   - **No traffic in the YAML.** The intersection script needs your
     ``sensor_manager``'s Traffic Manager, and stops when it finds fewer
     than 10 vehicles.
   - **One run per scenario.** The traffic and the lights differ between
     runs. One run cannot show how much a number moves.
   - **Two numbers changed at once** in Where It Breaks. You then cannot
     tell which one moved the result.
   - **"Our car is safe in rain".** Your result is three runs in CARLA's
     Town01. Write that.
   - **Committing a bag.** GitHub refuses any file over 100 MB. Keep your
     bags in ``$HOME/final_data``.
