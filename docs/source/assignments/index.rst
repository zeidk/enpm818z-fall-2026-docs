====================================================
Final Project
====================================================

Overview
--------

The final project is the capstone experience of ENPM818Z, where you will
design, implement, and deploy a complete **automated driving system (ADS)**
pipeline in the CARLA simulator. Working in teams of 3 students, you will
build a system that perceives its environment, localizes itself, plans a
path, and controls a vehicle, from raw sensor data to autonomous
driving.

The project spans **12 weeks** through a sequence of progressive group
projects, each building on the previous one. By the last group project,
your team will have a working ADS. The final deliverable integrates and
evaluates the complete system on challenging, unseen scenarios.

.. note::

   Group projects were posted one at a time as the semester progressed.
   **GP1 to GP4 are posted.** GP5 is optional and not graded. See the
   syllabus for the full schedule and weights.


Project Weight
--------------

The final project accounts for **80% of your overall course grade**,
split between the group projects (**85%**) and the Final Report
(**15%**). The table below lists the group projects:

.. list-table::
   :header-rows: 1
   :widths: 40 12 13 12 23
   :class: compact-table

   * - Component
     - Points
     - % of GP Grade
     - Duration
     - Lectures
   * - GP1: Sensor Suite & Data Pipeline
     - 100
     - 15%
     - 3 weeks, due Sun, Oct 11
     - L1 and L2
   * - GP2: Perception (YOLO vs. RT-DETR)
     - 100
     - 40%
     - 2 weeks, due Thu, Oct 29
     - L2 to L5
   * - GP3: Fusion & Localization
     - 100
     - 25%
     - 18 days, due Fri, Nov 20
     - L2, L3, L5, L6
   * - GP4: Planning & Control
     - 100
     - 20%
     - 2 weeks of work, due Thu, Dec 10
     - L7, L8, L9, L10
   * - GP5: Vision-Language-Action Driving (optional)
     - not graded
     - none
     - no deadline
     - L9, L10 and L11

.. note::

   The Final Report is weighted separately at **15% of the final
   project grade**: see the :doc:`Final Report <final_report>` page.


Pipeline Progression
--------------------

Each group project extends the ROS 2 package from the previous one:

.. code-block:: text

   GP1: Sensors & Data         ->  CARLA sensor suite + ROS 2 package foundation
       |
   Perception                  ->  Object detection nodes + evaluation
       |
   Fusion & Localization       ->  Multi-sensor fusion + vehicle pose estimation
       |
   Planning & Control          ->  Path planner + controller + behavior logic
       |
   Final Report                ->  Evaluate on unseen scenarios + written report

.. important::

   After GP1, every project builds on your previous submission. You will
   extend the ``ads_pipeline`` ROS 2 package your team creates in GP1,
   not replace it.


Learning Objectives
-------------------

By completing the final project, you will be able to:

- Build a complete ROS 2 package for autonomous driving with sensors,
  perception, fusion, localization, planning, and control.
- Collect and label driving data from the CARLA simulator.
- Train and compare CNN-based (YOLO) and transformer-based (DETR) object
  detectors on custom data.
- Implement multi-sensor fusion combining camera, LiDAR, and RADAR data.
- Implement EKF-based localization fusing GNSS and IMU measurements.
- Design and implement motion planning (A*/RRT) and control (Pure
  Pursuit/PID) algorithms.
- Build a behavioral state machine for traffic rule compliance.
- Evaluate an ADS pipeline quantitatively (mAP, APE, route completion,
  collisions) and qualitatively (failure analysis).
- Document technical architecture and justify design decisions.


Team Formation
--------------

**Timeline**: Form teams in **Week 3**.

**Team Size**: 3 students per team.

**Process**:

1. Review the GP specifications below.
2. Form teams with complementary skills (perception/ML, controls,
   systems/ROS 2, documentation).
3. Submit team roster via Canvas.
4. Set up a shared Git repository for ``ads_pipeline``.

.. tip::

   Schedule a recurring weekly team meeting from Week 2 onward. Establish
   a communication channel (Slack, Discord, etc.) and divide responsibilities
   early.


Final Report (Weeks 12 to 15)
-----------------------------

**Weight:** 15% of the final project grade.

After GP4, your team runs its full pipeline on three **instructor-provided
scenarios** it did not see during development, and submits a final report.
It is due in Week 15 (Thursday, December 17). Week 15 has no class. The
scenario files, the commands, the report's sections and the rubric are on
the :doc:`Final Report <final_report>` page.

.. list-table::
   :widths: 30 70
   :header-rows: 1
   :class: compact-table

   * - Scenario
     - Description
   * - Urban intersection
     - Turn left at a junction with traffic lights, while another car runs
       its red light and two people cross.
   * - Pedestrian crossing
     - Detect and stop for a person who crosses the road away from any
       junction.
   * - Adverse weather
     - Complete a route in heavy rain and fog.

**Final Deliverables:**

1. **Integrated ADS pipeline:** all group-project nodes running end-to-end.
2. **Evaluation results:** quantitative metrics on all 3 scenarios.
3. **Written report (8 to 10 pages):** architecture, design decisions,
   results, failure analysis, lessons learned.
4. **Peer evaluation:** individual contribution assessment.

You may improve your pipeline after GP4. The report then says what you
changed, and why.


Academic Integrity
------------------

.. warning::

   **AI Usage Policy**

   AI tools (Copilot, ChatGPT, Claude, etc.) are **permitted** for coding
   assistance but must be documented. You must be able to explain any code
   you submit.

   **Permitted**:

   - Code assistance and debugging
   - Understanding concepts and algorithms
   - Generating boilerplate (launch files, package setup)

   **Prohibited**:

   - Using AI to write reports or answer quiz questions
   - Submitting AI-generated code you cannot explain
   - Sharing code between teams

   Violations will be treated as academic dishonesty.

**Peer Reviews**: Required for every GP. Your individual grade is
**60% team grade for the project + 40% peer review score**. The form, how to email it,
and how the score is computed are in :ref:`peer-evaluation`.


Support Resources
-----------------

- **Instructor office hours**: By appointment (email zeidk@umd.edu)
- **CARLA documentation**: https://carla.readthedocs.io/en/0.9.16/
- **ROS 2 documentation**: https://docs.ros.org/en/humble/ (or Jazzy)
- **Ultralytics YOLOv8**: https://docs.ultralytics.com/
- **Course GitHub**: Materials, starter code, and example scripts
- **Canvas discussions**: For clarification and troubleshooting


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   gp1
   gp2
   gp3
   gp4
   final_report
   gp5
