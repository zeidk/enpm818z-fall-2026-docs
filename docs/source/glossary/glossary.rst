====================================================
Glossary
====================================================

This glossary covers the key terms of ENPM818Z, grouped by the lecture that
introduces them and sorted A to Z within each lecture. Click a lecture in the
right panel to jump to its terms, or a letter below the search box to see the
terms that start with it. A term that a later lecture uses again is listed at
the end of that lecture's section.

.. only:: html

   .. raw:: html

      <div id="glossary-search-wrap" style="margin: 1.2em 0 0.6em 0;">
        <input
          id="glossary-search"
          type="search"
          placeholder="Filter terms..."
          autocomplete="off"
          spellcheck="false"
          style="
            width: 100%;
            max-width: 480px;
            padding: 0.45em 0.75em;
            font-size: 1em;
            border: 1px solid #ccc;
            border-radius: 4px;
            box-sizing: border-box;
          "
        />
        <span
          id="glossary-search-count"
          style="margin-left: 0.8em; font-size: 0.88em; color: #666;"
        ></span>
      </div>
      <div id="glossary-letters" aria-label="Show the terms that start with a letter"
           style="display: flex; flex-wrap: wrap; gap: 0.3em; margin: 0 0 1.4em 0;"></div>

      <style>
        #glossary-letters button {
          min-width: 2em;
          padding: 0.15em 0.45em;
          font: inherit;
          font-size: 0.95em;
          color: var(--pst-color-primary, #2f6fb5);
          background: transparent;
          border: 1px solid var(--pst-color-border, #ccc);
          border-radius: 4px;
          cursor: pointer;
        }
        #glossary-letters button.active {
          color: var(--pst-color-background, #fff);
          background: var(--pst-color-primary, #2f6fb5);
          border-color: var(--pst-color-primary, #2f6fb5);
        }
      </style>

      <script>
      (function () {
        /* The search box filters by text; a letter button shows the terms
           that start with that letter, across all lectures. Both apply
           together. A lecture section with no matching term is hidden. */
        function initGlossarySearch() {
          var input   = document.getElementById('glossary-search');
          var count   = document.getElementById('glossary-search-count');
          var letters = document.getElementById('glossary-letters');
          if (!input) return;
          var letter = '';

          function firstLetter(dt) {
            var m = dt.textContent.trim().match(/[a-z]/i);
            return m ? m[0].toUpperCase() : '';
          }

          /* One button per letter that starts a term, plus "All". */
          var present = {};
          document.querySelectorAll('dl.glossary dt').forEach(function (dt) {
            var c = firstLetter(dt);
            if (c) present[c] = true;
          });
          function addButton(label, value) {
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.textContent = label;
            btn.dataset.letter = value;
            if (value === '') btn.classList.add('active');
            btn.addEventListener('click', function () {
              letter = value;
              letters.querySelectorAll('button').forEach(function (b) {
                b.classList.toggle('active', b.dataset.letter === letter);
              });
              run();
            });
            letters.appendChild(btn);
          }
          addButton('All', '');
          Object.keys(present).sort().forEach(function (c) { addButton(c, c); });

          function run() {
            var query = input.value.trim().toLowerCase();
            var filtering = query !== '' || letter !== '';
            var visible = 0;

            document.querySelectorAll('dl.glossary dt').forEach(function (dt) {
              var match = (!query || dt.textContent.toLowerCase().indexOf(query) !== -1)
                       && (!letter || firstLetter(dt) === letter);
              dt.style.display = match ? '' : 'none';
              var node = dt.nextElementSibling;
              while (node && node.tagName === 'DD') {
                node.style.display = match ? '' : 'none';
                node = node.nextElementSibling;
              }
              if (match) visible++;
            });

            /* Each lecture section: hide it when nothing in it matches, and
               hide its "Also used here" line while a filter is on. */
            document.querySelectorAll('section > h2').forEach(function (h2) {
              var section = h2.parentElement;
              var dts = section.querySelectorAll('dl.glossary dt');
              var any = Array.prototype.some.call(dts, function (dt) {
                return dt.style.display !== 'none';
              });
              section.style.display = (!filtering || any) ? '' : 'none';
              section.querySelectorAll('dl.glossary').forEach(function (dl) {
                dl.style.display = (!filtering || any) ? '' : 'none';
              });
              section.querySelectorAll('p.glossary-also').forEach(function (p) {
                p.style.display = filtering ? 'none' : '';
              });
            });

            count.textContent = filtering
              ? (visible === 1 ? '1 term found' : visible + ' terms found')
              : '';
          }

          input.addEventListener('input', run);
          input.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') { input.value = ''; run(); input.blur(); }
          });
        }

        if (document.readyState === 'loading') {
          document.addEventListener('DOMContentLoaded', initGlossarySearch);
        } else {
          initGlossarySearch();
        }
      })();
      </script>

----


.. _g-l1:

L1: Course Introduction & AV Landscape
======================================

.. glossary::

   ADAS
      Advanced Driver Assistance Systems. Systems that do part of the
      DDT while the human monitors continuously and stays the fallback,
      always and immediately. SAE Levels 1 and 2. Examples: adaptive
      cruise, lane keeping, hands-off highway. Capability does not
      decide it: a very capable system that still needs an attentive
      driver is an ADAS. :doc:`L1 </lectures/lecture1/l1_lecture>`

   ADS
      Automated Driving System. A system that performs all of the DDT
      within its ODD. The system, not the human, monitors the road. It
      covers SAE Levels 3, 4 and 5. The levels differ in who handles
      the fallback: at Level 3 the human, on request; at Levels 4 and 5
      the system itself. Not to be confused with UMD's Accessibility
      and Disability Service, which shares the abbreviation.
      :doc:`L1 </lectures/lecture1/l1_lecture>`

   AEB
      Automatic Emergency Braking. A momentary intervention that applies the
      brakes to avoid or mitigate a collision. Despite taking control of the
      vehicle it is classified as **SAE Level 0**, because the human never
      stops performing the DDT. :doc:`L1 </lectures/lecture1/l1_lecture>`

   ASIL
      Automotive Safety Integrity Level. Defined by ISO 26262 to classify
      the severity of safety risks. Ranges from ASIL A (lowest) to ASIL D
      (highest), determining the rigor of development and testing required. :doc:`L1 </lectures/lecture1/l1_lecture>` · L13

   Automated Driving Feature
      SAE J3016's name for Levels 3 to 5. The system performs the
      entire DDT within its ODD. The three levels differ in who handles
      the DDT fallback: the human on request at Level 3, the system
      itself at Levels 4 and 5. Contrast Driver Support Feature.
      :doc:`L1 </lectures/lecture1/l1_index>`

   Concept-to-Road Pipeline
      The seven stages an ADS goes through to reach a public road:
      Framework, Specify, Build, Validate, Argue, Approve, and Operate
      and monitor. It is not a release. It is a negotiation between a
      developer, standards bodies and a regulator. Stage 4 takes almost
      all the calendar time, and the vehicle runs at Level 2 the whole
      way through it. Every software update in Stage 7 changes the
      system that the approval in Stage 6 was granted for.
      :doc:`L1 </lectures/lecture1/l1_index>`

   Conspicuity
      The DDT subtask of making the vehicle's presence and intent visible to
      other road users: lights, indicators, horn, gestures. A genuine gap in
      the field, and not covered in this course: a vehicle that cannot
      signal its intent to a human is hard to share a road with. :doc:`L1 </lectures/lecture1/l1_lecture>`

   DDT
      Dynamic Driving Task. All real-time operational and tactical functions
      required to operate a vehicle in on-road traffic. SAE J3016 splits it
      into six subtasks: lateral control, longitudinal control, :term:`OEDR`
      detection, OEDR response, maneuver planning and :term:`Conspicuity`.
      Excludes strategic functions such as trip scheduling, destination
      choice and route selection, so a vehicle with a flawless route
      planner and nothing else is not automated at all. :doc:`L1 </lectures/lecture1/l1_lecture>`

   DDT Fallback
      The response required when a :term:`Driving Automation Feature` can no
      longer perform the :term:`DDT`. Triggered either by a **system failure**
      or by the vehicle **reaching the edge of its ODD**. Only the first is a
      fault, and the second is more common in service. At
      Level 3 it is performed by the human :term:`Fallback-Ready User` on
      request; at Levels 4 and 5 the system performs it itself. :doc:`L1 </lectures/lecture1/l1_lecture>`

   Disengagement
      Any moment during testing at which the automated system stops driving
      and a human takes over, either because the system requested it or
      because the safety driver judged intervention necessary. *Miles per
      disengagement* is test miles divided by the number of such events.
      Widely quoted as a safety comparison and largely useless for it: the
      definition is subjective, the data is self-reported, nothing is
      normalized for driving difficulty, and companies stop reporting once
      the safety driver is removed. :doc:`L1 </lectures/lecture1/l1_lecture>`

   Driver Support Feature
      SAE J3016's name for Levels 0 to 2. In all three, the human is
      driving, whatever the system is doing: the human performs or
      supervises the DDT. Capability varies a great deal across these
      levels, and the level does not move. Contrast Automated Driving
      Feature. :doc:`L1 </lectures/lecture1/l1_index>`

   Driving Automation Feature
      The unit that SAE J3016 actually classifies. A level applies to a
      **feature**, not to a vehicle. A single vehicle may offer several
      features at different levels; the level that applies at any moment is
      whichever feature is engaged. "This is a Level 2 car" is therefore a
      category error. :doc:`L1 </lectures/lecture1/l1_lecture>`

   Fallback-Ready User
      The human occupant of a Level 3 vehicle who is not driving but must
      remain receptive to a request to intervene and be able to resume the
      :term:`DDT` within seconds. The role exists only at Level 3, and the
      few-seconds reacquisition of situational awareness it demands is a
      human-factors problem rather than a software one. :doc:`L1 </lectures/lecture1/l1_lecture>`

   Functional Safety
      The scope of ISO 26262: hazards from things that break. A sensor
      fails, a chip flips a bit, code crashes. ISO 26262 ranks each
      hazard with an ASIL so the riskiest ones get the most
      engineering. Contrast SOTIF, where nothing breaks.
      :doc:`L1 </lectures/lecture1/l1_index>`

   Geofence
      A boundary in the physical world, encoded in software, outside which a
      :term:`Driving Automation Feature` will not operate. One common way of
      expressing the geographic component of an :term:`ODD`. :doc:`L1 </lectures/lecture1/l1_lecture>`

   HARA
      Hazard Analysis and Risk Assessment. An ISO 26262 process for
      systematically identifying potential hazards, assessing their
      severity, exposure, and controllability, and assigning ASIL levels. :doc:`L1 </lectures/lecture1/l1_index>` ·
      L13

   ISO 21448 (SOTIF)
      Safety of the Intended Functionality. Addresses safety hazards that
      occur without a system failure (e.g., sensor limitations). A
      critical complement to ISO 26262. :doc:`L1 </lectures/lecture1/l1_lecture>` · L13

   ISO 26262
      International standard for functional safety of road vehicle
      electrical and electronic systems. Defines ASIL levels to classify
      risk severity. :doc:`L1 </lectures/lecture1/l1_lecture>` · L13

   ISO/SAE 21434
      The automotive cybersecurity standard: things an attacker does
      on purpose. Its analysis, TARA, asks what an attacker could do
      and produces security goals in Stage 2 of the concept-to-road
      pipeline. Covered in the cybersecurity pre-read before L13.
      :doc:`L1 </lectures/lecture1/l1_index>`

   Lateral Control
      The DDT subtask of steering: holding a lane, and turning. Covered
      in L10. :doc:`L1 </lectures/lecture1/l1_index>`

   Long-Tail Scenarios
      Rare but safety-critical driving events (e.g., a mattress on the
      highway, a child running into the road) that are underrepresented
      in training data. The primary data challenge in AV development. :doc:`L1 </lectures/lecture1/l1_index>` ·
      :doc:`L4 </lectures/lecture4/l4_index>` · L12 · L13

   Longitudinal Control
      The DDT subtask of acceleration and braking: speed and gap
      keeping. Covered in L10. :doc:`L1 </lectures/lecture1/l1_index>`

   Maneuver Planning
      The DDT subtask of deciding what to do next: change lane, wait,
      turn, overtake. Covered in L7 to L9.
      :doc:`L1 </lectures/lecture1/l1_index>`

   MRC
      Minimal Risk Condition. The stable, low-risk state a vehicle reaches
      when a trip cannot be completed: the *where you end up* that follows
      the :term:`DDT Fallback`'s *who takes over*. Note that it is **not**
      triggered only by failures: leaving the ODD reaches it too.

      **An MRC is a design artifact.** Somebody decided in advance what
      "safe" means and validated it against a list of situations they thought
      of; if reality is not on the list, the vehicle still follows the list.
      Every candidate hides an assumption: stopping in place assumes traffic
      behind can react, pulling over assumes a shoulder exists and that
      nothing is trapped underneath. :doc:`L1 </lectures/lecture1/l1_lecture>` · L13

   ODD
      Operational Design Domain. The specific set of operating
      conditions under which an ADS is designed to function safely.
      Four kinds of limit: geographic (certain highways, a geofenced
      area), environmental (no heavy snow, daytime only), traffic
      (speed limits, traffic density) and infrastructure (mapped roads,
      lane markings present, no active construction). If the vehicle is
      about to leave its ODD, it must perform the DDT fallback.
      :doc:`L1 </lectures/lecture1/l1_lecture>`

   OEDR
      Object and Event Detection and Response. The :term:`DDT` subtask of
      monitoring the driving environment (detecting and classifying objects
      and events, and deciding on a response), and then executing that
      response. Detection is covered in L4 and L5; response in L9 and L10. :doc:`L1 </lectures/lecture1/l1_lecture>`

   OES
      Operating Envelope Specification. A formal, machine-readable format
      proposed by NIST for precisely defining an ADS's ODD. :doc:`L1 </lectures/lecture1/l1_lecture>`

   Remote Assistance
      A remote human **advising** an automated vehicle, for example
      confirming that it may proceed around an obstruction, without
      taking control of the driving task. Does not change the
      feature's level. Contrast :term:`Remote Driving`.
      :doc:`L1 </lectures/lecture1/l1_lecture>`

   Remote Driving
      A remote human **taking the controls** of a vehicle. This is a distinct
      mode of operation, not a :term:`DDT Fallback`, and its availability
      does not change the level of the automated feature. Contrast
      :term:`Remote Assistance`. :doc:`L1 </lectures/lecture1/l1_lecture>`

   SAE J3016
      The SAE taxonomy of driving automation, written jointly with ISO
      TC204/WG14. It defines six levels, 0 to 5. It classifies driving
      automation features, not vehicles, by who is responsible for the
      DDT, not by how capable the technology is. It is a Recommended
      Practice, not a regulation: it has no legal force by itself,
      though regulators reference it. See SAE Level.
      :doc:`L1 </lectures/lecture1/l1_lecture>`

   SAE Level
      One of the six levels in SAE J3016: 0 no automation, 1 driver
      assistance, 2 partial automation, 3 conditional automation, 4
      high automation, 5 full automation. A level says who is
      responsible for the DDT, not how good the engineering is, and it
      applies to a feature, not a vehicle. The most consequential jump
      is 2 to 3, and it is legal rather than technical: responsibility
      moves from the person to the manufacturer.
      :doc:`L1 </lectures/lecture1/l1_index>`

   Safety Case
      A written argument that a system is acceptably safe in a given context,
      in three parts: **claims** (what the system will not do), **arguments**
      (why that is believed) and **evidence** (results supporting each
      argument). A folder of test results is not a safety case, because it
      never states what the results were supposed to prove. Assembled in
      Stage 5 of the concept-to-road pipeline and read there, for the first
      time, by someone outside the developer. :doc:`L1 </lectures/lecture1/l1_lecture>`

   SOTIF
      See :term:`ISO 21448 (SOTIF)`. :doc:`L1 </lectures/lecture1/l1_lecture>` · L13

   TARA
      Threat Analysis and Risk Assessment. The ISO/SAE 21434 activity that
      asks what an attacker could do and produces security goals. Performed
      in Stage 2 of the concept-to-road pipeline, alongside :term:`HARA` and
      the SOTIF analysis. :doc:`L1 </lectures/lecture1/l1_lecture>`

   Triggering Condition
      A specific environmental or operational circumstance that causes an
      otherwise-correctly-functioning system to behave hazardously.
      Enumerating triggering conditions is the output of a :term:`SOTIF`
      analysis in Stage 2 and the input to the scenario test library in
      Stage 4. Redundancy does not address them. :doc:`L1 </lectures/lecture1/l1_lecture>`

   UNECE GTR
      United Nations Economic Commission for Europe Global Technical
      Regulation. Work toward a harmonized, **safety-case-based**
      international framework for ADS is underway at UNECE. Check its current
      status before citing it. :doc:`L1 </lectures/lecture1/l1_lecture>` · L13

   UNECE R157
      UN Regulation No. 157, covering the approval of Automated Lane Keeping
      Systems. The regulation that made the first Level 3 highway deployments
      possible under EU-style type approval. :doc:`L1 </lectures/lecture1/l1_lecture>`

   Validation
      Checking whether the system was the right thing to build. In
      Stage 4 of the concept-to-road pipeline it means scenario-based
      simulation, then closed course, then supervised on-road testing
      with a safety driver. Contrast Verification. You can pass one and
      fail the other. :doc:`L1 </lectures/lecture1/l1_index>`

   Verification
      Checking whether you built the thing correctly, through unit and
      module checks in Stage 3 of the concept-to-road pipeline.
      Contrast Validation, which asks whether it was the right thing to
      build. :doc:`L1 </lectures/lecture1/l1_index>`


.. _g-l2:

L2: Sensor Technologies & Calibration
=====================================

.. glossary::

   Accuracy
      How close a measurement is to the true value. Strictly (ISO
      5725-1), accuracy means both at once: small bias (good trueness)
      and small noise (good precision). A sensor with a steady offset
      can be highly precise and still inaccurate. See Bias, Trueness and
      Precision (Measurement). :doc:`L2 </lectures/lecture2/l2_index>` ·
      :doc:`L3 </lectures/lecture3/l3_index>`

   Angular Resolution
      The smallest angular separation at which two returns can still be
      told apart. Because it is an angle, the width it covers grows with
      range: 2 degrees spans 3.5 m at 100 m, which is a car and the
      motorcycle beside it. :doc:`L2 </lectures/lecture2/l2_index>`

   Axis Trap
      The mismatch between two names for the same three directions. The
      intrinsic matrix :math:`K` assumes the optical convention: *x*
      right, *y* down, *z* forward along the optical axis. CARLA, like
      most robotics and game engines, uses *x* forward, *y* right, *z*
      up. A permutation matrix :math:`P` relabels the axes before
      :math:`K` sees them. Leave :math:`P` out and you get no error and
      a garbage image: every point lands off the image. Get one sign
      wrong and the scene comes out upside down. Derive :math:`P` from
      your own convention rather than copying it.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Baseline
      The distance between the two optical centres of a stereo pair,
      written B. Depth error grows as z squared over Bf, so the baseline
      is the only term a designer controls, and it is bounded by the
      width of the vehicle. :doc:`L2 </lectures/lecture2/l2_index>`

   Bias
      A systematic error that shifts every reading the same way. Unlike
      noise it does not average away, however many readings you take,
      and a Kalman filter does not remove it, because it breaks the
      no-bias assumption; in L3 we widen :math:`Q` to cover it. Two
      sensors can have identical variance and very different bias:
      receivers A and B both scatter by 1.561 m, but B's average sits
      3.2 m ahead, far more than the 0.64 m (:math:`\sigma/\sqrt{6}`)
      that noise alone would explain. Finding bias needs the truth from
      outside. :doc:`L2 </lectures/lecture2/l2_index>` ·
      :doc:`L3 </lectures/lecture3/l3_index>`

   Blueprint Library
      In CARLA, the collection of blueprints. A blueprint is a
      template for creating an actor (a vehicle, pedestrian or
      sensor), with attributes such as color or a sensor's settings.
      Nothing exists in the world until you spawn an actor from one.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Calibration
      Comparing a sensor against something you already trust, and
      keeping the numbers that turn its raw readings into real-world
      quantities. The VIM (2012) gives the formal definition. The
      numbers are not in the data: you measure them once, then keep
      checking them. For a LiDAR and a camera it takes two pieces: the
      camera's intrinsics and the extrinsic between the two sensors.
      Calibration is not fusion. It tells you which pixel a LiDAR point
      lands on, not whether both sensors see the same object.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Calibration (Extrinsic)
      See Extrinsic Calibration. :doc:`L2 </lectures/lecture2/l2_index>`

   Calibration (Intrinsic)
      See Intrinsic Calibration. :doc:`L2 </lectures/lecture2/l2_index>`

   CARLA
      CAR Learning to Act. An open-source autonomous driving simulator
      built on Unreal Engine, providing realistic urban/highway
      environments, sensor simulation, and a Python API.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Complementarity
      See Complementarity Principle. :doc:`L2 </lectures/lecture2/l2_index>`

   Complementarity Principle
      Different sensing modalities have strengths and weaknesses that
      balance each other. Combined, they are more robust than any one of
      them alone (Luo, 1989). In L2's Venn diagram, a circle alone is what
      only that sensor gives, an overlap is what a pair gives together, and
      the middle answers what a planner needs: what it is, where it is, how
      fast it is going. :doc:`L2 </lectures/lecture2/l2_index>`

   Coordinate Frame
      An agreed origin and set of axes. The LiDAR reports points in its
      own frame, the camera in its own, and the vehicle in a third, so
      two readings can be compared only after a transform puts them in
      one frame. In L2 the word *frame* also means one camera image or
      one LiDAR sweep. Where the meaning is unclear, the notes say
      *coordinate frame* or *image*.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Degraded Mode
      A reduced capability the vehicle falls back to when it loses a
      sensor. You name the minimum sensor set for each capability in
      advance. For example, losing a sensor disables lane-keeping but
      keeps ACC at reduced speed on RADAR. The mode is decided at design
      time, not invented at runtime.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Disparity
      The horizontal pixel difference between where the same 3D point
      appears in left and right stereo camera images. Used to compute
      depth: ``depth = (B x f) / d``. :doc:`L2 </lectures/lecture2/l2_index>`

   Doppler Effect
      The frequency shift in a reflected signal caused by the relative
      motion of the target. RADAR uses this to directly measure the
      velocity of moving objects. :doc:`L2 </lectures/lecture2/l2_index>`

   Dynamic Range
      The ratio between the brightest and darkest elements a camera sensor
      can capture simultaneously. Measured in dB; 120 dB means a million-
      to-one brightness ratio. :doc:`L2 </lectures/lecture2/l2_index>`

   Extrinsic Calibration
      The rigid transform describing where one sensor sits relative to
      another, or relative to the vehicle: a rotation and a translation, six
      numbers. Fusing two sensors needs it. It belongs to the installation
      rather than to the sensor, and it drifts with vibration, temperature
      and knocks. :doc:`L2 </lectures/lecture2/l2_index>`

   FMCW
      Frequency-Modulated Continuous Wave. The radar modulation that
      sweeps a frequency chirp and compares the returning echo against
      the outgoing sweep, which yields range and Doppler velocity
      together. :doc:`L2 </lectures/lecture2/l2_index>`

   Fusion Architecture
      The strategy for combining data from multiple sensors. Three main
      types: early fusion (raw data), intermediate/mid-level fusion
      (features), and late fusion (detection outputs).
      :doc:`L2 </lectures/lecture2/l2_index>`

   GNSS
      Global Navigation Satellite System. Provides absolute position
      (latitude, longitude, altitude). Includes GPS (US), GLONASS
      (Russia), Galileo (EU), BeiDou (China). :doc:`L2 </lectures/lecture2/l2_index>` · :doc:`L6 </lectures/lecture6/l6_index>`

   Ground Truth
      The true value of a quantity. Available in simulation and never
      available on a real vehicle. Used to check whether a filter's
      reported uncertainty matches the error it is actually making.
      :doc:`L2 </lectures/lecture2/l2_index>` · :doc:`L3
      </lectures/lecture3/l3_index>` ·
      :doc:`L4 </lectures/lecture4/l4_index>`

   Hand-Eye Calibration
      Motion-based extrinsic calibration: each sensor estimates its own
      ego-motion, and you solve :math:`AX = XB` for the transform
      :math:`X` between them. It needs no target, but it needs real
      rotation and translation, so driving in a straight line is
      degenerate. The other two families are target-based (a
      checkerboard or AprilTag board seen by both sensors, most
      accurate, hard to repeat in the field) and targetless (aligning
      natural structure such as LiDAR intensity edges against image
      edges). :doc:`L2 </lectures/lecture2/l2_index>`

   HD Map
      High-Definition map with centimeter-accurate road geometry, lane
      markings, traffic signs, and semantic annotations. Used for
      precise localization by matching live sensor data against the map.
      In the L3 tunnel, it is what turns "I see an exit sign" into "I am
      here" (the sign match). :doc:`L2 </lectures/lecture2/l2_index>` ·
      :doc:`L3 </lectures/lecture3/l3_index>` ·
      :doc:`L6 </lectures/lecture6/l6_index>` ·
      :doc:`L7 </lectures/lecture7/l7_index>`

   IMU
      Inertial Measurement Unit. Measures linear acceleration
      (accelerometers) and angular velocity (gyroscopes) at high
      frequency (>100 Hz). Suffers from drift over time. :doc:`L2 </lectures/lecture2/l2_index>` · :doc:`L6 </lectures/lecture6/l6_index>`

   Intrinsic Calibration
      The parameters describing how a camera turns an incoming ray of
      light into a pixel: focal lengths, principal point and distortion
      coefficients. They belong to the camera and lens, so they travel
      with it and are far more stable than extrinsics. :doc:`L2
      </lectures/lecture2/l2_index>`

   LiDAR
      Light Detection and Ranging. Uses laser pulses and time-of-flight
      to measure distances, producing 3D point clouds. Key specs: range,
      points per second, accuracy, beam count. :doc:`L2 </lectures/lecture2/l2_index>`

   Luo's Taxonomy
      Three ways two sensors can relate, each with a consequence for
      where you mount them. **Complementary:** different pieces of the
      puzzle (the camera classifies, the LiDAR measures), so their
      fields of view must overlap wherever you need both at once.
      **Competitive:** the same information twice, for fault tolerance,
      so the two must fail independently. **Cooperative:** new
      information neither could produce alone, such as stereo depth, so
      the geometry is the measurement and the baseline sets the depth
      resolution. :doc:`L2 </lectures/lecture2/l2_index>`

   Modality
      A kind of sensing rather than a piece of hardware. Two cameras are
      one modality; a camera and a radar are two. Complementarity is a
      claim about modalities, never about counts. :doc:`L2
      </lectures/lecture2/l2_index>`

   Monocular Depth
      Depth from one camera, inferred by a network from the cues you use
      in a photograph: familiar size, perspective, occlusion and ground
      contact. It is the cheapest depth there is, but it is an estimate
      with scale ambiguity. It also fails plausibly. Stereo returns
      nothing when it cannot match, but a monocular network always
      returns a full, confident depth map, even for an object it has
      never seen. :doc:`L2 </lectures/lecture2/l2_index>`

   Multipath
      A GNSS error in which the signal arrives by a reflected path
      rather than directly, so the receiver places the vehicle several
      meters from its true position. The fix arrives on time and looks
      entirely normal, which makes it more dangerous than a lost fix.
      RTK cannot cancel it: the bounce happens at the car alone, so the
      base station's correction does not contain it.
      :doc:`L2 </lectures/lecture2/l2_index>` · :doc:`L6 </lectures/lecture6/l6_index>`

   Pinhole Camera Model
      The idealized projective camera model that maps 3D world points to
      2D image coordinates via the intrinsic matrix
      :math:`K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}`.
      Underlies intrinsic calibration and stereo geometry. :doc:`L2 </lectures/lecture2/l2_index>`

   Point Cloud
      The output of a LiDAR: an unordered set of x, y and z returns,
      each with an intensity, and with no connectivity between them.
      Nothing in the data says which points belong to the same object.
      :doc:`L2 </lectures/lecture2/l2_index>` · L7

   Prior
      Information you already hold before you measure anything. An HD
      map is a prior. It is not a sensor, since nothing about it is
      live, but it enters the stack where a sensor does. A stop line
      moved two meters makes the map wrong, and a confidently wrong
      prior is worse than none at all.
      :doc:`L2 </lectures/lecture2/l2_index>`

   RADAR
      Radio Detection and Ranging. Uses radio waves to detect objects,
      measure distance, and directly measure velocity via the Doppler
      effect. Operates in all weather conditions. Standard automotive
      frequency: 77 GHz. :doc:`L2 </lectures/lecture2/l2_index>`

   Redundancy
      Duplicating a capability. It protects against a component failing
      but not against a shared environmental failure. Two identical
      forward cameras are redundant, and are blinded by the same sun
      glare at the same instant. :doc:`L2 </lectures/lecture2/l2_index>`

   Reprojection Error
      The pixel residual between where calibration places a known 3-D
      point in the image and where it really appears. Report its
      distribution, not its mean, because the tail is what breaks
      association. Check it at range, not on the bench: a production
      LiDAR-camera pair aims for rotation error below about 0.1 degree,
      and 0.1 degree is 17 cm at 100 m.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Resolution
      How close two things can be and still be told apart. It is
      independent of accuracy: a sensor can report range to the
      centimeter and still merge two objects into one. See Angular
      Resolution. :doc:`L2 </lectures/lecture2/l2_index>`

   Rolling Shutter
      A camera readout mode where image rows are exposed sequentially
      rather than simultaneously. Produces "jello"-like distortion of
      fast-moving objects and complicates calibration in dynamic scenes;
      global-shutter sensors avoid this at higher cost. :doc:`L2 </lectures/lecture2/l2_index>`

   ROS 2
      Robot Operating System 2. An open-source middleware framework for
      building robotic systems, built on DDS for real-time communication.
      Industry standard for AV development. Used throughout ENPM818Z for
      the ``ads_pipeline`` package. :doc:`L2 </lectures/lecture2/l2_index>` · L13

   Scale Ambiguity
      A single image cannot determine absolute size or distance, because
      a small near object and a large far one project onto identical
      pixels. Scale has to come from elsewhere: camera height, known
      object sizes, ego-motion, or another sensor. :doc:`L2
      </lectures/lecture2/l2_index>`

   SE(3)
      The set of rigid motions in 3-D: a rotation :math:`R` and a
      translation :math:`t`, written
      :math:`T = \begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix}`. Rigid
      means you may carry and turn the object, never bend or stretch
      it. Six numbers, no more: three for which way it points, three
      for where it is. :math:`SO(3)` is the rotation alone. An
      extrinsic calibration is one element of SE(3).
      :doc:`L2 </lectures/lecture2/l2_index>`

   Sensor Fusion
      Combining measurements from several sensors into a single estimate
      that is better than any one sensor could provide alone. :doc:`L2
      </lectures/lecture2/l2_index>` · :doc:`L3
      </lectures/lecture3/l3_index>`

   Solid-State LiDAR
      A LiDAR that steers its beams with MEMS mirrors or electronics
      instead of a rotating assembly. It is compact, robust, cheaper at
      volume and fits into the body, but it sees only a forward wedge,
      so a car needs several. Production cars use it. A mechanical
      spinning LiDAR sees a true 360 degrees from one unit, but it is
      bulky, must sit high and has bearings that wear. Robotaxi and
      research fleets use it. :doc:`L2 </lectures/lecture2/l2_index>`

   Stereo Vision
      Depth estimation using two cameras separated by a known baseline.
      Computes depth from the disparity between left and right images. :doc:`L2 </lectures/lecture2/l2_index>`

   Synchronous Mode
      A CARLA setting in which the client drives the clock: the server
      advances one fixed step, such as ``fixed_delta_seconds = 0.05``
      (20 Hz), each time the client calls ``world.tick()``. Without it
      the server runs as fast as the hardware allows, sensor data
      arrives at irregular times, and two runs of the same script
      disagree. Turn it on before you write anything else.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Time of Flight
      Measuring distance by timing how long a pulse takes to travel out
      and back. For LiDAR the range is c times t divided by 2, so 2 cm
      of range accuracy requires about 133 picoseconds of timing
      precision. :doc:`L2 </lectures/lecture2/l2_index>`

   Time Synchronization
      Knowing when each sensor measured. Extrinsics tell you where each
      sensor was, never when. A camera image fused with a LiDAR sweep
      captured 30 ms later is an error that no extrinsic fixes. One
      30 Hz frame of skew (33 ms) at 110 km/h is 1.01 m of travel.
      Production stacks share one clock, through PTP (IEEE 1588) over
      automotive Ethernet or GNSS-disciplined time, and every sensor
      timestamps at capture. :doc:`L2 </lectures/lecture2/l2_index>`

   Time-of-Flight (ToF)
      ToF. See Time of Flight. :doc:`L2 </lectures/lecture2/l2_index>`

   Transform (A from B)
      The course convention for frame transforms:
      :math:`T_{A \leftarrow B}` takes a point in frame :math:`B` and
      returns it in frame :math:`A`. Say it as "A from B". Chains
      compose and the inner frames cancel,
      :math:`T_{A \leftarrow C} = T_{A \leftarrow B}\, T_{B \leftarrow C}`,
      and inverting a transform flips the arrow. Applied to a point,
      :math:`p_A = R\,p_B + t`. If the inner frames do not meet, the
      chain is written backwards. :doc:`L2 </lectures/lecture2/l2_index>`

   Ultrasonic Sensor
      A sensor that sends a short pulse of sound at about 40 kHz and
      times the echo. It uses the same time-of-flight principle as
      LiDAR, but sound travels far slower than light, so the timing is
      easy and the electronics are cheap. A production vehicle carries
      eight to twelve along the bumpers. It covers the near field below
      the bumper line that every other sensor misses. Its range is only
      0.2 to 5 m, it reports a distance and not a direction, and it
      cannot classify or measure velocity.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Urban Canyon
      A street lined with tall buildings, where GNSS suffers both
      blockage, which is the honest failure, and multipath, which is
      not. :doc:`L2 </lectures/lecture2/l2_index>`

   VIM
      International Vocabulary of Metrology, JCGM 200:2012. The source
      of this course's formal definitions of calibration and of
      measurement uncertainty. :doc:`L2 </lectures/lecture2/l2_index>` ·
      :doc:`L3 </lectures/lecture3/l3_index>`

   Waypoint
      In CARLA, a discrete point on the road network containing lane
      information, speed limits, and connectivity to other waypoints.
      Used for path planning and navigation. :doc:`L2 </lectures/lecture2/l2_index>` · L7

   Zero-Doppler Filtering
      Discarding radar returns whose Doppler shift matches the
      stationary world, so that the vehicle does not brake for manhole
      covers and sign gantries. A stopped vehicle in your lane fails
      exactly the same test, which is implicated in real crashes.
      :doc:`L2 </lectures/lecture2/l2_index>`

   Zhang's Method
      The standard technique for camera intrinsic calibration:
      photograph a planar checkerboard from many angles, detect the
      corners, and solve for the intrinsic matrix and the distortion
      coefficients. :doc:`L2 </lectures/lecture2/l2_index>`


.. _g-l3:

L3: Probabilistic State Estimation & Sensor Fusion
==================================================

.. glossary::

   Angle Wrapping
      Bringing every angle back into the range -180° to 180°, with
      ``np.arctan2(np.sin(a), np.cos(a))``. 179° and -179° are 2° apart,
      not 358°. Subtract them the naive way and the filter sees a huge
      surprise and swings the AV almost all the way around. An EKF wraps
      in three places: inside :math:`f`, in the surprise
      :math:`\boldsymbol{\nu}`, and in :math:`\hat{\mathbf{x}}` after the
      update. :doc:`L3 </lectures/lecture3/l3_index>`

   Base Link
      The one agreed point on the AV that its position refers to: the
      middle of the rear axle, as in Autoware. The rear wheels do not
      steer, so if the tires do not slip, this point always moves along
      the heading, never sideways. In the L3 road frame, the AV at
      (103.0, 2.5) means its base link is 103.0 m along the road and
      2.5 m across from the survey marker.
      :doc:`L3 </lectures/lecture3/l3_index>` · L7

   Bearing
      The angle between the AV's nose and a target, written
      :math:`\beta`, positive to the left. For a sign at
      :math:`(x_s, y_s)` it is
      :math:`\operatorname{atan2}(\Delta y, \Delta x) - \theta`: the
      direction to the sign measured from east, minus the heading. With
      the range :math:`r`, it is what the camera reports in L3's EKF.
      It is an angle, so its surprise must be wrapped.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Belief
      The probability of every possible state, given everything measured
      so far: for every position the AV could be at, how likely it is to
      really be there. A Kalman filter keeps it as one bell curve (the
      estimate sets the peak, the covariance :math:`P` sets the width),
      so it has a single peak. A particle filter keeps it as weighted
      particles, so it can have several, such as two identical ceiling
      lights 25 m apart. :doc:`L3 </lectures/lecture3/l3_index>`

   Chi-Square Gate
      A test that throws away a reading whose NIS exceeds a threshold
      taken from the chi-square distribution. For a sign match reporting
      :math:`x` and :math:`y` (2 degrees of freedom), the 99 percent
      line is 9.21. See Gating. :doc:`L3 </lectures/lecture3/l3_index>` ·
      :doc:`L5 </lectures/lecture5/l5_index>`

   Confidence Interval
      A range built from data by a stated procedure. A 95 percent
      confidence level means that about 95 percent of intervals built
      that way would contain the true value. It does **not** mean there
      is a 95 percent probability that the true value lies inside the
      one interval you are holding. :doc:`L3
      </lectures/lecture3/l3_index>`

   Confidence Level
      The proportion of intervals produced by a repeated procedure that
      would contain the true value. A statement about the procedure, not
      about any single interval. See Confidence Interval. :doc:`L3
      </lectures/lecture3/l3_index>`

   Control Input
      What the AV knows it did during one step, written
      :math:`\mathbf{u}`, fed into the motion model through :math:`B` in
      the Kalman filter or :math:`f` in the EKF. In the L3 tunnel it is
      the IMU's acceleration; in the EKF it is the wheel speed and the
      gyro's turn rate, :math:`[v, \omega]`, whose noise builds
      :math:`Q_k`. :doc:`L3 </lectures/lecture3/l3_index>`

   Control Matrix
      The matrix :math:`B` that turns the control input
      :math:`\mathbf{u}` into changes of the state. Accelerating at
      :math:`a` for :math:`\Delta t` adds :math:`\Delta t\,a` to a
      velocity and :math:`\tfrac{1}{2}\Delta t^2 a` to a position: with
      :math:`\Delta t = 0.1` s, that is :math:`0.1\,a` and
      :math:`0.005\,a`. In the L3 hands-on, leaving :math:`B\mathbf{u}`
      out of the predict step takes the error along the tunnel from
      1.06 m to 3.58 m. :doc:`L3 </lectures/lecture3/l3_index>`

   Correlated Errors
      Errors that move together, so knowing one tells you something
      about the other. In L3's leaning cloud of readings, 48 of the 62
      readings ahead of the truth are also to the left; in the upright
      cloud, 32 of 62, about half. Covariance measures it. In the
      tunnel filter, predict ties speed to position (correlation
      +0.79), and that link is how a sign match, which reads only
      position, also corrects speed.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Covariance
      How much the errors in two quantities move together: the same
      recipe as variance, but multiply each :math:`x` distance from its
      mean by the :math:`y` distance, then average. Positive: too far
      ahead usually comes with too far left. Zero when the two are
      unrelated. Two variances give the width and height of a cloud of
      readings; the covariance gives its lean.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Covariance Matrix
      A square matrix holding variances on the diagonal and covariances
      off it. In a Kalman filter, P is the covariance of the error: the
      gap between the estimate and where the AV truly is. Off-diagonal
      terms appear on their own during prediction, because advancing
      position using velocity links the two.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Coverage Interval
      The term the GUM and the VIM use in place of confidence interval,
      paired with coverage probability in place of confidence level.
      Metrology prefers these because they avoid the common misreading
      of the word confidence. :doc:`L3 </lectures/lecture3/l3_index>`

   Credible Region
      A Bayesian region that contains the true value with a stated
      probability, given the model; it differs from a confidence
      interval (see the L3 references). In two dimensions, with
      independent east and north errors of the same :math:`\sigma`, a
      circle must reach :math:`2.45\sigma` to hold 95 percent of
      readings, against :math:`2\sigma` on one axis.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Cross-Covariance
      In the UKF update, :math:`P_{xz}`: how the state and the reading
      move together. For each sigma point, multiply how far it sits
      from the prediction by how far its expected reading sits from
      :math:`\hat{\mathbf{z}}`, weight the product, and add them all up.
      It takes the place of :math:`P^- H^\top` in the gain,
      :math:`K = P_{xz} S^{-1}`, and comes from the points, not from a
      Jacobian. :doc:`L3 </lectures/lecture3/l3_index>`

   Dead Reckoning
      Estimating current position by integrating motion measurements
      (wheel odometry, IMU) from a known prior pose. Accumulates drift
      over time without external corrections. :doc:`L3 </lectures/lecture3/l3_index>` · :doc:`L6 </lectures/lecture6/l6_index>`

   Degrees of Freedom
      How many numbers a sensor reports at once, written :math:`m`. A
      sign match giving :math:`x` and :math:`y` has :math:`m = 2`. It
      selects which chi-square distribution the NIS should follow.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Divergence
      The failure in which a filter becomes more confident as it becomes
      less accurate: its reported covariance keeps shrinking while its
      true error grows. The update shrinks :math:`P` whether or not the
      reading was good, because the surprise does not appear in
      :math:`P = (I - KH)P^-`. In the EKF it is a feedback loop: a poor
      estimate puts the tangent in the wrong place, which gives a worse
      estimate. :doc:`L3 </lectures/lecture3/l3_index>`

   Effective Number of Particles
      :math:`N_\text{eff} = 1/\sum_i (w^{(i)})^2`: how many particles
      still carry real weight. It is :math:`N` when all weigh the same
      and 1 when one particle holds all the weight. The L3 particle
      filter resamples when it falls below :math:`N/2`.
      :doc:`L3 </lectures/lecture3/l3_index>`

   EKF
      Extended Kalman Filter. See Extended Kalman Filter. :doc:`L3 </lectures/lecture3/l3_index>` ·
      :doc:`L6 </lectures/lecture6/l6_index>`

   Estimate
      The filter's best guess of the state, written with a hat,
      :math:`\hat{\mathbf{x}}` (x-hat). The hat always means "our best
      guess at", never the truth. A minus, :math:`\hat{\mathbf{x}}^-`,
      marks the prediction, before the next measurement corrects it;
      the minus marks every predicted quantity, as in :math:`P^-`. An
      estimate without an uncertainty is useless to a filter: with
      nothing to weigh, all it can do is trust every source equally.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Expectation
      The average of a quantity taken over all possible outcomes rather
      than over a finite sample. Written with E and square brackets.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Expected Reading
      What a sensor should report if the prediction were right: the
      measurement model run on the prediction, :math:`H\hat{\mathbf{x}}^-`
      (in the EKF, :math:`h(\hat{\mathbf{x}}^-)`). The surprise is the
      real reading minus this one. In L3's braking step it is
      :math:`(100.995,\ 20)` m. :doc:`L3 </lectures/lecture3/l3_index>`

   Extended Kalman Filter
      EKF. A Kalman filter for models that are curves, not straight
      lines. At every step it replaces each curve by its tangent at the
      estimate, then runs the ordinary Kalman equations: the estimate
      goes through the real :math:`f` and :math:`h`, and :math:`P` goes
      through the Jacobians :math:`F_k` and :math:`H_k`. Its failure
      mode is a feedback loop: a poor estimate gives a wrong tangent,
      which gives a worse estimate (divergence). It is the filter GP3
      uses, to fuse GNSS fixes with IMU and wheel-speed data.
      :doc:`L3 </lectures/lecture3/l3_index>` · :doc:`L6 </lectures/lecture6/l6_index>`

   Filter (Estimation)
      Something that keeps a running estimate (best guess) of something
      no sensor gives you exactly, updates it whenever a measurement
      arrives, and reports how uncertain that guess is right now. It
      holds two things at all times: the estimate, and how much to
      trust it. The Kalman filter, EKF, UKF and particle filter are
      filters in this sense. See Filter (Convolution).
      :doc:`L3 </lectures/lecture3/l3_index>`

   Filter Consistency
      Whether a filter's reported covariance matches the errors it
      actually makes: an honest filter is neither overconfident nor
      underconfident. With ground truth (the hands-on), check that the
      true error stays inside :math:`\pm 1\sigma` about 68 percent of
      the time. Without it, use the NIS, built only from quantities the
      filter already computes, so the check can run continuously on a
      vehicle. :doc:`L3 </lectures/lecture3/l3_index>`

   Gating
      Throwing away a reading that disagrees with the prediction by more
      than a threshold: in L3, a NIS above 9.21 for a sign match
      reporting :math:`x` and :math:`y`. It catches a wrong sign match,
      where the camera misreads a sign's number and the match is on
      time, normal-looking, and 25 m wrong. Its own failure mode: a
      filter that is already wrong rejects the good readings that would
      correct it, so count rejections in a row and raise an alarm past a
      limit. :doc:`L3 </lectures/lecture3/l3_index>` ·
      :doc:`L5 </lectures/lecture5/l5_index>`

   Gaussian
      A bell curve: one peak, with errors usually small and rarely
      large. :math:`\mathbf{w} \sim \mathcal{N}(0, Q)` reads "drawn from
      a bell curve centered on 0, with covariance :math:`Q`". On one
      axis, about 68 percent of readings land within one :math:`\sigma`
      of the mean, 95 percent within two and 99.7 percent within three.
      A Kalman filter keeps its belief as one Gaussian: the estimate
      sets where it peaks and :math:`P` sets how wide it is. A straight
      line turns a Gaussian into a Gaussian; a curve bends it into a
      lopsided shape, which is why the EKF is needed.
      :doc:`L3 </lectures/lecture3/l3_index>`

   GUM
      Guide to the Expression of Uncertainty in Measurement, JCGM
      100:2008. With the VIM, it supplies the formal definitions of
      coverage interval and coverage probability used in this course.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Innovation
      The surprise: the reading the filter got minus the reading it
      expected, :math:`\nu = \mathbf{z} - H\hat{\mathbf{x}}^-` (in the
      EKF, :math:`\mathbf{z} - h(\hat{\mathbf{x}}^-)`). With a
      prediction of 50 m and a sign match of 53 m, it is 3 m. The only
      new information in a filter cycle, and the quantity the NIS
      checks. Many textbooks write it as :math:`\mathbf{y}`; L3 uses
      :math:`\nu` because :math:`y` is the across-road coordinate.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Innovation Covariance
      How large the filter expected the surprise to be, written
      :math:`S = H P^- H^\top + R`. With one number it is
      :math:`\sigma_\text{pred}^2 + \sigma_\text{meas}^2`, the bottom of
      the Kalman gain. Used by the Kalman gain, the NIS and the gate.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Inverse-Variance Weighting
      Combining independent estimates with weights proportional to one
      over the variance. The precisions add, so the combined uncertainty
      is smaller than either input. The one-number Kalman update is
      exactly this: a prediction of 50 m (:math:`\sigma = 2` m) and a
      sign match of 53 m (:math:`\sigma = 1` m) give 52.4 m with
      :math:`\sigma = 0.89` m. The weight is :math:`1/\sigma^2`, so half
      the sigma gives four times the weight.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Jacobian
      The table of slopes of a function with several inputs and outputs:
      nudge input :math:`j` a little, and output :math:`i` moves this
      much. The EKF uses :math:`F_k = \partial f/\partial \mathbf{x}` at
      the last estimate, :math:`H_k = \partial h/\partial \mathbf{x}` at
      the prediction, and :math:`G = \partial f/\partial \mathbf{u}` to
      build :math:`Q_k`, all rebuilt every step. A wrong sign still runs
      and converges, so test each Jacobian by nudging its inputs.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Kalman Filter
      A recursive estimator: it keeps only an estimate and its
      covariance :math:`P`, and repeats two steps. Predict with a motion
      model (:math:`P` grows), then update with a measurement (:math:`P`
      shrinks). When the models are linear and the noise is Gaussian, no
      other estimator has a smaller expected squared error (Kalman,
      1960). Foundation of IMU and GNSS fusion and the state-update step
      inside SORT and DeepSORT. :doc:`L3 </lectures/lecture3/l3_index>`
      · :doc:`L5 </lectures/lecture5/l5_index>` ·
      :doc:`L6 </lectures/lecture6/l6_index>`

   Kalman Gain
      :math:`K`, the fraction of the surprise the filter acts on: the
      update moves the estimate by :math:`K` times the surprise. It is
      computed from the two uncertainties, not chosen: with one number,
      :math:`K =
      \sigma_\text{pred}^2 / (\sigma_\text{pred}^2 + \sigma_\text{meas}^2)`.
      A prediction with :math:`\sigma = 2` m and a sign match with
      :math:`\sigma = 1` m give :math:`K = 0.8`: follow the sign match.
      A precise measurement pushes :math:`K` toward 1, an imprecise one
      toward 0. :doc:`L3 </lectures/lecture3/l3_index>`

   Kidnapped Robot Problem
      A robot picked up and moved somewhere unknown, so it has no idea
      where it is. Its belief has several peaks, which makes it a
      particle filter problem, not a Kalman filter one. The L3 particle
      filter hands-on is a version of it: the AV's computer restarts in
      a 700 m tunnel with 23 identical lights 25 m apart. In L6 the car
      is already localized when it is suddenly moved, say towed: MCL
      must then recover from a confident wrong belief.
      :doc:`L3 </lectures/lecture3/l3_index>` · :doc:`L6 </lectures/lecture6/l6_index>`

   Likelihood
      :math:`p(\mathbf{z} \mid \mathbf{x})`: how likely the reading
      :math:`\mathbf{z}` is, if the AV were at :math:`\mathbf{x}`. The
      particle filter weighs each particle by it. For one sign match
      with noise :math:`\sigma`, it is, up to a constant,
      :math:`\exp(-(\mathbf{z} - h(\mathbf{x}))^2 / 2\sigma^2)`.
      :doc:`L3 </lectures/lecture3/l3_index>` In L8, a score from 0 to 1 for
      how well a path explains car A's measured speed: 0.872 for the left
      turn, 0.132 for straight on. It is not yet the probability of the
      path; Bayes' rule turns the scores into probabilities.
      :doc:`L8 </lectures/lecture8/l8_index>`

   Linearization
      Replacing a curved model by a straight line, its tangent at the
      current estimate, so that the Kalman equations apply. The EKF
      linearizes :math:`f` and :math:`h` at every step through their
      Jacobians. It is accurate only near the point of contact: in L3's
      range-to-a-landmark example, a poor estimate (:math:`\hat{x} = 10`
      m, AV at 16 m) gives a tangent that is too steep, and the
      correction lands at 14.77 m, 1.23 m short.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Matrix Square Root
      A matrix :math:`L` with :math:`LL^\top = P`: the matrix version of
      taking :math:`\sigma` from a variance. Each column :math:`L_i` is
      one direction to step in, already :math:`1\sigma` long, and the
      UKF places its sigma points along these columns. Code gets
      :math:`L` with one call, usually named Cholesky. It raises an
      error when :math:`P` is not symmetric and positive. Treat that
      error as a bug report, not something to catch and skip.
      :doc:`L3 </lectures/lecture3/l3_index>`

   MCL
      Monte Carlo Localization. A particle filter-based localization
      algorithm that represents the robot's belief as a set of weighted
      samples. AMCL (Adaptive MCL) dynamically adjusts particle count.
      Standard localization algorithm in ROS. :doc:`L3 </lectures/lecture3/l3_index>` · :doc:`L6 </lectures/lecture6/l6_index>`

   Mean
      The average of a set of readings, written with the Greek letter
      mu. :doc:`L3 </lectures/lecture3/l3_index>`

   Measurement Matrix
      The matrix :math:`H` that picks out the parts of the state a
      sensor observes: the expected reading is
      :math:`H\hat{\mathbf{x}}^-`. For the L3 sign match, :math:`H` is 2
      by 4: a 1 keeps each position, and the zeros drop the two
      velocities, which a sign match does not measure. Its shape tells
      you what the sensor can see. In the EKF, the Jacobian :math:`H_k`
      takes its place. :doc:`L3 </lectures/lecture3/l3_index>`

   Measurement Model
      The rule that predicts what a sensor should read, given the state
      at the same instant: :math:`\mathbf{z} = H\mathbf{x} + \mathbf{v}`
      in the Kalman filter,
      :math:`\mathbf{z} = h(\mathbf{x}) + \mathbf{v}` in the EKF. In the
      L3 tunnel, :math:`H` keeps the position and drops the velocity,
      which the sign match cannot see. No sensor is exact, so it comes
      with an error :math:`\mathbf{v}`.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Measurement Noise
      The random error :math:`\mathbf{v}` in a sensor reading, with
      covariance :math:`R`. Measured (by pointing the sensor at a known
      target and examining the spread), taken from the datasheet, or
      set, never guessed. For the L3 sign match we chose
      :math:`\sigma = 1` m on each axis, so :math:`R` has 1 m² on its
      diagonal; the hands-on uses 1 m along the tunnel and 0.2 m across.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Motion Model
      The rule that predicts the next state from the current one, using
      only how the AV moves: :math:`\mathbf{x}_k = F\mathbf{x}_{k-1} +
      B\mathbf{u}_k + \mathbf{w}` in the Kalman filter,
      :math:`f(\mathbf{x}_{k-1}, \mathbf{u}) + \mathbf{w}` in the EKF.
      It does not look at the world (no camera, no sign match). No rule
      is perfect, so it comes with an error :math:`\mathbf{w}`, whose
      size is :math:`Q`. :doc:`L3 </lectures/lecture3/l3_index>`

   NIS
      Normalized innovation squared,
      :math:`\varepsilon = \nu^\top S^{-1} \nu`: the actual surprise
      over the size the filter expected. If the filter is honest, it
      averages about 1 per number the sensor reports and follows a
      chi-square distribution with :math:`m` degrees of freedom. In the
      L3 tunnel, 19 sign matches average 1.39 per match against an
      expected 2; by chance the average of 19 lands anywhere from 1.2 to
      3.0, so the filter is honest. Persistently above the band means
      overconfident (:math:`Q` or :math:`R` too small); below means
      underconfident. No ground truth needed.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Noise
      Random error that scatters readings around a center and averages
      away as more readings are taken: the average of :math:`n` readings
      wanders by about :math:`\sigma/\sqrt{n}`. Described by variance.
      Contrast with bias, which does not average away.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Normal Distribution
      See Gaussian. :doc:`L3 </lectures/lecture3/l3_index>`

   Overconfident
      Said of a filter whose reported uncertainty is smaller than the
      errors it actually makes. In the L3 tunnel hands-on, :math:`Q` far
      too small (:math:`\sigma_a = 0.01`, against the 0.5 m/s² we chose)
      keeps the true error inside the :math:`\pm 1\sigma` band only 25
      percent of the time instead of about 68, with an RMS error of 5.46
      m instead of 1.06 m. Dangerous, because nothing in the system
      detects it. See Underconfident.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Particle
      One complete guess at the state, with a weight that says how much
      the filter believes it. A particle filter carries :math:`N` of
      them, hundreds to thousands, and together they are its belief.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Particle Filter
      An alternative to the Kalman filter that stores the belief as a
      crowd of weighted guesses (particles) instead of one bell curve,
      so the belief can be in several places at once. Each cycle:
      predict (move every particle with :math:`f` and its own noise),
      weigh (by the likelihood), and resample. Use it when the belief
      has several peaks and the state is small; it scales badly as the
      state grows. :doc:`L3 </lectures/lecture3/l3_index>` ·
      :doc:`L6 </lectures/lecture6/l6_index>`

   Precision (Measurement)
      How closely repeated readings agree (VIM 2.15): the word for
      noise. Not the detection metric of L4. See Trueness and Accuracy.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Predict Step
      The first half of every filter cycle: move the estimate forward
      one step with the motion model,
      :math:`\hat{\mathbf{x}}^- = F\hat{\mathbf{x}} + B\mathbf{u}` and
      :math:`P^- = FPF^\top + Q`, before any measurement arrives.
      :math:`P` always grows here. In the L3 tunnel, 22 predict steps
      with no sign match take the position :math:`\sigma` along the
      tunnel from 0.81 to 1.35 m, mostly through :math:`FPF^\top`.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Process Noise
      How wrong the motion model's prediction can be: the covariance
      :math:`Q` of the process error :math:`\mathbf{w}`. It cannot be
      measured the way measurement noise can, because it describes the
      inadequacy of your own model: it is chosen, then tuned. In the L3
      tunnel it is built from :math:`\sigma_a = 0.5` m/s² (we chose it),
      the acceleration the IMU gets wrong. Too small a :math:`Q` is the
      usual cause of an overconfident filter.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Random Error
      See Noise. Readings scatter around some center, each wrong by a
      different amount in a different direction, and the error
      averages away as you take more readings.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Recursive Estimator
      An estimator that never keeps the history of readings, only the
      current estimate and its covariance :math:`P`. The Kalman filter
      is one: each cycle starts from the last estimate and :math:`P`.
      Large :math:`P` means uncertain, small :math:`P` means confident.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Repeatability
      Precision measured under the tightest conditions: same
      instrument, same operator, same setup, over a short time. It is
      not a third kind of error next to precision and trueness. Loosen
      those conditions and the same idea is called reproducibility.
      See Precision (Measurement). :doc:`L3 </lectures/lecture3/l3_index>`

   Reproducibility
      Precision measured once the tight conditions of repeatability
      (same instrument, same operator, same setup, short time) are
      loosened. Like repeatability, it describes noise, not bias. See
      Repeatability. :doc:`L3 </lectures/lecture3/l3_index>`

   Resampling
      The particle filter's last step in each cycle: draw :math:`N` new
      particles, each old particle :math:`i` with probability
      :math:`w^{(i)}`, and reset every weight to :math:`1/N`. Heavy
      particles are copied and light ones die out. The L3 script
      resamples only when the effective number of particles falls below
      :math:`N/2`. :doc:`L3 </lectures/lecture3/l3_index>`

   Road Frame
      The frame every number in L3 lives in. Origin: a survey marker at
      the roadside, :math:`(0, 0)`. Axes: :math:`x` runs along the road,
      :math:`y` across it, positive toward the far curb. Unit: the meter
      on both axes. Point on the AV: its base link. A position means
      nothing until you say which frame it is in: move the marker 50 m
      up the road, and the AV at :math:`(103.0,\ 2.5)` becomes
      :math:`(53.0,\ 2.5)` without moving. See Base Link.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Sawtooth
      The shape of a filter's :math:`\sigma` over time: it climbs at
      every predict step and drops at each update. In L3's simplified
      tunnel (predict at 10 Hz, a sign match every 2.5 s), :math:`\sigma`
      climbs from 1.000 to 1.756 m, drops to 0.869 m at the first match,
      then settles between about 0.9 and 2.0 m. With no sign matches it
      grows without limit: IMU drift.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Shared Error
      An error two sources have in common, so combining them cannot
      cancel it. If the HD map puts every exit sign 2 m too far along,
      the prediction and the sign match are both 2 m too far, and the
      combined estimate stays 2 m off while the filter still reports
      :math:`\pm 0.89` m. The surprise cannot reveal it; only a source
      that does not use the map, such as GNSS at the tunnel exit, can.
      The Kalman filter assumes sources share nothing.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Sigma Points
      :math:`2n+1` points (:math:`n` is the size of the state) whose
      weighted average is the mean and whose weighted spread is the
      covariance (Julier and Uhlmann, 1997). The UKF pushes each through
      the real nonlinear function and rebuilds the mean and covariance
      from where they land, so it needs no Jacobian of :math:`f` or
      :math:`h`. For the state :math:`[x, y, \theta]` that is 7 runs of
      the model per step. :doc:`L3 </lectures/lecture3/l3_index>`

   Sign Match
      The measurement in L3's tunnel, where GNSS is lost: the camera
      matches an exit sign against the HD map, and the map turns "I see
      an exit sign" into a position for the AV. Each exit sign carries
      its own number, so a match says which sign. In the Kalman filter
      it reports position (:math:`x` and :math:`y`); in the EKF, range
      and bearing to the sign. :doc:`L3 </lectures/lecture3/l3_index>`

   Standard Deviation
      The square root of the variance, written with the Greek letter
      sigma: how far a typical reading sits from the mean, in the same
      units as the measurement. The usual way to quote an uncertainty.
      For L3's six GNSS readings, :math:`\sigma_x = \sqrt{2.437} = 1.56`
      m along the road. :doc:`L3 </lectures/lecture3/l3_index>`

   State Vector
      The state: the list of numbers that describes the AV at one
      moment, written in bold, such as :math:`[p_x\ p_y\ v_x\ v_y]^\top`
      in the L3 tunnel or :math:`[x, y, \theta]` in the EKF. It must
      hold everything the motion model needs, including quantities no
      sensor reports directly, such as velocity, which the filter
      infers. :doc:`L3 </lectures/lecture3/l3_index>`

   Surprise
      L3's plain name for the innovation :math:`\nu`: the reading we got
      minus the reading we expected. The Kalman gain sets what fraction
      of it the update acts on. See Innovation.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Systematic Error
      See Bias. :doc:`L3 </lectures/lecture3/l3_index>`

   Systematic Resampling
      Resampling a particle filter with one random number instead of
      :math:`N`: :math:`N` evenly spaced pointers walk along the running
      total of the weights, and each pointer picks the particle it
      lands in. It loses fewer good particles than :math:`N` separate
      draws. The L3 particle filter script uses it. See Resampling.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Transition Matrix
      The matrix :math:`F` that moves the state forward one step on its
      own: :math:`\mathbf{x}_k = F\mathbf{x}_{k-1}`. Each row updates one
      state number. With the L3 state :math:`[p_x\ p_y\ v_x\ v_y]^\top`
      and :math:`\Delta t = 0.1` s (chosen for the example), the first
      row is :math:`[\,1\ 0\ 0.1\ 0\,]`: keep :math:`p_x` and add 0.1 s
      times the east speed, so 100 m at 10 m/s becomes 101 m. A fixed
      matrix cannot make a cosine, so the EKF uses :math:`F_k` instead,
      rebuilt every step. :doc:`L3 </lectures/lecture3/l3_index>`

   Trueness
      How close the average of repeated readings sits to the truth (VIM
      2.14): the word for bias. In L3, receivers A and B scatter by the
      same 1.561 m, but B's average sits 3.2 m ahead: same precision,
      worse trueness. :doc:`L3 </lectures/lecture3/l3_index>`

   UKF
      Unscented Kalman Filter. See Unscented Kalman Filter. :doc:`L3 </lectures/lecture3/l3_index>`

   Uncertainty
      A number attached to an estimate saying how far the truth could
      plausibly be from it. Formally, VIM clause 2.26 defines
      measurement uncertainty as a non-negative parameter characterizing
      the spread of values that could reasonably be attributed to the
      quantity being measured. Usually expressed as a standard
      deviation. :doc:`L3 </lectures/lecture3/l3_index>`

   Underconfident
      Said of a filter whose reported uncertainty is larger than the
      errors it actually makes. In the L3 tunnel hands-on, :math:`Q` too
      big (:math:`\sigma_a = 3`) keeps the true error inside the
      :math:`\pm 1\sigma` band 84 percent of the time instead of the
      honest 68 percent. Wasteful, but safe. See Overconfident.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Unscented Kalman Filter
      UKF. A Kalman filter for curved models that needs no tangents: it
      pushes :math:`2n+1` sigma points through the real function and
      rebuilds the mean and covariance from where they land. The
      alternative to the EKF when the model curves hard across the
      uncertainty, or exists only as code. You write :math:`f` and
      :math:`h` but no Jacobian of either (only :math:`Q_k` still uses
      :math:`G`). That removes a silent bug: a hand-derived Jacobian
      with one wrong sign gives a filter that runs, settles and is
      wrong. :doc:`L3 </lectures/lecture3/l3_index>`

   Update Step
      The second half of every filter cycle: correct the prediction with
      a measurement by acting on part of the surprise. It computes
      :math:`\boldsymbol{\nu} = \mathbf{z} - H\hat{\mathbf{x}}^-`,
      :math:`S = HP^-H^\top + R`, :math:`K = P^-H^\top S^{-1}`,
      :math:`\hat{\mathbf{x}} = \hat{\mathbf{x}}^- + K\boldsymbol{\nu}`
      and :math:`P = (I - KH)P^-`. :math:`P` shrinks by the same amount
      whether the reading was good or wildly wrong, because the surprise
      is not in the :math:`P` line. In the L3 tunnel at 9.3 s, a 0.74 m
      surprise with :math:`K = 0.65` moves the estimate 0.48 m, and the
      position :math:`\sigma` along the tunnel goes from 1.35 to 0.80 m.
      :doc:`L3 </lectures/lecture3/l3_index>`

   Variance
      How spread out a set of readings is: the average of the squared
      distances from the mean. Squaring removes the sign (the plain
      distances add up to zero) and weights large errors more heavily.
      The result is in squared units (L3's six GNSS readings give 2.437
      m² along the road), so its square root, the standard deviation, is
      usually quoted instead. :doc:`L3 </lectures/lecture3/l3_index>`

   White Noise
      Noise whose errors are unrelated from one moment to the next, with
      no drift or slow wander. Assumed by the Kalman filter. A sensor
      whose error wanders slowly breaks the assumption, and the filter
      will trust it too much. :doc:`L3 </lectures/lecture3/l3_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-Accuracy" target="_blank" rel="noopener">Accuracy</a> (L2), <a href="#term-Bias" target="_blank" rel="noopener">Bias</a> (L2), <a href="#term-Ground-Truth" target="_blank" rel="noopener">Ground Truth</a> (L2), <a href="#term-HD-Map" target="_blank" rel="noopener">HD Map</a> (L2), <a href="#term-Sensor-Fusion" target="_blank" rel="noopener">Sensor Fusion</a> (L2), <a href="#term-VIM" target="_blank" rel="noopener">VIM</a> (L2).</p>


.. _g-l4:

L4: Perception I, Detecting Objects
===================================

.. glossary::

   Activation Function
      The function a neuron applies to its weighted sum, written
      :math:`\sigma` (here not the standard deviation). Without one, depth
      adds nothing: a weighted sum of weighted sums is still one weighted
      sum, so a hundred stacked layers act like one. ReLU and SiLU are
      two examples, and YOLOv8 uses SiLU. See Neuron.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Anchor Box
      A preset box shape that a detector adjusts to fit each object.
      L4's YOLOv8 uses none: each grid cell predicts four distances
      from its center to the box edges, so YOLOv8 is called
      anchor-free. :doc:`L4 </lectures/lecture4/l4_index>`

   AP (Average Precision)
      The area under the precision-recall line for one class. At each
      recall, the line keeps the best precision at that recall or
      beyond. In L4's example (3 people, 5 detections ranked by
      confidence), AP = 0.333 + 0.333 + 0.250 = 0.917. The average of
      AP over all classes is mAP. Papers often write mAP\@0.5:0.95
      simply as "AP". :doc:`L4 </lectures/lecture4/l4_index>`

   Attention
      A step that gives each token a new vector: a weighted average of
      all the tokens, where each weight says how much that token
      matters to it. The weights are computed from the tokens for each
      image, and add up to 1:
      :math:`\text{softmax}(QK^\top/\sqrt{d})\,V`. One attention layer
      reads every cell of the image, where one :math:`3 \times 3`
      convolution reads only the 8 neighbors. :math:`N` tokens make
      :math:`N^2` pairs. :doc:`L4 </lectures/lecture4/l4_index>`

   Backbone
      The first part of a detector: a CNN, or a ViT, that turns the
      image into feature maps. YOLOv8s's backbone turns a
      :math:`480 \times 640` image into three maps, at strides 8, 16 and
      32, with 128, 256 and 512 channels. A backbone is often
      pretrained on a large image collection, then reused. See Neck and
      Head (Detection). :doc:`L4 </lectures/lecture4/l4_index>`

   Backpropagation
      The algorithm that computes the gradients of the loss for all the
      weights at once, working backward from the output. Gradient descent
      then uses those gradients to move the weights.
      :doc:`L4 </lectures/lecture4/l4_index>`

   BEV
      Bird's-Eye View. A top-down representation of the driving scene that
      projects sensor data into an ego-centric 2D plane. The dominant
      perception paradigm in modern AV systems. See also: BEVFormer. :doc:`L4 </lectures/lecture4/l4_index>` · :doc:`L5 </lectures/lecture5/l5_index>`

   Bias (Neuron)
      The one extra number :math:`b` that a neuron adds to its weighted
      sum before the activation:
      :math:`y = \sigma(w_1 x_1 + w_2 x_2 + \dots + b)`. Training sets it
      together with the weights. Not the measurement bias of L2 and L3:
      see Bias. :doc:`L4 </lectures/lecture4/l4_index>`

   Bipartite Matching
      The Hungarian algorithm used by DETR to find an optimal one-to-one
      assignment between predicted objects and ground truth during training.
      Eliminates the need for NMS. :doc:`L4 </lectures/lecture4/l4_index>`

   Channel
      One feature map in a layer's output. A layer outputs one channel
      per filter: 32 for YOLOv8s's first layer, 512 at the end of its
      backbone. Deeper layers have smaller grids and more channels.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Class Token
      One extra token put in front of the patch tokens (Dosovitskiy et
      al., 2021). Its 768 numbers are set by training and are the same
      for every image. The encoder mixes every patch into it, and the
      head reads the answer from it alone.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Classification
      Given an image and a fixed set of :math:`K` classes, output one
      score per class, :math:`p_1, \dots, p_K`, each at least 0 and
      adding up to 1. The label is the class with the highest score,
      :math:`\hat{y} = \arg\max_k p_k`. It gives one label for the
      whole image and no box. On L4's street image, YOLOv8s-cls says
      "police van" with a score of 0.616; the image shows a city bus.
      :doc:`L4 </lectures/lecture4/l4_index>`

   CNN
      Convolutional Neural Network. A network built mostly from
      convolutions. One layer reads only a small window (3 by 3 cells),
      with the same filter everywhere, so its cost grows with the number
      of cells and it learns from less data than a transformer. YOLOv8s
      is a CNN. RT-DETR-L uses a CNN backbone, then a transformer.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Confidence (Detection)
      The number from 0 to 1 that comes with each box: how strongly the
      detector scores the class it names for that box. The head gives a
      raw score per class, a sigmoid maps it into 0 to 1, and the
      highest class wins. It is not the probability of being right, and
      0.5 in one model is not 0.5 in another. Not the confidence of a
      confidence interval. :doc:`L4 </lectures/lecture4/l4_index>`

   Contextual Embedding
      A token's vector after the encoder layers: it describes its patch
      together with what surrounds it, because attention mixed in the
      other tokens. In L4, the same patch pasted into a CARLA frame
      starts with the same vector as in the street image (similarity 1)
      and ends near 0.3 after 12 layers. Contrast Static Embedding.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Convolution
      The operation every CNN is built on. Slide a small grid of weights,
      the filter, over the input. At each position, multiply cell by cell
      and add, so each position gives one output number. A 3 by 3 filter
      on a 5 by 5 input gives a 3 by 3 output. A filter spans all input
      channels, so a layer with kernel size :math:`k` has
      :math:`k \times k \times C_\text{in} \times C_\text{out}` weights:
      864 for YOLOv8s's first layer (measured). Strictly the operation is
      cross-correlation, but the weights are learned, so the flip makes
      no difference. :doc:`L4 </lectures/lecture4/l4_index>`

   Cross-Attention
      Attention in which the queries come from a different set than the
      keys and values. In DETR's decoder, the object queries ask the
      image tokens "is my object here?". BEVFormer uses it to fill a
      map of the ground from camera images. Contrast Self-Attention.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Cross-Entropy Loss
      The loss that training makes smaller for classification: minus the
      natural log of the probability the network gave the correct class,
      :math:`L = -\ln p_\text{correct}`. With softmax outputs 0.659, 0.242
      and 0.099 for bus, person and car, the loss is 0.417 if the truth
      is bus, 1.417 if person and 2.317 if car. A network that is sure
      and right scores 0. The less probability the network gives the
      truth, the larger the loss. :doc:`L4 </lectures/lecture4/l4_index>`

   Decoder
      The half of a transformer that writes the output. Each layer has
      three steps: its inputs attend to each other (self-attention),
      then to the encoder's output (cross-attention), then an MLP. In
      DETR the inputs are object queries, all decoded at once, so no
      mask is used. RT-DETR-L has six decoder layers.
      :doc:`L4 </lectures/lecture4/l4_index>`

   DETR
      DEtection TRansformer (Carion et al., 2020). A detector that
      predicts a set: :math:`N` object queries give :math:`N` answers,
      each a class and a box, or "no object". Each query is a learned
      vector, and :math:`N = 100`. In training, the Hungarian algorithm
      pairs each object with exactly one query, so DETR needs no NMS. It
      matched Faster R-CNN at 42.0 mAP on COCO, but only after 500
      training epochs. :doc:`L4 </lectures/lecture4/l4_index>`

   Domain Gap
      The difference between the images a model was trained on and the
      images it sees in use. The larger the gap, the worse the model
      does, even when it scored well on its own test set. On an AV it
      comes from simulation to real, everyday images to roads, weather
      and light, place, and sensor. You see it when mAP on your own
      data falls below the published mAP. You shrink it by fine-tuning
      on data from where you drive. See Sim-to-Real Gap.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Embedding
      Turning each piece of the input into a vector of :math:`D`
      numbers that the network can compare and combine. ViT does it in
      two steps: read each patch's pixels into one line of 768 numbers,
      then multiply that line by a learned :math:`768 \times D` matrix
      :math:`E`. In ViT-Base, :math:`D = 768`. See Token.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Encoder
      The half of a transformer that reads the input: a stack of
      layers, each self-attention then an MLP. Tokens in, the same
      number of tokens out, each now carrying the context of the
      others. ViT-Base stacks 12 encoder layers. RT-DETR-L uses one,
      over the 400 cells of its stride-32 map.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Epoch
      One pass over the training images: fifty epochs means fifty passes.
      How many epochs to run is chosen on the validation set, and fewer
      epochs is one remedy for overfitting.
      :doc:`L4 </lectures/lecture4/l4_index>`

   False Negative (FN)
      A ground-truth object that no detection matched. Many false
      negatives mean low recall: on an AV, a missed pedestrian.
      :doc:`L4 </lectures/lecture4/l4_index>`

   False Positive (FP)
      A detection that matches nothing: a box on no object, or a second
      box on an object already matched. Many false positives mean low
      precision: on an AV, a phantom pedestrian that can cause a hard
      brake for nothing. :doc:`L4 </lectures/lecture4/l4_index>`

   Feature
      One number computed for one place in the image: how strongly one
      pattern is present there. L4's hand-made vertical-edge filter
      gives 414.7 at the edge of a letter on the bus and -9.0 on the
      flat roof. A network learns its own features, edges and colors
      among them. :doc:`L4 </lectures/lecture4/l4_index>`

   Feature Map
      The features for one pattern at every place in the image: a grid
      of numbers, drawn as an image where bright means large. YOLOv8s's
      first layer gives :math:`240 \times 320` maps from a
      :math:`480 \times 640` input, because its filter moves 2 pixels
      per step (stride 2). :doc:`L4 </lectures/lecture4/l4_index>`

   Filter (Convolution)
      A small grid of weights, not a Kalman filter. Laid on a window of
      pixels, it multiplies each pixel by the weight on top of it, and
      the sum (the response) says how strongly one pattern is there.
      L4's hand-made edge filter is :math:`3 \times 3`: -1 in the left
      column, 0 in the middle, +1 in the right. A network's filter
      weights are set by training. See Filter (Estimation).
      :doc:`L4 </lectures/lecture4/l4_index>`

   Fine-Tuning
      Training a pretrained network a little more, on your own data.
      Replace the head so it outputs your classes (say 5, where COCO has
      80), and train with a small learning rate; optionally freeze the
      first layers, meaning you stop training them. The early layers
      (edges, simple shapes) need little change, and the deeper ones
      adapt. It needs a few thousand of your own images, not COCO's
      118,287. It is how you add classes a dataset lacks, such as exit
      signs, and how you shrink the domain gap.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Foundation Model
      A large neural network pre-trained on broad data at scale and
      adaptable to many downstream tasks (e.g., GPT, CLIP). In AV, used
      as VLA backbones (DriveVLM, NVIDIA Alpamayo) and as world-model
      starting points. :doc:`L4 </lectures/lecture4/l4_index>` · :doc:`L11 </lectures/lecture11/l11_index>` · L12

   Gradient
      How much one number changes when another changes a little. In
      training, the gradient :math:`\partial L / \partial w` says, for each
      weight, how the loss changes when that weight changes. The L4
      lecture uses the same tool on pixels: how much a cell's person score
      would change if one pixel changed a little. See Backpropagation and
      Gradient Descent. :doc:`L4 </lectures/lecture4/l4_index>`

   Gradient Descent
      The training step that moves every weight a little downhill, by the
      learning rate :math:`\eta` times its gradient:
      :math:`w \leftarrow w - \eta \, \partial L / \partial w`. In the L4
      example (numbers chosen for it), one weight gives
      :math:`\hat{y} = wx` with loss :math:`(wx - y)^2`, :math:`x = 2`,
      :math:`y = 6`, :math:`w = 1` and :math:`\eta = 0.05`. The loss is
      16, the gradient is -16, and one step gives :math:`w = 1.8`, which
      drops the loss to 5.76. Training repeats this step thousands of
      times or more. :doc:`L4 </lectures/lecture4/l4_index>`

   Head (Detection)
      The last part of a detector: it turns features into the answer,
      classes and boxes. In YOLOv8s it is a few small convolutions run
      at every cell of the three maps: 144 numbers per cell, 80 class
      scores and 64 for the box (four distances, each as 16 bins),
      decoded to 84. Because it is a convolution, the same weights run
      at all 6300 cells. RT-DETR-L's head is a transformer decoder.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Hungarian Algorithm
      An optimization algorithm that finds the minimum-cost one-to-one
      assignment between two sets. Used by DETR for bipartite matching
      between predictions and ground truth, and by SORT/DeepSORT for
      association between predicted tracks and new detections.
      :doc:`L4 </lectures/lecture4/l4_index>` ·
      :doc:`L5 </lectures/lecture5/l5_index>`

   IoU
      Intersection over Union. The ratio of the overlap area to the
      union area of a predicted and ground truth bounding box. Used as
      the primary metric for evaluating detection localization. :doc:`L4 </lectures/lecture4/l4_index>`

   Latency
      The time from a camera frame arriving to its boxes coming out of
      the detector. On L4's street image (RTX 4060 laptop, plugged in,
      PyTorch, median of 50 runs): 9.1 ms for YOLOv8s, 29.9 ms for
      RT-DETR-L. On battery the same calls took 13.3 and 42.0 ms, so a
      latency is only useful with its conditions. See Time Budget.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Layer
      One step of a network's computation: a set of filters, each slid
      over the layer's input, each giving one feature map. Layers run
      one after another, each working on the maps the layer before it
      produced. YOLOv8s's first layer has 32 filters, each
      :math:`3 \times 3` pixels times 3 colors, so 27 weights, all set
      by training. :doc:`L4 </lectures/lecture4/l4_index>`

   Localization (Detection)
      Given an image :math:`W` pixels wide and :math:`H` high and one
      object of interest, output where it is: one box
      :math:`b = (x_0, y_0, x_1, y_1)`, with
      :math:`0 \le x_0 < x_1 \le W` and :math:`0 \le y_0 < y_1 \le H`.
      No class. Pixel coordinates start at the top-left corner, with
      :math:`x` to the right and :math:`y` down. Not the same as
      working out where the AV is.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Loss
      A number :math:`L` that measures how wrong a network's output is.
      Training adjusts the weights to make it smaller. Classification
      uses cross-entropy loss. :doc:`L4 </lectures/lecture4/l4_index>`

   mAP
      Mean Average Precision. The primary metric for evaluating object
      detectors. mAP\@0.5 uses a single IoU threshold; mAP\@0.5:0.95
      averages across thresholds for stricter evaluation. :doc:`L4 </lectures/lecture4/l4_index>` · :doc:`L5 </lectures/lecture5/l5_index>`

   Max Pooling
      Keeping only the largest value in each window. With 2 by 2 windows,
      each 2 by 2 block becomes its maximum, so the size halves: a 4 by 4
      patch becomes 2 by 2. It keeps "there is an edge in this area" and
      drops the exact pixel, so the network is less sensitive to small
      shifts. YOLOv8 shrinks its maps with stride-2 convolutions instead,
      and uses max pooling only in its SPPF block, with 5 by 5 windows.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Neck
      The middle part of a detector, between the backbone and the head.
      It mixes the feature maps of different sizes: a small map's cells
      respond to whole objects like a bus, and a big map's cells mark
      where its edges are. RT-DETR-L's neck adds a transformer layer.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Neuron
      The small piece every network is built from: a weighted sum of its
      inputs, plus a bias, passed through an activation function,
      :math:`y = \sigma(w_1 x_1 + w_2 x_2 + \dots + b)`. In the L4
      example, :math:`(R, G, B) = (20, 83, 152)` with
      :math:`w = (0.5, -0.2, 0.1)` and :math:`b = -5` (chosen for the
      example) gives a sum of 8.6, then 3.6 with the bias, and ReLU
      outputs 3.6. :doc:`L4 </lectures/lecture4/l4_index>`

   NMS
      Non-Maximum Suppression. A post-processing step that removes
      duplicate detections by suppressing overlapping bounding boxes
      with lower confidence. Not needed in DETR. :doc:`L4 </lectures/lecture4/l4_index>`

   Object Detection
      Given an image and a fixed set of :math:`C` classes, output a set
      of detections, one per object found. Each detection is a class, a
      confidence from 0 to 1, and a box
      :math:`b = (x_0, y_0, x_1, y_1)`, its top-left and bottom-right
      corners in pixels. The order of the detections means nothing, and
      their number changes from image to image. :math:`C` comes from the
      training data: 80 for COCO. Detection is classification plus
      localization, for every object.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Object Query
      In DETR and RT-DETR, one of a fixed set of guesses that the
      decoder turns into one answer each: one object, or none. Each
      query reads the encoder's output by cross-attention. DETR uses 100
      vectors learned in training. RT-DETR starts its 300 queries at the
      300 encoder cells that score highest as objects.
      :doc:`L4 </lectures/lecture4/l4_index>`

   One-Stage Detector
      A detector that predicts classes and boxes in one pass of the
      network, from every cell of its feature maps, then removes the
      duplicates with NMS. YOLO is the best-known family. YOLOv8s
      predicts at 6300 cells: 4800, 1200 and 300 on its stride 8, 16
      and 32 grids. Contrast Two-Stage Detector.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Padding
      A border of zeros around a convolution's input, written :math:`p`,
      so the filter can also be centered on the edge pixels. With kernel
      size :math:`k` and stride :math:`s`, the output size along one
      direction is :math:`\lfloor (\text{in} + 2p - k)/s \rfloor + 1`.
      YOLOv8s's first layer (:math:`k = 3`, :math:`s = 2`, :math:`p = 1`)
      turns 640 into 320 and 480 into 240.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Patch
      A small square of the image, cut on a fixed grid: in ViT,
      :math:`16 \times 16` pixels, so
      :math:`16 \times 16 \times 3 = 768` pixel values. A
      :math:`224 \times 224` image gives :math:`14 \times 14 = 196`
      patches. Detectors such as RT-DETR often use the cells of a CNN
      feature map instead. :doc:`L4 </lectures/lecture4/l4_index>`

   Perception
      The process by which an autonomous system transforms unstructured
      sensor data into a structured, semantic understanding of the
      surrounding environment. :doc:`L4 </lectures/lecture4/l4_index>` · :doc:`L5 </lectures/lecture5/l5_index>`

   Position Embedding
      A learned vector for each token position, added to the token, so
      the network knows where its patch was in the image. Without it,
      the encoder treats the tokens as a set: shuffle them and the
      outputs only shuffle. ViT-Base has 197, one per token, the class
      token included. :doc:`L4 </lectures/lecture4/l4_index>`

   Precision
      The fraction of detections that are correct: TP / (TP + FP).
      High precision means few false positives. :doc:`L4 </lectures/lecture4/l4_index>`

   Pretrained
      Trained first on a large, general image collection, then reused.
      Example: ImageNet's 1000-class set, 1.2 million training images.
      Both L4 detectors start from weights pretrained on COCO. See
      Fine-Tuning. :doc:`L4 </lectures/lecture4/l4_index>`

   Query, Key and Value
      The three vectors attention makes from each token, each by its
      own weight matrix set by training. The query :math:`q` is what
      the token looks for, the key :math:`k` is what it can offer, and
      the value :math:`v` is what it passes on if chosen. Each query
      scores every key with the dot product, divided by
      :math:`\sqrt{d}`, where :math:`d` is the vector length. Softmax
      turns the scores into weights, which average the values.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Recall
      The fraction of real objects that the detector successfully found:
      TP / (TP + FN). High recall means few missed detections. :doc:`L4 </lectures/lecture4/l4_index>`

   Receptive Field
      The patch of the input image that can affect one cell of a feature
      map. It grows with depth: each new layer adds its kernel size minus
      one, times the total stride of the layers before it. Through
      YOLOv8s's five stride-2, 3 by 3 layers it grows 3, 7, 15, 31, 63,
      so a cell of the stride-32 map sees at least 63 by 63 pixels.
      :doc:`L4 </lectures/lecture4/l4_index>`

   ReLU
      Rectified linear unit, :math:`\max(0, x)`: an activation function
      that keeps positive numbers and turns negative ones into zero. On
      the L4 bus image, edge responses of 414.7 and -9.0 become 414.7 and
      0: "edge here" and "nothing here".
      :doc:`L4 </lectures/lecture4/l4_index>`

   ResNet
      Residual Network (He et al., 2016). A CNN whose blocks add their
      input back to their output, :math:`y = F(x) + x` (a skip
      connection), so each block learns only a correction to its input.
      That made very deep networks trainable, and every transformer
      layer uses the same idea. :doc:`L4 </lectures/lecture4/l4_index>`

   Response
      The sum of the products of a filter's weights and the pixels
      under them: one number for one window. For a :math:`3 \times 3`
      filter :math:`w` on a window :math:`x`,
      :math:`r = \sum_{i=1}^{3} \sum_{j=1}^{3} w_{ij} x_{ij}`, with
      :math:`i` the row and :math:`j` the column. Large either way
      means an edge, and the sign gives its direction. Near 0 means no
      edge. With pixels from 0 to 255, L4's edge filter runs from -765
      to +765. :doc:`L4 </lectures/lecture4/l4_index>`

   RT-DETR
      Real-Time DETR. A transformer-based detector with an efficient
      hybrid encoder that achieves real-time speed competitive with YOLO
      while maintaining the NMS-free architecture. :doc:`L4 </lectures/lecture4/l4_index>`

   Self-Attention
      Attention in which the queries, keys and values all come from the
      same tokens: the image attends to itself. Used in the ViT encoder
      and in DETR's encoder. In DETR's decoder the queries also attend
      to each other this way, so one query can see that another has
      already taken an object. Contrast Cross-Attention.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Sigmoid
      :math:`1 / (1 + e^{-x})`: turns any number into one from 0 to 1.
      YOLOv8 scores each class on its own with a sigmoid, instead of one
      softmax over all classes. The man's raw person score of 2.056 gives
      a confidence of 0.887. :doc:`L4 </lectures/lecture4/l4_index>`

   Softmax
      Turns raw scores :math:`s_1, \dots, s_K`, one per class, into numbers
      that are positive and add to 1:
      :math:`p_i = e^{s_i} / (e^{s_1} + e^{s_2} + \dots + e^{s_K})`.
      Scores (2.0, 1.0, 0.1) for bus, person and car, chosen for the
      example, become 0.659, 0.242 and 0.099. The order stays the same.
      Attention uses it, and so does YOLOv8s on each side's 16 distance
      bins. YOLOv8 scores classes with a sigmoid instead.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Static Embedding
      An embedding that gives a piece of the input one vector, whatever
      surrounds it: the word "bank" gets the same vector in every
      sentence. ViT's patch embedding is static: a patch's vector
      depends only on its own pixels and its place. Contrast Contextual
      Embedding. :doc:`L4 </lectures/lecture4/l4_index>`

   Stride
      How many pixels a filter moves per step as it slides over its
      input, written :math:`s`. Stride 2 skips every other position, so
      the output is half the size: YOLOv8s's first layer turns a
      :math:`480 \times 640` input into a :math:`240 \times 320` map.
      YOLOv8s has five stride-2 layers, and :math:`2^5 = 32`, so its
      coarsest grid is :math:`15 \times 20` cells, one per
      :math:`32 \times 32` pixels. See Padding.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Time Budget
      How long the detector may take on one frame. A camera at 20 Hz
      sends a frame every :math:`1000/20 = 50` ms, and the detector
      shares that time with tracking, prediction and planning. With six
      cameras on one GPU, each frame gets :math:`50/6`, about 8 ms.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Token
      One piece of the input, turned into a vector of :math:`D`
      numbers. For an image, one embedded patch or one feature-map cell.
      In a language model, a word or part of a word, which is where the
      name comes from. ViT-Base on a :math:`224 \times 224` image has
      196 patch tokens plus the class token: 197.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Transfer Learning
      Starting from a pretrained network and fine-tuning it on your own
      data. See Pretrained and Fine-Tuning.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Transformer
      A neural network architecture (Vaswani et al., 2017) based on
      self-attention mechanisms that model relationships between all
      positions in a sequence simultaneously. Used in DETR, BEVFormer,
      and modern AV perception. :doc:`L4 </lectures/lecture4/l4_index>` · :doc:`L5 </lectures/lecture5/l5_index>`

   True Positive (TP)
      A detection that matches a not-yet-matched ground-truth box of its
      class, with IoU at least a threshold the evaluator sets, often
      0.5. Detections are matched from the most confident down, and
      each ground-truth box can be matched only once.
      :doc:`L4 </lectures/lecture4/l4_index>`

   Two-Stage Detector
      An older kind of detector that first proposes regions that may
      hold an object, then classifies each one. Faster R-CNN (Ren et
      al., 2015) is L4's example. Contrast One-Stage Detector.
      :doc:`L4 </lectures/lecture4/l4_index>`

   ViT
      Vision Transformer. A transformer architecture (Dosovitskiy et al.,
      2021) that splits images into patches and processes them as a
      sequence, applying self-attention for image classification. :doc:`L4 </lectures/lecture4/l4_index>`

   YOLO
      You Only Look Once (Redmon et al., 2016). The best-known family of
      one-stage detectors: one pass of the network predicts a class and
      a box at every grid cell, then NMS removes the duplicates. L4 uses
      YOLOv8s (2023, anchor-free, 44.9 mAP on COCO). YOLO26 (2026)
      drops NMS. :doc:`L4 </lectures/lecture4/l4_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-Ground-Truth" target="_blank" rel="noopener">Ground Truth</a> (L2), <a href="#term-Long-Tail-Scenarios" target="_blank" rel="noopener">Long-Tail Scenarios</a> (L1).</p>


.. _g-l5:

L5: Perception II, 3D Detection, BEV, Fusion & Tracking
=======================================================

.. glossary::

   ASPP
      Atrous Spatial Pyramid Pooling. The multi-scale context module in
      DeepLabv3+ that applies parallel dilated convolutions at several
      rates (e.g., 6, 12, 18) and pools at multiple scales, then
      concatenates the outputs. That captures objects at varying scales in
      a single forward pass. :doc:`L5 </lectures/lecture5/l5_index>`

   BEVFormer
      A transformer-based BEV construction method (Li et al., ECCV 2022)
      that uses learnable BEV queries with spatial cross-attention and
      temporal self-attention to build BEV features from multi-camera images. :doc:`L5 </lectures/lecture5/l5_index>`

   BEVFusion
      A multi-sensor BEV fusion framework that unifies camera and LiDAR
      features in a shared BEV space using learned attention-weighted
      aggregation. :doc:`L5 </lectures/lecture5/l5_index>`

   Cross-Attention Fusion
      A deep learning fusion approach that uses transformer cross-attention
      mechanisms to learn how features from one sensor modality should
      attend to features from another (e.g., camera features attending to
      LiDAR features in BEVFusion).
      :doc:`L5 </lectures/lecture5/l5_index>`

   Data Association
      The problem of deciding which incoming measurement corresponds to
      which existing track (or that it is a new object or clutter).
      Solved by nearest neighbor, Hungarian/GNN, JPDA, or MHT depending
      on the ambiguity tolerated.
      :doc:`L5 </lectures/lecture5/l5_index>`

   DeepLabv3+
      A semantic segmentation architecture (Chen et al., 2018) using atrous
      (dilated) convolutions and Atrous Spatial Pyramid Pooling (ASPP) to
      capture multi-scale context without reducing spatial resolution. :doc:`L5 </lectures/lecture5/l5_index>`

   DeepSORT
      Deep Simple Online and Realtime Tracking (Wojke et al., 2017).
      Extends SORT with a deep appearance descriptor (128-D embedding)
      for re-identification after occlusion. :doc:`L5 </lectures/lecture5/l5_index>`

   Dilated Convolution
      A convolution that inserts "holes" (zeros) between kernel weights,
      enlarging the receptive field without downsampling spatial resolution.
      Foundation of DeepLabv3+'s ASPP module. Also called *atrous*
      convolution. :doc:`L5 </lectures/lecture5/l5_index>`

   Early Fusion
      Combining raw measurements before anything interprets them.
      Preserves the most information, but demands accurate calibration
      and tight timing, moves large amounts of data, and lets one bad
      sensor affect everything. :doc:`L5 </lectures/lecture5/l5_index>`

   Global Nearest Neighbor
      GNN. Data association that
      solves a whole frame at once, choosing the set of pairings with the
      lowest total cost, usually with the Hungarian algorithm. Removes the
      order dependence that makes plain nearest-neighbor association
      unreliable.
      :doc:`L5 </lectures/lecture5/l5_index>`

   Height Map
      A grid seen from above that stores, in each cell, the height of the
      tallest LiDAR point in that cell. The L5 hands-on first drops the
      points inside the AV's footprint, because the lowest beams hit its
      own roof. :doc:`L5 </lectures/lecture5/l5_index>`

   Instance Segmentation
      A perception task that assigns each object a unique ID and
      pixel-level mask, distinguishing individual instances of the same
      class (e.g., car #1 vs. car #2). :doc:`L5 </lectures/lecture5/l5_index>`

   Intermediate Fusion
      Combining learned features from each sensor. The network can learn
      which sensor to trust in which conditions, at the cost of needing
      training data with every modality present, and of being hard to
      interpret or certify. :doc:`L5 </lectures/lecture5/l5_index>`

   IPM
      Inverse perspective mapping. Redrawing a camera image as the ground
      seen from above, by assuming everything in it lies on the road. It
      needs no learning and no depth sensor, and it is exact for lane
      markings on a flat road. Anything above the road breaks the
      assumption: in the L5 hands-on, buildings smear into long streaks
      pointing away from the AV. :doc:`L5 </lectures/lecture5/l5_index>`

   JPDA
      Joint Probabilistic Data Association. A probabilistic data
      association method for multi-target tracking in clutter that
      considers all possible measurement-to-track assignments weighted
      by their probabilities. :doc:`L5 </lectures/lecture5/l5_index>`

   L-Shape Fitting
      Fitting a rotated box to a cluster of LiDAR points seen from above,
      with no learning (Zhang et al., 2017). For each direction
      :math:`\theta` from 0 to 89 degrees, in steps of 1 degree, take the
      rectangle with those axes that just holds the points. Score it by
      the sum over points of :math:`1/\max(d, d_0)`, where :math:`d` is a
      point's distance to its nearest edge. The best direction gives the
      box. One sweep shows a rectangle, not which end is the front, so
      the heading is known only modulo 180 degrees.
      :doc:`L5 </lectures/lecture5/l5_index>`

   Late Fusion
      Combining finished per-sensor results such as tracks, object lists
      or pose estimates. Modular, testable and robust to a failed
      sensor, but information is discarded before the combination
      happens. This is what GP3 uses. :doc:`L5 </lectures/lecture5/l5_index>`

   Lift-Splat-Shoot (LSS)
      A camera-only BEV method (Philion and Fidler, NeurIPS 2020) in three
      stages. Lift: predict a depth distribution for each pixel and spread
      its feature over the depth bins, a frustum of features. Splat: drop
      the frustum points into BEV cells with the camera intrinsics and
      extrinsics and sum-pool them, which collapses the height. Shoot:
      score a fixed set of candidate ego trajectories on the BEV cost map
      and pick the best. Fully differentiable, with no depth labels.
      :doc:`L5 </lectures/lecture5/l5_index>`

   M-of-N
      The rule that promotes a tentative track to confirmed, requiring M
      detections within N frames. It stops clutter from being reported
      as a real object, at the cost of a short delay before a genuine
      object is confirmed. :doc:`L5 </lectures/lecture5/l5_index>`

   Mahalanobis Distance
      A distance metric that accounts for the covariance (uncertainty)
      of a distribution. Used in data association to determine whether a
      measurement is statistically consistent with a predicted track
      state. :doc:`L5 </lectures/lecture5/l5_index>`

   Mask R-CNN
      An instance segmentation model (He et al., 2017) that extends Faster
      R-CNN with a mask head predicting a binary segmentation mask for each
      detected bounding box, enabling pixel-level object delineation. :doc:`L5 </lectures/lecture5/l5_index>`

   Matching Cascade
      DeepSORT's name for matching the confirmed and coasting tracks to
      detections first, and the tentative tracks only to the detections
      left over. A new track has a large :math:`S`, so it looks close to
      everything. Without the cascade, GNN hands it an older track's
      detection whenever that lowers the total cost, and the object
      changes ID. In the L5 LiDAR runs, ID switches fell from 202 to 119
      with it. :doc:`L5 </lectures/lecture5/l5_index>`

   MHT
      Multiple Hypothesis Tracking. A data association method that
      maintains a tree of hypotheses for measurement-to-track
      assignments, deferring hard decisions to resolve ambiguity over
      time. :doc:`L5 </lectures/lecture5/l5_index>`

   mIoU
      Mean intersection over union, the usual score for segmentation.
      For each class :math:`c`, count pixels: TP (truth :math:`c` and
      network :math:`c`), FP (network :math:`c`, truth not) and FN
      (truth :math:`c`, network not). Then
      :math:`\mathrm{IoU}(c) = TP/(TP + FP + FN)`: the pixels both call
      :math:`c` over the pixels either calls :math:`c`. mIoU is the mean
      over the classes. In the L5 hands-on, SegFormer-B0 scores 0.339 to
      0.408 on CARLA over three runs.
      :doc:`L5 </lectures/lecture5/l5_index>`

   MOTA
      Multi-Object Tracking Accuracy. A tracking metric computed as
      :math:`1 - (FN + FP + IDSW) / GT`, penalizing false negatives,
      false positives, and identity switches. Range: :math:`(-\infty, 1]`. :doc:`L5 </lectures/lecture5/l5_index>`

   Multi-Object Tracking (MOT)
      The task of maintaining consistent identity for detected objects
      across consecutive frames. Methods: SORT, DeepSORT, ByteTrack,
      transformer-based MOT. :doc:`L5 </lectures/lecture5/l5_index>`

   NDS
      nuScenes Detection Score. A composite ranking metric for 3D object
      detection on nuScenes, combining mAP with five true-positive error
      metrics (translation, scale, orientation, velocity, attribute). :doc:`L5 </lectures/lecture5/l5_index>`

   nuScenes
      The standard benchmark dataset for BEV perception evaluation
      (Caesar et al., 2020). Detections are scored with mAP and the NDS
      composite score. The L5 CARLA hands-on grades its boxes with the
      nuScenes definitions. :doc:`L5 </lectures/lecture5/l5_index>`

   Occupancy Grid
      A grid seen from above in which every cell is free, occupied or
      unknown. The L5 ``lidar_bev`` node builds it from the LiDAR, along
      rays 1 degree apart: free up to the farthest return, occupied where
      a point is 0.3 to 2.5 m above the ground, unknown behind the
      nearest obstacle (Autoware's three steps). It uses no learning.
      Compare Occupancy Network (3D).
      :doc:`L5 </lectures/lecture5/l5_index>`

   Occupancy Network (3D)
      A perception architecture that predicts the semantic state of every
      voxel in a 3D volume around the vehicle, capturing arbitrary geometry
      beyond what bounding boxes can represent. Methods named in L5:
      MonoScene and TPVFormer. Occ3D is the benchmark.
      :doc:`L5 </lectures/lecture5/l5_index>`

   Panoptic Segmentation
      A perception task that combines semantic segmentation (labeling
      "stuff" like road, sky) with instance segmentation (identifying
      individual "things" like cars, pedestrians). :doc:`L5 </lectures/lecture5/l5_index>`

   PointPainting
      A fusion method (Vora et al., CVPR 2020) that projects every LiDAR
      point into the camera image and appends the segmentation network's
      class scores at that pixel to the point. The L5 ``seg_lidar`` node
      keeps only the winning class. The LiDAR and the camera sit in
      different places, so a point the camera cannot see, behind a car,
      still lands on the car's pixels and gets the class "car".
      :doc:`L5 </lectures/lecture5/l5_index>`

   SegFormer
      A semantic segmentation network (Xie et al., NeurIPS 2021): a
      transformer encoder, with attention between image patches as in
      L4's ViT, then a small decoder that gives 19 scores per pixel, one
      per class. The L5 hands-on runs SegFormer-B0 trained on Cityscapes,
      photos of German streets, not CARLA. Its training labels have no
      lane-marking class, so it cannot find lane lines.
      :doc:`L5 </lectures/lecture5/l5_index>`

   Semantic Segmentation
      A perception task that assigns a class label to every pixel in an
      image (e.g., road, sidewalk, vehicle) without distinguishing
      individual instances. :doc:`L5 </lectures/lecture5/l5_index>`

   SORT
      Simple Online and Realtime Tracking (Bewley et al., 2016). A
      minimal, efficient multi-object tracker using a Kalman filter for
      state prediction and the Hungarian algorithm for IoU-based data
      association. :doc:`L5 </lectures/lecture5/l5_index>`

   Track Lifecycle
      The states a track passes through: tentative, confirmed, coasting
      and deleted. Track identity must not depend on classification,
      which is the architectural lesson of the Tempe crash. :doc:`L5 </lectures/lecture5/l5_index>`

   U-Net
      An encoder-decoder segmentation architecture (Ronneberger et al.,
      2015) with skip connections that concatenate encoder features with
      decoder features at matching resolutions, preserving fine spatial
      detail for pixel-precise segmentation. :doc:`L5 </lectures/lecture5/l5_index>`

   Voxel
      A volumetric pixel: a discrete cell in a 3D grid. Used to
      represent point clouds (voxelization), BEV features, and 3D
      occupancy maps. Voxel size determines the trade-off between
      resolution and computational cost. :doc:`L5 </lectures/lecture5/l5_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-BEV" target="_blank" rel="noopener">BEV</a> (L4), <a href="#term-Chi-Square-Gate" target="_blank" rel="noopener">Chi-Square Gate</a> (L3), <a href="#term-Gating" target="_blank" rel="noopener">Gating</a> (L3), <a href="#term-Hungarian-Algorithm" target="_blank" rel="noopener">Hungarian Algorithm</a> (L4), <a href="#term-Kalman-Filter" target="_blank" rel="noopener">Kalman Filter</a> (L3), <a href="#term-mAP" target="_blank" rel="noopener">mAP</a> (L4), <a href="#term-Perception" target="_blank" rel="noopener">Perception</a> (L4), <a href="#term-Transformer" target="_blank" rel="noopener">Transformer</a> (L4).</p>


.. _g-l6:

L6: Localization and SLAM
=========================

.. glossary::

   Absolute Pose Error (APE)
      At each time step, the distance from the estimated position to the
      true one (its position part). A run is summarized by the RMSE of
      those distances: square them, average, take the root. In L6's
      example, chosen distances of 0.3, 0.4, 1.2 and 0.5 m give an RMSE
      of 0.70 m, against a plain average of 0.60 m: squaring weighs the
      one bad step more. Only a run with ground truth, such as a CARLA
      drive, can be scored this way. :doc:`L6 </lectures/lecture6/l6_index>`

   Alert Limit
      "The largest position error allowable for safe operation" (Zhu et
      al., 2018). For a car on a local street, L6 takes the 0.29 m bound
      of Reid et al. (2019). If the protection level is above the alert
      limit, the localizer warns: the pose cannot be used for lane-level
      driving now. See Protection Level. :doc:`L6 </lectures/lecture6/l6_index>`

   Error Bound
      "The allowable maximum position error of the vehicle to ensure it is
      within the lane" (Reid et al., 2019), which the paper calls the alert
      limit. The error may pass it at most once in :math:`10^8` hours of
      driving. On a local street: 0.29 m, from a 3.0 m lane, a car 2.1 m
      wide and 5.8 m long, and 0.5 degrees of heading error. See Alert
      Limit. :doc:`L6 </lectures/lecture6/l6_index>`

   False Alarm (Integrity)
      A good update that the NIS gate rejects. In L6's example, a scan
      full of parked trucks the map does not have matches badly, and the
      filter drops a pose that was right. The cost: the filter coasts on
      dead reckoning a little longer. An overconfident filter makes false
      alarms. Contrast Missed Fault. :doc:`L6 </lectures/lecture6/l6_index>`

   GNSS Outage
      A stretch with no GNSS fixes. Tall buildings hide most satellites,
      and with too few in view the receiver gives a poor fix, or none.
      The AV knows: the fixes stop. Contrast Multipath, where a wrong fix
      looks normal. L6's recorded drive has no fixes for 400 m (34.2 s to
      89.0 s), which stands in for a street between tall buildings. :doc:`L6 </lectures/lecture6/l6_index>`

   Gyro
      Short for gyroscope: one of the IMU's six sensors. It measures how
      fast the AV turns about one axis, in radians per second. L6 uses the
      gyro about the vertical axis; its output is the yaw rate. See IMU. :doc:`L6 </lectures/lecture6/l6_index>`

   ICP
      Iterative Closest Point. An algorithm for aligning two point clouds
      by iteratively finding closest-point correspondences and minimizing
      the alignment error. Core algorithm for scan matching in SLAM and
      LiDAR odometry. :doc:`L6 </lectures/lecture6/l6_index>`

   Integrity
      "A measure of trust that can be placed in the correctness of the
      information supplied by a navigation system", including "the
      ability of the system to provide timely warnings to users when the
      system should not be used" (Zhu et al., 2018). It has two halves:
      be right, and when you might be wrong, say so in time. See Alert
      Limit and Protection Level. :doc:`L6 </lectures/lecture6/l6_index>`

   LiDAR Odometry
      Estimating ego-motion by matching consecutive LiDAR scans using
      algorithms like ICP or feature-based methods (LOAM). More robust
      than visual odometry in low-light and textureless environments. :doc:`L6 </lectures/lecture6/l6_index>`

   Likelihood Field
      MCL's score for one scan point, placed in the map where a particle
      says the car is. A point on a wall is likely; a point in empty
      space, far from any wall, is unlikely. The score is a bell curve in
      the distance to the nearest map point, plus a small constant, so a
      point that hits a parked car the map lacks does not zero the weight
      of a good particle. :doc:`L6 </lectures/lecture6/l6_index>`

   LOAM
      LiDAR Odometry and Mapping. A foundational LiDAR SLAM system that
      separates high-frequency odometry (edge and planar feature matching)
      from low-frequency mapping for real-time operation. :doc:`L6 </lectures/lecture6/l6_index>`

   Localization Pass
      The second of L6's two drives on one route. It drives the route
      again, and every method must find the pose from its sensors alone,
      never from the true pose. See Mapping Pass. :doc:`L6 </lectures/lecture6/l6_index>`

   Loop Closure
      Detection of a previously visited location during SLAM, used to
      correct accumulated drift by adding a constraint in the pose graph.
      Methods include scan context, visual bag-of-words, and neural
      descriptors. :doc:`L6 </lectures/lecture6/l6_index>`

   Map Frame
      A frame fixed to the ground: :math:`x` east, :math:`y` north, in
      meters, from a chosen origin. It is used to store the HD map, place
      GNSS fixes, plan the route, keep tracked objects over time and share
      positions over V2X. Readings taken at different times,
      or by different AVs, line up only in a frame that does not move, so
      the AV's pose is given in it. CARLA's :math:`y` points the other way,
      so L6's recorded drive flips it. Contrast Vehicle Frame. :doc:`L6 </lectures/lecture6/l6_index>` · L7

   Mapping Pass
      The first of L6's two drives on one route: the car records LiDAR
      scans at known poses, and the scans become the map. In CARLA the
      poses are the true ones; a fleet does the same with a surveyed
      mapping car. See Localization Pass. :doc:`L6 </lectures/lecture6/l6_index>`

   Missed Fault
      A bad update that the NIS gate accepts. In L6's example (numbers
      chosen), a multipath fix 3 m off arrives after the outage, while the
      filter's covariance :math:`P` is large. So the innovation covariance
      :math:`S` is large too, the NIS stays small, and the filter moves
      3 m the wrong way. An underconfident filter misses faults. Contrast
      False Alarm (Integrity). :doc:`L6 </lectures/lecture6/l6_index>`

   NDT
      Normal Distributions Transform. A point cloud registration method
      that represents clouds as a grid of Gaussian distributions.
      Used in Autoware for LiDAR-based localization. Faster than ICP
      for large-scale matching. :doc:`L6 </lectures/lecture6/l6_index>`

   Pose
      Where the AV is in the world: :math:`(x, y, \theta)`, where the
      vehicle frame's origin sits in the map frame, and :math:`\theta`,
      the angle from the map's :math:`x` axis to the AV's :math:`x` axis,
      counterclockwise. A localizer returns the pose and how sure it is,
      a covariance. :doc:`L6 </lectures/lecture6/l6_index>` · L7

   Pose Graph
      The graph that graph-based SLAM keeps. Each node is one pose of
      the AV, kept with the scan taken there. An odometry edge is the
      measured motion between two poses in a row, from the wheels, the
      gyro or scan matching. A loop closure edge comes from ICP between a
      new scan and an old one from the same place: the motion between two
      poses far apart in time. Solving the graph finds the poses that
      disagree least with all edges, each weighted by how sure it is
      (Grisetti et al., 2010). See Pose Graph Optimization. :doc:`L6 </lectures/lecture6/l6_index>`

   Pose Graph Optimization
      The SLAM backend formulation that represents the robot trajectory
      as a graph of poses (nodes) and relative constraints (edges), then
      optimizes all poses jointly to minimize constraint errors. :doc:`L6 </lectures/lecture6/l6_index>`

   Protection Level
      "A statistical error bound computed so as to guarantee that the
      probability of the absolute position error exceeding the said
      number is smaller than or equal to the target integrity risk" (Zhu
      et al., 2018). The localizer computes it from its own covariance
      and error models. If it is above the alert limit, the localizer
      warns. See Alert Limit. :doc:`L6 </lectures/lecture6/l6_index>`

   RTK
      Real-time kinematic: "a differential GNSS technique" (Navipedia).
      A base station on a surveyed point knows its own error and sends it
      to the rover, the receiver on the car, which subtracts it. The
      errors both receivers share, such as the satellite clocks and the
      atmosphere, cancel. RTK also measures the carrier wave itself, not
      only the timing code, and reaches "a few centimetres" near a base
      station. It cannot cancel errors at the car alone, such as
      multipath; it stops when the sky is blocked; and farther from the
      base, less of the error is shared. :doc:`L6 </lectures/lecture6/l6_index>`

   RTK-GPS
      Real-time kinematic GPS. See RTK, the name L6 uses: the technique
      works with any GNSS, not only GPS. :doc:`L6 </lectures/lecture6/l6_index>`

   Scan Matching
      Aligning a new LiDAR scan to a previous scan or map by finding the
      rigid transformation that minimizes inter-point distance. Algorithms
      include ICP, NDT, and feature-based variants. It is the workhorse of
      LiDAR localization and SLAM. :doc:`L6 </lectures/lecture6/l6_index>`

   SLAM
      Simultaneous Localization and Mapping. The problem of building a
      map of an unknown environment while simultaneously tracking the
      agent's pose within it. Comprises a frontend (scan matching,
      feature extraction) and backend (pose graph optimization, loop
      closure). :doc:`L6 </lectures/lecture6/l6_index>`

   Vehicle Frame
      A frame fixed to the AV: :math:`x` forward, :math:`y` to the left.
      It is used to describe what the sensors measure, relative to the AV
      (the LiDAR says "a wall 8 meters to my left", not "a wall at 120 meters
      north"), and to steer and set the speed. Contrast Map Frame. :doc:`L6 </lectures/lecture6/l6_index>`

   Visual Odometry
      Estimating camera ego-motion by tracking visual features across
      consecutive frames. Methods include feature-based (ORB-SLAM) and
      direct (DSO) approaches. Provides drift-prone but high-frequency
      relative pose updates. :doc:`L6 </lectures/lecture6/l6_index>`

   Visual SLAM
      Visual odometry plus a map of the features it saw, so a place seen
      again can correct the drift. :doc:`L6 </lectures/lecture6/l6_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-Dead-Reckoning" target="_blank" rel="noopener">Dead Reckoning</a> (L3), <a href="#term-EKF" target="_blank" rel="noopener">EKF</a> (L3), <a href="#term-Extended-Kalman-Filter" target="_blank" rel="noopener">Extended Kalman Filter</a> (L3), <a href="#term-GNSS" target="_blank" rel="noopener">GNSS</a> (L2), <a href="#term-HD-Map" target="_blank" rel="noopener">HD Map</a> (L2), <a href="#term-IMU" target="_blank" rel="noopener">IMU</a> (L2), <a href="#term-Kalman-Filter" target="_blank" rel="noopener">Kalman Filter</a> (L3), <a href="#term-Kidnapped-Robot-Problem" target="_blank" rel="noopener">Kidnapped Robot Problem</a> (L3), <a href="#term-MCL" target="_blank" rel="noopener">MCL</a> (L3), <a href="#term-Multipath" target="_blank" rel="noopener">Multipath</a> (L2), <a href="#term-Particle-Filter" target="_blank" rel="noopener">Particle Filter</a> (L3).</p>


.. _g-l7:

L7: Route Planning
==================

.. glossary::

   A* Search
      A search that finds the cheapest route through a graph. You know it
      from the planning course; L7 recaps it in its appendix. Each node
      :math:`n` keeps :math:`g(n)`, the cost of the cheapest route from the
      start found so far. A* takes the open node (reached, not yet taken)
      with the lowest :math:`f = g + h`, where :math:`h` is a heuristic, and
      stops when it takes the goal. With :math:`h = 0` at every node, A* is
      Dijkstra. On Town01's waypoint graph, with distance costs, A* took 196
      nodes for L7's trip where Dijkstra took 543; both found the same
      260.6 m route. GP4's planner searches with A*. See Heuristic and
      Admissible Heuristic. :doc:`L7 </lectures/lecture7/l7_index>` · :doc:`L9 </lectures/lecture9/l9_index>`

   Admissible Heuristic
      A heuristic :math:`h` that never overestimates: for every node
      :math:`n`, :math:`h(n)` is no more than the true cost of the cheapest
      route from :math:`n` to the goal. With an admissible :math:`h`, A*
      returns a cheapest route, if it may take a node again when it finds a
      cheaper way to it. For distance costs, the straight line to the goal is
      admissible: no road is shorter than the straight line. For travel-time
      costs, :math:`h` must be in seconds too: the straight line divided by
      the top speed, 11.18 m/s in Town01. :doc:`L7 </lectures/lecture7/l7_index>`

   Carriageway
      "Part of the road intended mainly for the movement of road vehicles"
      (Glossary for Transport Statistics, 2019). Shoulders and parking are
      not part of it. On Town01's road 25, the carriageway is the two
      driving strips, 4.0 m each, so 4.0 + 4.0 = 8.0 m. The 4.0 m sidewalks
      and the 0.3 m shoulders are part of the road, not of the carriageway. :doc:`L7 </lectures/lecture7/l7_index>`

   Configuration Space
      The set of all configurations of the AV, written :math:`X`. LaValle
      (2006) calls it "a set of possible transformations that could be
      applied to the robot". For a car, one configuration is the position of
      one point on the car and its heading, :math:`(x, y, \theta)` (Paden et
      al., 2016). At L7's start, :math:`(x, y)` = (133.6, −129.4) m is the
      AV's base link, and :math:`\theta` = 180°, measured counterclockwise
      from east, so the AV faces west. :doc:`L7 </lectures/lecture7/l7_index>` · :doc:`L9 </lectures/lecture9/l9_index>`

   Consistent Heuristic
      A heuristic :math:`h` with :math:`h(n) \le \text{cost}(n, m) + h(m)`
      for every edge from :math:`n` to :math:`m`, and :math:`h = 0` at the
      goal. A consistent :math:`h` is also admissible. With it, a node that
      A* takes already has its final cost, as in Dijkstra. The straight line
      to the goal is consistent. :doc:`L7 </lectures/lecture7/l7_index>`

   Curvature
      How sharply a line or a lane bends, written :math:`\kappa`, in 1/m. A
      curve of radius :math:`r` has :math:`|\kappa| = 1/r`, so a tight curve
      has a large curvature. In OpenDRIVE, an arc has a constant curvature:
      positive is a left curve, negative a right curve. Road 312, L7's right
      turn at intersection 1, has an arc of curvature 0.1304 per meter, so
      its reference line's radius is 1 / 0.1304 = 7.67 m. L7's edge costs
      compute each edge's curvature as its change of heading, in radians,
      divided by its length: from two waypoints on road 312's lane,
      :math:`r` = 1.474 / 0.2607 = 5.65 m. :doc:`L7 </lectures/lecture7/l7_index>`

   Dijkstra
      A search that finds the cheapest route through a graph (Dijkstra,
      1959). You know it from the planning course; L7 recaps it in its
      appendix. It always takes the open node with the lowest cost so far,
      :math:`g`, and treats that cost as final. It is sure to find the
      cheapest route if no edge cost is negative. Dijkstra is A* with :math:`h = 0` at every node.
      Autoware's route search is Dijkstra, in the Lanelet2 map library. :doc:`L7 </lectures/lecture7/l7_index>` · :doc:`L9 </lectures/lecture9/l9_index>`

   Directed Graph
      A set of nodes and a set of edges, each edge an ordered pair (from, to)
      with a cost. An edge can be followed only from its first node to its
      second. L7's graph of the roads is directed because the AV cannot drive
      against its lane. See Waypoint Graph. :doc:`L7 </lectures/lecture7/l7_index>`

   Edge Cost
      The number a route search adds up along a route; the search keeps the
      route with the smallest total. L7 sets the cost of an edge in three
      ways: its length (distance, for the shortest route), the time to drive
      it (travel time, for the fastest route), or its length plus a penalty
      on the edge that starts a left turn. A search uses one cost. No cost
      may be negative: to favor a road, give it a smaller positive cost. See
      Travel Time and Left-Turn Penalty. :doc:`L7 </lectures/lecture7/l7_index>`

   Heuristic
      Written :math:`h(n)`: an estimate of the cost from node :math:`n` to
      the goal, in the same units as the edge costs, computed without
      searching. A* adds it to the cost so far. For distance costs, L7 uses
      the straight line to the goal, 141.9 m from the start. See Admissible
      Heuristic. :doc:`L7 </lectures/lecture7/l7_index>`

   Hysteresis
      A rule that waits before switching back. In L7's re-planning example,
      a detector reports an obstacle at some checks and misses it at others
      (a pattern chosen for the example). A planner that takes the detour at
      every check that sees the obstacle, and goes back at every check that
      does not, changes the route 5 times in 4.5 s. With hysteresis (take the
      detour at the first check that sees it, go back only at the third
      check in a row without it; 3 is chosen), the route changes once. :doc:`L7 </lectures/lecture7/l7_index>`

   Junction
      In OpenDRIVE and CARLA, an intersection, and the element of the map
      file that lists which lane leads to which there. Each connection names
      an incoming road, a connecting road (a short road inside the junction,
      such as one turn) and the lanes it links. In Town01, junction 332 lets
      road 25's lane −1 go on into road 333 (a right turn) or road 339 (a
      left turn). Only the connections the file lists become edges of the
      routing graph, so a move the file does not list, such as a U-turn, is
      never on a route. :doc:`L7 </lectures/lecture7/l7_index>`

   Lane
      "One of the longitudinal strips into which a carriageway is divisible,
      whether or not defined by longitudinal road markings, which is wide
      enough for one moving line of motor vehicles other than motor cycles"
      (Glossary for Transport Statistics, 2019). Longitudinal means along the
      road, the way the traffic moves. Every road outside the intersections
      in Town01 has one 4.0 m lane each way. :doc:`L7 </lectures/lecture7/l7_index>`

   Lane Change Edge
      An edge of the routing graph that moves the AV to the lane beside it,
      from a waypoint to the waypoint two nodes ahead in that lane. It is one of three
      kinds of edge, with lane follow (to the next waypoint in the same lane)
      and through an intersection. Each CARLA waypoint says to which side an
      AV may change lanes there (``NONE``, ``Left``, ``Right`` or ``Both``);
      L7's graph adds lane change edges only between lanes that drive the
      same way, where the waypoint's ``lane_change`` field allows it. On
      Town03's road 4, the map allows a move from lane −1 into the center
      lane, but that lane has no waypoints, so the graph has no edge for it.
      The waypoint graph with these edges is the routing graph. Town01 needs
      none. In Town03, an AV in the right lane of road
      4 needs one to turn left at junction 238. :doc:`L7 </lectures/lecture7/l7_index>`

   Lanelet
      "A Lanelet represents one atomic section of a lane. Atomic means that
      along a Lanelet, traffic rules (including possible lane changes to
      other Lanelets) do not change" (Lanelet2 documentation). A lanelet has
      exactly one left and one right linestring, its two borders; together
      they form its drivable area. See Lanelet2. :doc:`L7 </lectures/lecture7/l7_index>`

   Lanelet2
      A map framework (Poggenhans et al., 2018) that builds a map from
      lanelets: each lane by its two borders, instead of an offset from a
      road's reference line as in OpenDRIVE. Traffic rules are regulatory
      elements that the lanelets refer to. Autoware's map must be in Lanelet2
      format. For routing, OpenDRIVE and Lanelet2 give the same graph; L7 and
      CARLA use OpenDRIVE. :doc:`L7 </lectures/lecture7/l7_index>`

   Left-Turn Penalty
      An edge cost: the edge's length in meters, plus :math:`P` meters on the
      edge that starts a left turn. To the search, every left turn looks like
      :math:`P` extra meters of road. L7's example chooses :math:`P` = 30 m:
      a route with no left turn then beats one with a left turn if it is less
      than 30 m longer. A left turn crosses oncoming traffic, so a planner may
      avoid it. :doc:`L7 </lectures/lecture7/l7_index>`

   Maneuver
      The move the AV makes at an intersection on its route: turn left, turn
      right or go straight on. Between intersections, the AV follows its
      lane. L7 labels each intersection by how much the heading turns in it:
      more than 30° left is a left turn, more than 30° right a right turn,
      less is straight on (30° is chosen). L7's route is four maneuvers: right
      at 1, right at 3, left at 5 and right at 6. L9's motion planning needs
      them besides the waypoints. :doc:`L7 </lectures/lecture7/l7_index>`

   Merge (Graph)
      A node of the waypoint graph where two lanes from an intersection join
      one lane, so two edges arrive at it. Contrast Split (Graph). :doc:`L7 </lectures/lecture7/l7_index>`

   OpenDRIVE
      The map format CARLA uses, a standard of ASAM: "a common base for
      describing road networks with extensible markup language (XML) syntax,
      using the file extension xodr". Town01's map is the file
      ``Town01.xodr``. Each road is drawn along a reference line, its lanes
      are numbered out from that line, and its junctions list which lane
      leads to which. :doc:`L7 </lectures/lecture7/l7_index>`

   Path
      Where the AV goes: a chain of configurations :math:`(x, y, \theta)`,
      with no times. Formally, a continuous function :math:`\sigma(\alpha)`
      from :math:`[0, 1]` to the configuration space :math:`X`, with
      :math:`\alpha` from 0 at the start to 1 at the goal (Paden et al.,
      2016). L9 plans it. In route planning, a path in a graph is a chain of
      edges; and GP4 calls the route's waypoints the path, because it
      publishes them as a ``nav_msgs/Path`` message. See Trajectory. :doc:`L7 </lectures/lecture7/l7_index>`

   Reference Line
      In OpenDRIVE, the line the map file draws a road along, made of
      pieces: lines, arcs and spirals (Town01 uses only lines and arcs). The
      road's lanes are numbered out from it: positive on its left, negative
      on its right. Road 25's reference line starts at (156.07, −11.02) m,
      points south (heading −1.572 rad) and is 35.18 m long. :doc:`L7 </lectures/lecture7/l7_index>`

   Road
      "Line of communication (travelled way) open to public traffic,
      primarily for the use of road motor vehicles, using a stabilized base
      other than rails or air strips" (Glossary for Transport Statistics,
      2019). Roads also cover junctions and crossings, so in CARLA an
      intersection is made of roads too: 96 of Town01's 122 roads are short
      roads inside its 12 intersections. Road 25 is 35.18 m long, between two
      intersections. :doc:`L7 </lectures/lecture7/l7_index>`

   Road Network
      "All roads in a given area" (Glossary for Transport Statistics, 2019).
      Town01's road network is its 122 roads: 26 between intersections and
      96 inside the 12 intersections. Route planning searches it. :doc:`L7 </lectures/lecture7/l7_index>`

   Route
      "The route is made of a sequence of lanes on a static map" (Autoware's
      mission planner). A static map is made before the drive, like
      ``Town01.xodr``. L7's route is 9 lanes and 260.6 m long; it turns right
      at intersection 1, right at 3, left at 5 and right at 6. The planner
      hands it on as waypoints along those lanes, about one every 2 m, 130 in
      all. A route says which lanes; a path and a trajectory say how the AV
      moves along them. :doc:`L7 </lectures/lecture7/l7_index>`

   Route Planning
      Choosing a route through the road network, from the AV's current
      position to the destination. Paden et al. (2016) make it a graph
      problem: with the road network as a directed graph whose edge weights
      are the cost of each road segment, it is "the problem of finding a
      minimum-cost path". In GP4 it is one ROS 2 node. It reads the AV's pose,
      the objects on the road, the map and a goal point, and writes the route
      as waypoints. :doc:`L7 </lectures/lecture7/l7_index>`

   Routing Graph
      The waypoint graph with lane change edges added where the map allows
      them, in L7's pipeline from the map file to edge costs. Once every edge
      has a cost, it is the weighted graph the search runs on. Town01 has no
      lane change edges, so its routing graph is its waypoint graph: 3107
      nodes and 3143 edges. See Waypoint Graph, Lane Change Edge and Weighted
      Graph. :doc:`L7 </lectures/lecture7/l7_index>`

   Segment
      One lane of one road, in driving order. CARLA cuts a lane where it
      leads to more than one lane, and where the file starts a new road.
      ``get_topology()`` returns each segment as two waypoints: its start,
      and an end that can be reached. Town01 has 124 segments, returned as
      160 waypoint pairs, one pair per segment and way out. :doc:`L7 </lectures/lecture7/l7_index>`

   Split (Graph)
      A node of the waypoint graph where a lane meets an intersection and the
      AV can go two ways, so two edges leave it. Town01 has 36 splits: 12
      intersections with 3 roads into each. Contrast Merge (Graph). :doc:`L7 </lectures/lecture7/l7_index>`

   Successor
      A node that one of a node's edges leads to. In the waypoint graph, most
      nodes have one successor; a split has two. :doc:`L7 </lectures/lecture7/l7_index>`

   Toy Graph
      L7's small graph for searching by hand. Town01's waypoint graph has
      3107 nodes, too many to follow a search by hand, so the toy graph keeps
      S (the trip's start), G (its goal) and seven Town01 intersections,
      joined by the roads between them. Each edge stands for a street's two
      lanes, one each way, with their average length in whole meters along
      the lane. L7's route costs 41 + 75 + 64 + 53 + 40 = 273 m on it, 12.4 m
      more than the 260.6 m on the waypoint graph, because it measures to
      each intersection's center. GP4 searches the full waypoint graph
      instead. :doc:`L7 </lectures/lecture7/l7_index>`

   Trajectory
      A path with times: where the AV is at each moment. Formally, "a
      time-parametrized function :math:`\pi(t)\colon [0, T] \to X`
      prescribing the evolution of the configuration of the vehicle in
      time", where ":math:`T` is the planning horizon" (Paden et al., 2016).
      In L7's example, with speeds chosen for the example, from rest to
      rest, the AV reaches the goal at :math:`T` = 45.9 s. L10 follows a
      trajectory. :doc:`L7 </lectures/lecture7/l7_index>`

   Travel Time
      An edge cost: the time the AV needs for the edge, its length divided by
      a speed worked out from the map before the drive, the speed limit or
      less in a turn. A 100 m edge costs 100 / 11.18 = 8.9 s at 25 mph
      (11.18 m/s). In a curve of radius :math:`r`, the top speed is
      :math:`\sqrt{a_{\mathrm{lat}}\, r}`, where :math:`a_{\mathrm{lat}}` is
      the limit on sideways acceleration (2.0 m/s², chosen for L7's
      example). In Town01's median left turn (:math:`r` = 11.5 m), the top
      speed is √(2.0 × 11.5) = 4.80 m/s, so a meter of it takes about
      11.18 / 4.80 = 2.3 times as long as a straight meter. On L7's trip,
      travel time picks a route 6.3 m longer but 3.3 s faster than distance. :doc:`L7 </lectures/lecture7/l7_index>`

   Waypoint Graph
      The directed graph built from CARLA's waypoints: a node every 2 m along
      each segment, and an edge from each node to the next one along its
      lane, with the length between them. Measured on Town01: 3107 nodes and
      3143 edges, one edge out of each node and two out of each of the 36
      splits. :doc:`L7 </lectures/lecture7/l7_index>`

   Weighted Graph
      The routing graph with a cost, a number, on every edge. A route search
      adds the costs up along a route and keeps the route with the smallest
      total. See Edge Cost. :doc:`L7 </lectures/lecture7/l7_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-Base-Link" target="_blank" rel="noopener">Base Link</a> (L3), <a href="#term-HD-Map" target="_blank" rel="noopener">HD Map</a> (L2), <a href="#term-Map-Frame" target="_blank" rel="noopener">Map Frame</a> (L6), <a href="#term-Point-Cloud" target="_blank" rel="noopener">Point Cloud</a> (L2), <a href="#term-Pose" target="_blank" rel="noopener">Pose</a> (L6), <a href="#term-Waypoint" target="_blank" rel="noopener">Waypoint</a> (L2).</p>


.. _g-l8:

L8: Trajectory Prediction and Behavior Modeling
===============================================

.. glossary::

   ADE
      Average displacement error: the displacement error averaged over every
      predicted time (Chang et al., 2019; Wilson et al., 2021). L8's CV
      prediction for car A is off by 0.52, 1.50, 2.58, 6.01 and 12.35 m at 1
      to 5 s, so over those five times its ADE is 22.96 / 5 = 4.59 m; over
      all 50 predicted times, every 0.1 s, it is 3.37 m. See FDE. :doc:`L8 </lectures/lecture8/l8_index>`

   Behavior Model
      A model of how a road user decides what to do and reacts to others:
      what it means to do next (its intent), how it follows the car ahead (the
      IDM), and when it accepts a gap. L8's Other Drivers section is the
      behavior modeling of the lecture's title; Lefèvre et al. (2014) call
      these models interaction-aware. :doc:`L8 </lectures/lecture8/l8_index>`

   Calibration (Prediction)
      A predictor is calibrated when, of all the futures it gives a
      probability :math:`p`, a fraction :math:`p` comes true (Guo et al.,
      2017): of 100 modes given 0.8, about 80 should be the true path. On
      L8's test set, the modes given 0.7 to 0.9 (0.810 on average) came true
      0.729 of the time. Counted by drive, chance alone moves the 0.729 by
      about 0.06, so the gap, 0.081, cannot show that the predictor is too
      sure there. Not the sensor
      Calibration of L2. :doc:`L8 </lectures/lecture8/l8_index>`

   Constant Velocity (CV)
      A physics model of motion: the road user keeps the velocity it has now,
      :math:`x(h) = x_0 + v_x h` and :math:`y(h) = y_0 + v_y h`, where
      :math:`h` is the horizon. L5's tracker uses it for one 0.1 s step. In
      L8, CV predicts car A, which brakes for a left turn, straight on past
      the junction: 12.35 m off after 5 s. On the test set, its mean error
      stays under 2 m up to 3.5 s with no turn ahead, and passes 2 m at 1.3 s
      with one. So it is trusted only for short horizons with no maneuver
      ahead, and kept near a junction as one mode and as the fallback.
      :doc:`L8 </lectures/lecture8/l8_index>`

   Critical Headway
      The shortest gap, in seconds, that a driver accepts to make a maneuver
      across traffic (gap acceptance). The Highway Capacity Manual's base
      value for a left turn from the major street of a two-lane road, at a
      junction with stop signs on the side street, is 4.1 s, as reproduced
      by the McTrans Center. In L8, car A turns left
      across the AV's lane only if the AV is at least 4.1 s from the
      crossing: 6.0 s in run 1, so A turns; 3.0 s in run 2, with the AV 24 m
      closer, so A waits. :doc:`L8 </lectures/lecture8/l8_index>`

   CTRA
      Constant turn rate and acceleration: CTRV with the speed changing at a
      constant rate (Schubert et al., 2008). It uses car A's braking, read
      from the track (0.96 m/s²), so it keeps A closer to the junction than
      CV: 7.26 m off at 5 s against 12.35 m, still a miss. With no turn
      ahead, the speed change it reads (braking before a turn, speeding up
      after it) often comes from a speed change that will stop: a mean error
      of 15.2 m at 5 s on L8's test set, against CV's 3.6 m. :doc:`L8 </lectures/lecture8/l8_index>`

   CTRV
      Constant turn rate and velocity: the road user keeps its speed and its
      turn rate, so it drives on a circle of radius speed / turn rate
      (Schubert et al., 2008). In the middle of car A's left turn, the fit
      gives 4.98 m/s and 0.331 rad/s: a circle of 4.98 / 0.331 = 15.0 m,
      close to the lane's 14.7 m. After the turn the lane straightens and
      the circle keeps turning. The radius divides by the turn rate, so
      near a turn rate of 0 code switches to CV. :doc:`L8 </lectures/lecture8/l8_index>`

   Displacement Error
      The distance between a road user's predicted and true position at one
      time. ADE averages it over every predicted time; FDE takes its value
      at the last one. :doc:`L8 </lectures/lecture8/l8_index>`

   FDE
      Final displacement error: the displacement error at the last predicted
      time (Chang et al., 2019; Wilson et al., 2021). L8's CV prediction for
      car A has an FDE of 12.35 m at 5 s. An FDE above 2.0 m is a miss; 2.0 m
      or less is a hit. See
      ADE and Miss Rate. :doc:`L8 </lectures/lecture8/l8_index>`

   Intelligent Driver Model (IDM)
      A model of a driver following another car (Treiber et al., 2000):
      accelerate toward a desired speed :math:`v_0`, and brake when the gap
      term :math:`(s^*/s)^2`, which grows as the gap :math:`s` shrinks, is
      larger than the free-road term :math:`1 - (v/v_0)^4`; :math:`s^*` is
      the gap the driver wants.
      :math:`a = a_{\max}[1 - (v/v_0)^4 - (s^*/s)^2]`, with
      :math:`s^* = s_0 + vT + v\,\Delta v / (2\sqrt{a_{\max} b})`. The paper's
      values: :math:`T` = 1.6 s, :math:`a_{\max}` = 0.73 m/s², :math:`b` =
      1.67 m/s², :math:`s_0` = 2 m; L8 chose :math:`v_0` = 9 m/s. L8's car B,
      22.25 m behind car A and closing in at 1.77 m/s, wants
      :math:`s^*` = 20.64 m and brakes at 0.30 m/s². :doc:`L8 </lectures/lecture8/l8_index>`

   Intent
      The maneuver a driver means to make next (turn left, go straight on,
      change lanes, stop). It cannot be measured; it is inferred from cues:
      slowing down, the position in the lane, a turn signal, where the lane
      goes. In L8, car A's slowing down alone makes the left turn 0.87
      likely. :doc:`L8 </lectures/lecture8/l8_index>`

   Learned Predictor
      A predictor whose numbers are set by training on recorded tracks: it
      reads every road user's last few seconds of track, the map's lanes and
      the traffic lights, and writes :math:`K` modes and their probabilities,
      the same output as L8's map-aware predictor. L8 chose its turn speeds,
      :math:`\sigma`'s and priors by hand; a learned predictor has no such
      values to choose: training sets its network's weights instead.
      Well-known designs: VectorNet, MultiPath, MTR. :doc:`L8 </lectures/lecture8/l8_index>`

   Marginal Prediction
      A prediction that predicts each road user alone. Tesla (AI Day 2022):
      "Relying purely on collision checks with marginal predictions will only
      get you so far because you will miss out on a lot of valid
      interactions". In L8, car B's prediction needs car A's, and car A's
      needs the AV's plan. :doc:`L8 </lectures/lecture8/l8_index>`

   minADE
      The ADE of the best of a prediction's modes, the one that ends closest
      to the truth, as Argoverse 2 scores it (Wilson et al., 2021). L8's
      car A has two modes; the left turn ends closest (1.88 against 13.06 m),
      so minADE is its ADE, 0.86 m. It does not look at the probabilities.
      :doc:`L8 </lectures/lecture8/l8_index>`

   minFDE
      The FDE of the best of a prediction's modes, the one that ends closest
      to the truth. For L8's car A, the smaller of 1.88 and 13.06 m: 1.88 m,
      under 2 m, so not a miss. More
      modes always lower it, so it is read together with a score that uses
      the probabilities, such as the probability given to the true future
      (0.87 for car A). :doc:`L8 </lectures/lecture8/l8_index>`

   Miss Rate
      The share of predictions that miss. Argoverse 2: "the proportion of
      test samples where none of the forecasted trajectories were within 2.0
      meters of ground truth according to endpoint error" (Wilson et al.,
      2021). With one mode, a miss is an FDE above 2.0 m; with several, no
      mode ends within 2.0 m. On L8's test set with a turn ahead, CV misses
      99.3% of the time and the map's most likely mode 50.5%. :doc:`L8 </lectures/lecture8/l8_index>`

   Mode (Prediction)
      One future trajectory of a multimodal prediction, with its
      probability. In L8, car A has two modes: the left turn, probability
      0.87, and straight on, 0.13. Not the Degraded Mode or Synchronous Mode
      of L2. :doc:`L8 </lectures/lecture8/l8_index>`

   Multimodal Prediction
      A prediction made of :math:`K` future trajectories for one road user,
      each called a mode, each with a probability; the :math:`K`
      probabilities add up to 1. If half the drivers turn and half go
      straight on, a single answer trained for the smallest mean squared
      error learns to give the average of the futures: for L8's car A, the
      average of the left turn and straight on ends 7.21 m from each, inside
      the AV's own lane, where no driver in A's lane ends up. :doc:`L8 </lectures/lecture8/l8_index>`

   Post-Encroachment Time (PET)
      "Post-encroachment time is the time between when the first vehicle
      last occupied a position and the time when the second vehicle
      subsequently arrived to the same position" (Gettman et al., 2008). A
      larger PET is a wider margin. In L8's run 1, car A's rear bumper
      leaves the point where its turn crosses the AV's lane at 4.09 s and the
      AV's front bumper reaches it at 5.63 s: PET = 5.63 − 4.09 = 1.54 s. In
      run 2, where A waits, PET is more than 4.81 s. :doc:`L8 </lectures/lecture8/l8_index>`

   Prediction Horizon
      How far ahead a prediction reaches, :math:`h`, in seconds. It must
      cover at least the time the AV needs to react and stop: at 8 m/s, with
      0.5 s to react and braking at 3 m/s² (chosen), 0.5 + 8 / 3 = 3.17 s.
      L8 predicts 5 s ahead (chosen). Argoverse predicts 3 s, Argoverse 2
      6 s and the Waymo Open Motion Dataset 8 s. :doc:`L8 </lectures/lecture8/l8_index>`

   Trajectory Prediction
      For each road user near the AV, from its past track and the map: its
      future positions over a time horizon (in L8, every 0.1 s for 5 s), how
      sure each one is, and, when it could do different things, several
      futures with a probability each. L8 compares physics models (CV, CTRV,
      CTRA), the map's lanes with Bayes' rule, and models of drivers who
      react to each other. :doc:`L8 </lectures/lecture8/l8_index>`

   Turn Rate
      How fast a road user's heading changes, in radians per second. A car
      that drives straight has a turn rate of 0; a car driving at speed
      :math:`v` on a circle of radius :math:`r` has a turn rate of
      :math:`v / r`. In L8, car A's fitted turn rate is 0.049 rad/s while it
      drives straight (from the noise in its track), and 0.331 rad/s in the
      middle of its turn. :doc:`L8 </lectures/lecture8/l8_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-ADS" target="_blank" rel="noopener">ADS</a> (L1), <a href="#term-Ground-Truth" target="_blank" rel="noopener">Ground Truth</a> (L2), <a href="#term-Prior" target="_blank" rel="noopener">Prior</a> (L2), <a href="#term-Likelihood" target="_blank" rel="noopener">Likelihood</a> (L3), <a href="#term-Motion-Model" target="_blank" rel="noopener">Motion Model</a> (L3), <a href="#term-NIS" target="_blank" rel="noopener">NIS</a> (L3), <a href="#term-Standard-Deviation" target="_blank" rel="noopener">Standard Deviation</a> (L3), <a href="#term-Junction" target="_blank" rel="noopener">Junction</a> (L7), <a href="#term-Lane" target="_blank" rel="noopener">Lane</a> (L7).</p>


.. _g-l9:

L9: Motion Planning
===================

.. glossary::

   Behavior Layer
      The layer of the driving stack that picks the task the local planner
      carries out: pass or wait, park or keep searching. It sets which lanes
      the AV may use, where it must stop, and a speed limit, from facts that
      change slowly. In L9, closing the left lane leaves the local planner
      10 candidates; 9 collide, so the AV stops behind the parked car. See
      Finite State Machine. :doc:`L9 </lectures/lecture9/l9_index>`

   Bicycle Model
      A simplified kinematic vehicle model that merges the two front wheels
      and two rear wheels into single virtual wheels. Used as the foundation
      for motion planning and control. :doc:`L9 </lectures/lecture9/l9_index>` · :doc:`L10 </lectures/lecture10/l10_index>`

   Collision Check
      A test of whether the AV's body overlaps an obstacle at one pose. :doc:`L9 </lectures/lecture9/l9_index>`
      covers the AV with three circles of radius 1.21 m, and each obstacle
      the same way. The gap between two circles is the distance between
      their centers minus the two radii; a gap under 0.3 m counts as a
      collision. The check is conservative: it never misses a real
      collision, but bodies 0.4 m apart already count as overlapping. :doc:`L9 </lectures/lecture9/l9_index>`

   Configuration
      Three numbers, :math:`q = (x, y, \theta)`, that fix where every point
      of the AV's rigid body is: the base link at :math:`(x, y)` in the map
      frame, and the heading :math:`\theta`, counterclockwise from the map's
      :math:`x` axis. L9's AV starts at (97.69 m, −207.29 m, 0.14°). See
      Configuration Space. :doc:`L9 </lectures/lecture9/l9_index>`

   End-to-End Driving
      "We define end-to-end autonomous driving systems as fully
      differentiable programs that take raw sensor data as input and produce
      a plan and/or low-level control actions as output" (Chen et al.,
      2024). An end-to-end driver is one network from the sensors to the
      plan. In 2024, Tesla said its FSD runs on end-to-end neural networks.
      :doc:`L9 </lectures/lecture9/l9_index>` · :doc:`L11 </lectures/lecture11/l11_index>`

   Finite State Machine (FSM)
      A fixed list of states, of which the system is in exactly one at a
      time, and a list of transitions: each one moves the system from one
      state to another when its condition becomes true. In L9, a valet that
      parks itself has five states (Enter, Search the aisle, Approach the
      spot, Reverse in, Parked), with thresholds chosen for the lecture.
      Stanford's Junior used one with 13 states. :doc:`L9 </lectures/lecture9/l9_index>`

   Foot Point
      The point of the reference path nearest to a given point P, where the
      line from P meets the reference at a right angle. It gives P's
      :math:`s`; the signed distance from it to P is :math:`d`. For L9's
      parked car, the foot point is (155.686, −207.135), at
      :math:`s` = 118.00 m. See Frenet Frame. :doc:`L9 </lectures/lecture9/l9_index>`

   Frenet Frame
      Coordinates attached to a reference path: :math:`s` is the distance
      along the reference from its start, :math:`d` the distance across it,
      positive to the left of the driving direction. Lanes become lines of
      constant :math:`d`: in L9, with the right lane's center as the
      reference, the left lane's center is :math:`d` = 3.5 m. The frame
      fails where :math:`1 - \kappa d` reaches 0, at the center of a curve.
      :doc:`L9 </lectures/lecture9/l9_index>` · :doc:`L10 </lectures/lecture10/l10_index>`

   Hybrid A*
      A* over a grid of :math:`(x, y, \theta)` cells that keeps in each cell
      an exact pose, one the AV reaches by driving an arc from the pose
      before it. Its path can be driven, but the search is not complete: it
      can miss a path that exists. In L9's garage it finds 24.0 m forward,
      one switch, then 6.6 m in reverse into the spot. :doc:`L9 </lectures/lecture9/l9_index>`

   Local Planner
      The layer that finds the path for the next few seconds that follows
      the route and stays clear of every object, and plans it again as the
      AV moves. L9's local planner samples 31 candidate paths every 0.5 s,
      checks them, scores them, and keeps the cheapest. :doc:`L9 </lectures/lecture9/l9_index>`

   Markov Decision Process (MDP)
      States, actions, and, for each state and action, the chances of each
      next state and its reward. The next state depends only on the current
      state and action. In L9's lane change, prediction gives the chance
      :math:`p` that the other car yields: going first costs less on
      average than waiting 3 s only when :math:`p` > 0.97. :doc:`L9 </lectures/lecture9/l9_index>`

   Nash Equilibrium
      A choice for each player of a game such that no player can lower its
      own cost by changing only its own choice. Named after John Nash, who
      introduced it in 1950. In L9's lane change game (delays chosen for the
      lecture), the AV and a car in the left lane each go or wait: (AV goes,
      car yields) and (AV waits, car keeps) are both equilibria, so the
      behavior layer goes first only when prediction says the car will
      yield. :doc:`L9 </lectures/lecture9/l9_index>`

   Nonholonomic Constraint
      A limit on how a vehicle can move, not on where it can be. A car's
      wheels roll and do not slide, so its base link always moves along its
      heading and it cannot move sideways; it turns only by steering, no
      tighter than the steering limit allows (3.41 m in L9). :doc:`L9 </lectures/lecture9/l9_index>`

   Obstacle Region
      The part of configuration space where the robot's body overlaps an
      obstacle; the rest is the free space. For L9's AV heading along the
      lane, the parked car becomes a 9.0 m by 3.8 m region its base link
      must avoid. The region depends on the heading too. :doc:`L9 </lectures/lecture9/l9_index>`

   RRT
      Rapidly exploring random tree. A tree of points grown from the start:
      each step picks a random point, finds the tree's nearest node and
      takes a short step from it toward the point. In L9's garage, with
      1.5 m steps, the tree reaches the goal after 34 tries; its path of
      straight steps is fast to find but not drivable as it is. :doc:`L9 </lectures/lecture9/l9_index>`

   RRT* (RRT star)
      RRT with two more steps for each new node: choose, among nearby
      nodes, the parent that gives the shortest path from the start, and
      rewire nearby nodes through the new one when that is shorter. Its
      path's length tends to the shortest as the tree grows; plain RRT's
      does not. :doc:`L9 </lectures/lecture9/l9_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-A-Search" target="_blank" rel="noopener">A* Search</a> (L7), <a href="#term-Base-Link" target="_blank" rel="noopener">Base Link</a> (L3), <a href="#term-Configuration-Space" target="_blank" rel="noopener">Configuration Space</a> (L7), <a href="#term-Dijkstra" target="_blank" rel="noopener">Dijkstra</a> (L7), <a href="#term-Hysteresis" target="_blank" rel="noopener">Hysteresis</a> (L7), <a href="#term-Path" target="_blank" rel="noopener">Path</a> (L7), <a href="#term-Route" target="_blank" rel="noopener">Route</a> (L7), <a href="#term-Trajectory" target="_blank" rel="noopener">Trajectory</a> (L7).</p>


.. _g-l10:

L10: Trajectory Generation & Control
====================================

.. glossary::

   Behavior Tree
      "A directed rooted tree where the internal nodes are called control
      flow nodes and leaf nodes are called execution nodes" (Colledanchise
      and Ögren, 2018). The root sends a **tick** down the tree, and each
      ticked node answers Running, Success or Failure. A Sequence runs its
      children in order and stops at the first that fails or runs; a
      Fallback tries its children in order and stops at the first that
      succeeds or runs. Condition leaves check a fact; action leaves run a
      behavior. L10 writes four road behaviors as a tree with four
      conditions: when a car enters the left lane, the next tick stops the
      pass and runs Follow, with no arrow between the two. Nav2, ROS 2's
      navigation stack, runs a behavior tree. :doc:`L10 </lectures/lecture10/l10_index>`

   Controller Area Network (CAN)
      The serial bus a car's control units share. Each message, a frame,
      "carries an identifier and from 0 to 8 bytes of data" and runs "with
      bitrates up to 1 Mbit/s" (Bosch, 1991). In L10, the steering, throttle
      and brake electronic control units (ECUs) send commands and read
      feedback on one CAN bus. :doc:`L10 </lectures/lecture10/l10_index>`

   Cross-Track Error
      The AV's distance from the path, measured square to the path at the
      nearest path point, positive to the left. L10 measures it at the rear
      axle for Pure Pursuit (the rear axle's :math:`d` in the Frenet frame);
      the Stanley law uses the front axle's. L10's runs start with a
      cross-track error of 1.0 m. :doc:`L10 </lectures/lecture10/l10_index>`

   Drive-by-Wire
      Electronic signals replace the mechanical links between the driver's
      controls and the actuators, so a computer can steer, accelerate and
      brake. In L10, electronic power steering, electronic throttle and
      brake-by-wire each take a signal (an angle or torque, a torque or
      pedal position, a pressure or deceleration) instead of a mechanical
      pull; on a measured research car the steering wheel starts to turn
      about 0.2 s after the command. :doc:`L10 </lectures/lecture10/l10_index>`

   Feedback Controller
      A program that, at every cycle, compares what the AV should be doing
      with what it measures it is doing, and sends a command that shrinks
      the difference. In L10, Pure Pursuit, Stanley and MPC steer (lateral
      control) and a PID holds the speed (longitudinal control). :doc:`L10 </lectures/lecture10/l10_index>`

   Goal Point
      In Pure Pursuit, the point where the path leaves the lookahead circle
      around the rear axle, ahead of the AV. In L10's worked example, with
      a 5 m lookahead, it is (87.56, −1.18) m, 4.912 m forward and 0.933 m
      to the right of the rear axle. See Lookahead Distance. :doc:`L10 </lectures/lecture10/l10_index>`

   Heading Error
      The angle between the AV's heading and the path's direction at the
      nearest path point. The Stanley law steers by the heading error
      :math:`\psi_e` plus a cross-track term. :doc:`L10 </lectures/lecture10/l10_index>`

   Integrator Windup
      The I term of a PID keeps growing while the actuator is at its limit
      and cannot act on it; the stored sum then drives the output past the
      target once the limit is released. In L10's speed test, with
      :math:`K_i` = 0.3 and the throttle at its 0.75 limit, the AV peaks at
      12.18 m/s for an 8 m/s target. Anti-windup holds the sum within a
      clamp (±1 m in L10: peak 8.25 m/s); :math:`K_i` × clamp must still
      exceed the throttle the steady speed needs. :doc:`L10 </lectures/lecture10/l10_index>`

   Jerk
      The rate of change of acceleration, in m/s³. Passengers feel a jump
      in acceleration as a jolt; a small jerk feels smooth. In L10, braking
      at a constant 2.0 m/s² gives 40 m/s³ twice, sampled 20 times a
      second; a quintic slow-down keeps it at most 2.3 m/s³. :doc:`L10 </lectures/lecture10/l10_index>`

   Lateral Acceleration
      On a circle of radius :math:`R` at speed :math:`v`, the acceleration
      toward the circle's center, :math:`v^2 / R` (m/s²); the tires must
      push the AV sideways that hard. L10 caps it at 2.0 m/s² (the
      controller node's ``a_lat``), so the highest speed in a curve is
      :math:`\sqrt{2.0\,R}`: 3.46 m/s on the 5.98 m arc of L10's Town03
      turn. :doc:`L10 </lectures/lecture10/l10_index>`

   Lookahead Distance
      The radius :math:`L_d` of Pure Pursuit's circle around the rear axle;
      the goal point is where the path leaves it. On L10's turn, 3 m makes
      the AV weave, 10 m cuts the corner by 0.98 m, and 5 m (the controller
      node's ``lookahead_distance``) is the best of the eight tried. Scaled
      with the speed, :math:`L_d = \max(3\ \mathrm{m},\ 0.75\ \mathrm{s}
      \times v)`, the corner error drops to 0.07 m. :doc:`L10 </lectures/lecture10/l10_index>`

   MPC
      Model Predictive Control. At every step, choose the sequence of inputs
      over a fixed horizon that a model predicts will score best, within the
      limits; apply only the first input; repeat from the newly measured
      state. It sees a curvature jump coming and puts the limits inside the
      problem, at the cost of an optimization at every step and a model
      good enough to predict with. Autoware offers a linear MPC steering
      controller. :doc:`L10 </lectures/lecture10/l10_index>`

   PID Controller
      Proportional, integral, derivative controller. The command is
      :math:`u = K_p e + K_i \sum e\,\Delta t + K_d \Delta e / \Delta t`,
      from the error :math:`e` between the target and the measured value.
      In L10's speed test: P alone settles 0.42 m/s short at
      :math:`K_p` = 0.5; I closes the gap but winds up; D trimmed the peak
      from 8.25 to 8.12 m/s. L10's controller node holds the speed with a
      PID with anti-windup. See Integrator Windup. :doc:`L10 </lectures/lecture10/l10_index>`

   Pure Pursuit
      A steering controller that, at every cycle, finds the goal point on a
      circle of radius :math:`L_d` around the rear axle, writes it in the
      AV's frame, finds the arc from the rear axle through it,
      :math:`\kappa = 2\sin\alpha / L_d`, and steers
      :math:`\delta = \arctan(L\kappa)`. On L10's turn, with 5 m: −0.211 rad,
      a ``VehicleCmd`` steer of −0.173. See Lookahead Distance. :doc:`L10 </lectures/lecture10/l10_index>`

   Quintic Polynomial Trajectory
      A speed change whose distance along the path is a polynomial of
      degree five in time. Its six numbers are fixed by the distance, speed
      and acceleration at both ends; zero acceleration at both ends means
      no jolt where braking starts or ends. In L10, slowing from 8 to
      3.46 m/s without passing 2.0 m/s² takes 3.41 s over 19.5 m, with jerk
      at most 2.3 m/s³. :doc:`L10 </lectures/lecture10/l10_index>`

   Stanley Controller
      The steering law of Stanford's DARPA Grand Challenge car. With
      steering and :math:`e` positive to the left,
      :math:`\delta = \psi_e - \arctan\big(k e / (v + k_s)\big)`: the
      heading error plus a cross-track term, both measured at the **front**
      axle. :math:`k_s` = 1 m/s keeps the fraction finite when the AV stands
      still (Hoffmann et al., 2007). :doc:`L10 </lectures/lecture10/l10_index>`

   Superstate
      A state that holds other states. One arrow that leaves it stands for
      that arrow leaving every state inside it, "the main way statecharts
      economize in the number of arrows" (Harel, 1987). In L10, the
      superstate Driving holds the five road behaviors, and one arrow to
      Emergency stop replaces five. :doc:`L10 </lectures/lecture10/l10_index>`

   Tick
      The signal a behavior tree's root sends down the tree, again and
      again: "A node is executed if and only if it receives ticks"
      (Colledanchise and Ögren, 2018). A ticked node answers Running,
      Success or Failure. L10's road tree ticks every 0.1 s. :doc:`L10 </lectures/lecture10/l10_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-Base-Link" target="_blank" rel="noopener">Base Link</a> (L3), <a href="#term-Behavior-Layer" target="_blank" rel="noopener">Behavior Layer</a> (L9), <a href="#term-Bicycle-Model" target="_blank" rel="noopener">Bicycle Model</a> (L9), <a href="#term-Curvature" target="_blank" rel="noopener">Curvature</a> (L7), <a href="#term-Finite-State-Machine-FSM" target="_blank" rel="noopener">Finite State Machine (FSM)</a> (L9), <a href="#term-Frenet-Frame" target="_blank" rel="noopener">Frenet Frame</a> (L9), <a href="#term-Lateral-Control" target="_blank" rel="noopener">Lateral Control</a> (L1), <a href="#term-Longitudinal-Control" target="_blank" rel="noopener">Longitudinal Control</a> (L1), <a href="#term-Path" target="_blank" rel="noopener">Path</a> (L7), <a href="#term-Trajectory" target="_blank" rel="noopener">Trajectory</a> (L7).</p>


.. _g-l11:

L11: End-to-End Driving, VLA & Imitation Learning
=================================================

.. glossary::

   Behavior Cloning
      Learning a driving :term:`Policy` from an expert's recorded examples by
      supervised learning: each example pairs what the expert saw with what
      the expert did, and the policy is trained to give the expert's action
      for the expert's input. It can score well on recorded data and still
      leave the lane: see :term:`Compounding Error`. :doc:`L11 </lectures/lecture11/l11_index>`

   Causal Confusion
      A clone treats an effect as the cause. In the example of de Haan et al.,
      the dashboard has a brake light that comes on when the brake is applied,
      and the clone learns to brake only when the light is on. It reaches a low
      training error this way and still drives badly. More inputs can make a
      clone worse. :doc:`L11 </lectures/lecture11/l11_index>`

   Compounding Error
      The policy's own mistakes take it to states its training data did not
      cover, where it makes larger mistakes. It happens only when the policy
      drives (closed loop): on recorded data the next input is the recorded
      one, whatever the policy said. :doc:`L11 </lectures/lecture11/l11_index>`

   Conditional Imitation
      Imitation learning with a route command as an input (follow the lane,
      left, straight, right): the command picks which output head steers, so
      the policy knows which way to go at a junction. :doc:`L11 </lectures/lecture11/l11_index>`

   Cost Learning
      Learning a cost from the expert, then driving the cheapest trajectory:
      the loss makes the expert's demonstration cost little and others cost
      more, an algorithm samples candidate trajectories, and the car drives
      the one with the lowest learned cost. :doc:`L11 </lectures/lecture11/l11_index>`

   DAgger
      Dataset aggregation (Ross, Gordon and Bagnell, 2011). The policy drives,
      the expert labels the states the policy reached, and the new pairs are
      added to all the data so far before the policy is trained again. The
      paper's bound on mistakes grows linearly with the time horizon, where
      :term:`Behavior Cloning`'s grows with its square, under conditions on the
      expert and the class of policies. It needs an expert that can label any
      state. :doc:`L11 </lectures/lecture11/l11_index>`

   DriveVLM
      A driving system (Tian et al.) with reasoning modules for scene
      description, scene analysis and hierarchical planning; its dual version
      pairs them with a classical planner and runs on a production vehicle.
      :doc:`L11 </lectures/lecture11/l11_index>`

   MILE
      Model-based Imitation LEarning: it learns a model of the world together
      with the driving :term:`Policy` (Hu et al., 2022). It is still imitation
      learning, with a second thing learned beside the policy. :doc:`L11 </lectures/lecture11/l11_index>`

   Open-Loop Error
      A policy's error on recorded inputs: it reads each recorded input and
      its output is compared with the expert's; its outputs never move the
      AV. A small open-loop error does not mean the policy can drive. :doc:`L11 </lectures/lecture11/l11_index>`

   Policy
      A rule from what the AV sees to what it does. :doc:`L11 </lectures/lecture11/l11_index>`

   Privileged Information
      A state only the simulator knows, such as the true offset from the lane
      center. An expert that reads it (like a simulator's autopilot) can label
      any state; the AV's own policy gets only what its sensors report. :doc:`L11 </lectures/lecture11/l11_index>`

   Recovery Data
      Off-center views that are added to a recording, each labeled with the
      way back to the lane. They are made, because a careful driver rarely
      leaves the lane and a real mistake is unsafe on a public road. Unlike
      :term:`DAgger`, no expert labels them: the label comes from geometry. :doc:`L11 </lectures/lecture11/l11_index>`

   Reinforcement Learning
      Learning from a reward, by trial, with no expert's actions to copy. It
      needs a reward and room to try and fail. A real car learned to follow its
      lane this way in under 30 minutes. :doc:`L11 </lectures/lecture11/l11_index>`

   TransFuser
      A driving network that fuses a camera image and a LiDAR grid with
      attention, then predicts waypoints. It is trained by imitation, and two
      PID controllers turn the waypoints into steering, throttle and brake:
      that last step is not learned. :doc:`L11 </lectures/lecture11/l11_index>`

   UniAD
      Unified Autonomous Driving (CVPR 2023 Best Paper). One network that runs
      tracking, mapping, motion, occupancy and planning, trained together
      toward planning; its tasks pass learned vectors to each other instead
      of the boxes and paths a modular stack passes. :doc:`L11 </lectures/lecture11/l11_index>`

   VLA Model
      Vision-language-action model: a vision-language model (one that reads
      images and text and writes text) trained to output actions too, as text
      tokens. Examples for driving: DriveVLM, EMMA, LINGO-2, NVIDIA's
      Alpamayo. :doc:`L11 </lectures/lecture11/l11_index>`

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-Closed-Loop-Evaluation" target="_blank" rel="noopener">Closed-Loop Evaluation</a> (L12), <a href="#term-End-to-End-Driving" target="_blank" rel="noopener">End-to-End Driving</a> (L9), <a href="#term-Foundation-Model" target="_blank" rel="noopener">Foundation Model</a> (L4), <a href="#term-Open-Loop-Evaluation" target="_blank" rel="noopener">Open-Loop Evaluation</a> (L12).</p>


.. _g-l12:

L12 (not yet published)
=======================

.. glossary::

   Closed-Loop Evaluation
      Evaluating a system in a setting where its own decisions change what
      happens next, so errors compound as they do on a road. The only way to
      observe recovery, or a small error growing into a large one. Contrast
      :term:`Open-Loop Evaluation`. L12

   Concrete Scenario
      A :term:`Logical Scenario` with every parameter fixed to a value, and
      therefore the only scenario layer that can actually be executed. One
      logical scenario yields thousands of concrete ones, which is why test
      selection is a sampling problem. L12

   Domain Randomization
      Varying simulation parameters (lighting, textures, weather, sensor
      noise) during training to improve robustness and sim-to-real transfer
      of learned models. L12

   Driving Score
      The CARLA leaderboard's headline metric: :term:`Route Completion`
      multiplied by an infraction penalty
      :math:`P = 1/(1 + \sum_j c_j n_j)`. Coefficients range from 1.00 for a
      collision with a pedestrian down to 0.25 for running a stop sign.
      Used to score GP4. L12

   Failure Boundary
      The conditions at which a system stops working, stated explicitly. A
      system with a known and reported boundary is more useful to a safety
      case than one with a high pass rate and no known limit. L12

   Functional Scenario
      A scenario written in plain language so that humans can agree on it
      ("a vehicle cuts into my lane from the right"). The most abstract of
      the three scenario layers; refined into a :term:`Logical Scenario`. L12

   GAIA-3
      Wayve's 15-billion-parameter generative driving world model
      (December 2025) that predicts realistic future driving video
      conditioned on actions and text prompts. L12

   GAIA-4
      Wayve's world model announced August 2026, which added **closed-loop**
      simulation: the AI Driver's decisions change the generated future,
      rather than the scene replaying regardless. Uses a "world on rails"
      approach in which other road users keep their recorded trajectories,
      so it cannot evaluate negotiation. L12

   Hardware-in-the-Loop (HIL)
      A test level in which real ECUs run the software with real timing while
      the world remains simulated. Catches latency, scheduling and resource
      limits that :term:`Software-in-the-Loop (SIL)` cannot. L12

   ISO 34502
      *Road vehicles: Test scenarios for automated driving systems:
      Scenario based safety evaluation framework* (2022). Part of the ISO
      34500 series: 34501 vocabulary, 34502 evaluation framework, 34503 ODD
      taxonomy, 34504 scenario categorization, 34505 test case generation. L12

   Logical Scenario
      A :term:`Functional Scenario` with its parameters named and given
      *ranges* (gap 5 to 30 m, closing speed 0 to 15 m/s). Still not runnable;
      fixing the values produces a :term:`Concrete Scenario`. L12

   NVIDIA Cosmos
      NVIDIA's family of world foundation models for physical AI,
      designed to generate realistic driving video and enable
      simulation-based AV training and evaluation. L12

   ODD Coverage
      The fraction of the claimed :term:`ODD` that a test campaign actually
      exercised. The coverage figure a safety case wants, and only ever as
      good as the ODD it is measured against. Not mileage, and not a pass
      rate. L12

   Open-Loop Evaluation
      Replaying a fixed recording past a system, so its decisions cannot
      change what happens next. Correct for perception regression testing,
      and unable to evaluate driving: brake in a replay and the recorded
      world carries on regardless. Contrast
      :term:`Closed-Loop Evaluation`. L12

   OpenSCENARIO
      An ASAM interchange format describing *what happens* on a road network
      (actors, manoeuvres and triggers), as a companion to
      :term:`OpenDRIVE`, which describes the road itself. Makes a scenario
      portable between simulators. L12

   Re-simulation
      Replaying recorded drives against a new software build, also called log
      replay. The regression test of AV development: it proves you have not
      broken what previously worked. Being :term:`Open-Loop Evaluation`, it
      is not by itself a validation of driving ability. L12

   Route Completion
      The percentage of a route's distance an agent covered. One of the two
      factors in the :term:`Driving Score`; driving off-road reduces it
      rather than incurring a separate penalty. GP4 requires at least
      70%. L12

   Scenario-Based Testing
      Validating an ADS against a deliberately enumerated set of situations
      rather than against distance driven, which is infeasible: demonstrating
      human-equivalent safety statistically would take hundreds of millions
      of miles. Trades an impossible sampling problem for a hard
      completeness argument. L12

   Sim-to-Real Gap
      The distributional mismatch between simulation-generated data and
      real-world sensor data. A fundamental challenge for training AV
      models in simulation. Mitigations include domain randomization,
      neural rendering, and fine-tuning on real data. L12

   Software-in-the-Loop (SIL)
      A test level in which the real software runs against simulated sensors
      and vehicle dynamics. This is CARLA, and the level every project in
      this course occupies. Misses timing, hardware faults and real sensor
      noise. L12

   Test Pyramid
      The progression MIL → SIL → HIL → VIL → proving ground → public road.
      Cost per scenario rises by orders of magnitude down the levels and
      realism rises with it, so millions of scenarios run at the top and
      dozens at the bottom. L12

   Vehicle-in-the-Loop (VIL)
      A test level in which a real vehicle on a rig or test pad is fed
      synthetic objects, combining real dynamics and actuation with injected
      traffic that cannot cause harm. L12

   Vista
      A generalizable driving world model (NeurIPS 2024) that learns to
      predict diverse future video from a small amount of driving data,
      enabling synthetic scenario generation for evaluation. L12

   VQ-VAE
      Vector Quantized Variational Autoencoder. A generative model that
      encodes inputs into discrete codebook tokens. Used in world models
      as a visual tokenizer to compress video frames into sequences of
      discrete tokens for autoregressive prediction. L12

   World Model
      A learned model that predicts future scene states (typically video
      frames) conditioned on actions and current observations. Acts as
      a data-driven simulator for training, evaluation, and imagination-
      based planning. Examples: GAIA-3, NVIDIA Cosmos, Vista. L12

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-Foundation-Model" target="_blank" rel="noopener">Foundation Model</a> (L4), <a href="#term-Long-Tail-Scenarios" target="_blank" rel="noopener">Long-Tail Scenarios</a> (L1).</p>


.. _g-l13:

L13 (not yet published)
=======================

.. glossary::

   ByteTrack
      A multi-object tracking method (Zhang et al., 2022) that recovers
      occluded objects by performing a second association pass using
      low-confidence detections that other trackers would discard.
      L13

   C-V2X
      Cellular Vehicle-to-Everything. A 3GPP-based V2X communication
      standard (LTE-V2X, NR-V2X/5G) that leverages cellular infrastructure
      for vehicle communication. Competing with DSRC for V2X deployment. L13

   Cooperative Perception
      Multiple vehicles or roadside units sharing sensor data via V2X
      communication to build a collective, extended understanding of the
      driving scene beyond any single vehicle's sensor range. L13

   DDS
      Data Distribution Service. An OASIS/OMG standard for real-time
      publish-subscribe communication. The middleware layer underlying
      ROS 2, providing configurable QoS policies for message delivery. L13

   DSRC
      Dedicated Short-Range Communications (IEEE 802.11p). The original
      V2X communication technology operating in the 5.9 GHz band.
      Competing with C-V2X for industry adoption. L13

   FMEA
      Failure Mode and Effects Analysis. A systematic method for
      identifying potential failure modes in a system, assessing their
      impact, and designing mitigations (e.g., sensor redundancy). L13

   HOTA
      Higher Order Tracking Accuracy. A tracking evaluation metric that
      balances detection quality and association quality equally via
      their geometric mean, addressing biases in MOTA and IDF1.
      L13

   IDF1
      Identity F1 Score. A tracking evaluation metric computed as the F1
      score of correct identity assignments. Emphasizes consistent ID
      maintenance over raw detection accuracy.
      L13

   QoS
      Quality of Service. Configurable DDS policies governing message
      delivery in ROS 2, including reliability (best-effort vs. reliable),
      durability (transient-local vs. volatile), deadline, and lifespan.
      Critical for tuning real-time AV communication. L13

   V-Model
      The ISO 26262 development lifecycle where each design stage (left
      side) is paired with a corresponding verification/test stage (right
      side), ensuring systematic validation from unit to system level. L13

   V2X
      Vehicle-to-Everything communication. Includes V2V (vehicle-to-
      vehicle), V2I (vehicle-to-infrastructure), and V2P (vehicle-to-
      pedestrian). Enables cooperative perception and situational
      awareness. L13

.. raw:: html

   <p class="glossary-also">Also used here: <a href="#term-ASIL" target="_blank" rel="noopener">ASIL</a> (L1), <a href="#term-HARA" target="_blank" rel="noopener">HARA</a> (L1), <a href="#term-ISO-21448-SOTIF" target="_blank" rel="noopener">ISO 21448 (SOTIF)</a> (L1), <a href="#term-ISO-26262" target="_blank" rel="noopener">ISO 26262</a> (L1), <a href="#term-Long-Tail-Scenarios" target="_blank" rel="noopener">Long-Tail Scenarios</a> (L1), <a href="#term-MRC" target="_blank" rel="noopener">MRC</a> (L1), <a href="#term-ROS-2" target="_blank" rel="noopener">ROS 2</a> (L2), <a href="#term-SOTIF" target="_blank" rel="noopener">SOTIF</a> (L1), <a href="#term-UNECE-GTR" target="_blank" rel="noopener">UNECE GTR</a> (L1).</p>


.. _g-other:

Other Terms
===========

.. glossary::

   B-Spline
      A piecewise polynomial curve with local control point support, used
      for smooth trajectory representation in motion planning. Changes to
      one control point only affect a local segment of the curve.

   Diffusion-Based Planning
      Motion planning via iterative denoising of trajectories, learned
      from expert demonstrations. Models the trajectory distribution as
      a diffusion process and generates plans by reverse diffusion.
      Examples: Diffusion Planner (ICLR 2025), DiffusionDrive (CVPR 2025).

   Lattice Planner
      A motion planning approach that performs graph search on a
      pre-computed state lattice of kinematically feasible motion
      primitives. Combines the completeness of graph search with
      kinematic feasibility.

   MOTP
      Multi-Object Tracking Precision. The average overlap (IoU) between
      true positives and their assigned ground-truth boxes. Complements
      MOTA by measuring localisation quality independently of identity
      switches.

   PRM
      Probabilistic Road Map. A multi-query sampling-based planner that
      pre-computes a graph of collision-free configurations connected by
      feasible paths, then searches this graph for start-to-goal queries.

   Tracking-by-Detection
      The dominant MOT paradigm: at each frame, run an object detector,
      then associate the new detections with existing tracks (via
      KF prediction + Hungarian / cosine appearance matching). Decouples
      the detector and the tracker.
