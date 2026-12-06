====================================================
Changelog
====================================================

All notable changes to the ENPM818Z Fall 2026 course documentation are recorded here.


.. dropdown:: v2.60.0: Final Report Page and Scenarios (2026-12-06)
   :icon: tag
   :class-container: sd-border-success
   :open:

   .. rubric:: Assignments

   - **Final Report:** a new page, in the assignments menu. It holds the
     three scenarios and the commands to run them, our reference runs, the
     report's six sections, the checklist and the rubric (100 points). The
     scenario files are in ``final_report`` in the course repository.
   - **The intersection is a junction with traffic lights and three arms.**
     The project page announced a 4-way intersection, and Town01 has none.
   - **No points depend on whether your car passes a scenario.** The report
     is graded on what it shows about your pipeline, failures included.
   - **Final Project page:** the Final Report section now links to the new
     page. The line about three or more towns is removed: the three
     scenarios run in Town01.

.. dropdown:: v2.59.0: Lecture 11 Published (2026-12-04)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11: End-to-End Driving, VLA & Imitation Learning is published:** the
     lecture notes, the interactive slides, the exercises, the quiz and the
     references, all in the lectures menu. The notes follow the slides shown
     in class on December 3: a modular driver against an end-to-end driver,
     behavior cloning on one lap of Town01, why the clone fails (compounding
     error, causal confusion, averaging) and how to fix it (DAgger, recovery
     data, a privileged teacher, the route's command), reinforcement
     learning, TransFuser, UniAD and vision-language-action models, and
     open-loop against closed-loop scoring. Material cut from class is in
     closed "More detail" boxes.
   - The links from the interactive slides to the lecture notes now open.

   .. rubric:: Assignments

   - **GP5:** the page links to L11.

   .. rubric:: Glossary

   - **L11 terms:** the section is now "L11: End-to-End Driving, VLA &
     Imitation Learning", and each L11 term links to the lecture.

.. dropdown:: v2.58.1: L11 Flowchart Text Corrected, Not Yet Published (2026-12-03)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture page and web slides (not yet published):** the text
     after the two flowcharts no longer says that the next input is the
     "one thing" a closed-loop test changes (three things differ), and it
     says that the clone's main failure, not every failure, needs the arrow
     back from the steering. The opener of "Scoring a Driver" says "the
     AV" where it read "the car".

.. dropdown:: v2.58.0: L11 Flowcharts for Open Loop and Closed Loop, Not Yet Published (2026-12-03)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides and lecture page (not yet published):** two new
     slides, "How an open-loop test runs" and "How a closed-loop test runs",
     draw each test as a flowchart: the recording or the AV as the source,
     the clone's policy and its steering, and the arrow back from the
     steering that exists only in closed loop. They replace "Where the next
     input comes from". The lecture page has both flowcharts as figures, each
     with a "Reading the figure" box.
   - Sentences that said an open-loop test "never moves the AV" now say that
     no vehicle drives in the test: the clone reads a recording of the
     expert's lap, and its steering is only compared with the expert's.
   - The slides "The clone on the 20 test laps", "The clone's error grows
     with the offset" and "Where the expert never drove" say in one sentence
     what DAgger is when a DAgger button is picked, and the lecture page says
     what those buttons show. The coverage paragraph now says what the 20% is
     a share of.

.. dropdown:: v2.57.3: L11 Section Openers Reworded, Not Yet Published (2026-12-03)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides and lecture page (not yet published):** the
     openers of ten sections and parts no longer say that a part or a section
     "gave", "asks" or "said" something. They state the fact or say what we
     do next: "We found three causes" where it read "The last part gave three
     causes".

.. dropdown:: v2.57.2: L11 Slides, a Corrected Slide Number and a Label Moved, Not Yet Published (2026-12-03)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** on "Three networks,
     one chain", the NVIDIA row names the slide the chain comes from; it
     still read "slide 7" after two overview slides were added before that
     slide. On "TransFuser", the label "waypoints" is above the two boxes
     and no longer touches them. The description of the 3D lap view, read
     by screen readers, names the map of the lap and no longer a slide
     number.
   - **L11 lecture page (not yet published):** eleven sentences reworded
     to say where a thing is in plain words. The heading "Where GP5's model
     sits" is now "Where GP5's model fits".

.. dropdown:: v2.57.1: L11 Slides, Three Slides Redrawn With Boxes and a Corrected Animation, Not Yet Published (2026-12-03)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** "A quieter detector
     helps, not more data" shows its three training set-ups as three boxes,
     each with the offset weight as a bar and the laps finished as 20 marks.
     "The bound is a worst case" sets what the bound says next to what our
     lap measured. On "Conditional imitation", the moving dots follow the
     arrows, the speed and the command each send one, and the command box
     reads "Route's command". A divider with a long title no longer prints
     over the header.
   - **L11 interactive slides, later the same day:** "The general result"
     gives the reason first, then the bound in a box and the numbers that
     follow its two sliders in a second box.

.. dropdown:: v2.57.0: L11 Gets Three Overviews That Say Where Each Part Fits, Not Yet Published (2026-12-03)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture (not yet published):** three short overviews, each a plain
     definition and a table of its parts with links to the sections that
     cover them: end-to-end learning in four parts and end-to-end driving in
     five parts (in the Introduction), and behavior cloning in four parts (in
     Imitation Learning).
   - **L11 interactive slides (not yet published):** the same three overview
     slides. Each slide that opens a part shows the list of parts with its
     own part filled in, and every slide's header names its part.

.. dropdown:: v2.56.1: L11 Slides, One "try it" Badge and a Turn Drawn as a Turn, Not Yet Published (2026-12-03)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** the badge in a slide's
     header reads "try it", and the "try it" marks beside the controls are
     gone. On "Training the clone", the three lanes are drawn to scale and
     the third one curves, as the middle of turn 1 does.
   - **L11 lecture (not yet published):** the table of three pairs under
     "Training the clone" names each pair without its distance along the
     lap, as the slide does.

.. dropdown:: v2.56.0: L11 Training the Clone Is Clearer, and the Slides Show What Is Live, Not Yet Published (2026-12-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture (not yet published):** "Training the clone" says where the
     8 in 1442.6 / 8 comes from (the AV drives at 8 m/s) and names the three
     inputs of a pair: the detector reports the offset and the heading, and
     the map gives the curvature ahead.
   - **L11 interactive slides (not yet published):** a small Live badge in
     the header marks every slide with something to click or move. The three
     lanes on "Training the clone" are larger. The section number on a
     section's opening slide runs through a few digits before it settles.
     "What the clone sees" no longer has a "Draw again" button.

.. dropdown:: v2.55.2: L11 Interactive Slides, Part Names Corrected, Not Yet Published (2026-12-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** five sentences that
     pointed to a part by an old name now use its current name: "Why the Clone
     Fails", "Fixing the Clone" and "Scoring a Driver".

.. dropdown:: v2.55.1: L11 Interactive Slides, Less Text on One Slide, Not Yet Published (2026-12-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** the slide "One dataset
     from two cars" has less text. The lecture page keeps the full
     explanation.

.. dropdown:: v2.55.0: L11 Explains the Clone's Lane Detector, Not Yet Published (2026-12-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture (not yet published):** a new part, "The clone's lane
     detector", says why the clone's detector reports with an error while the
     expert reads the true state, and names a real lane detector, Ultra Fast
     Lane Detection. Step 2 of behavior cloning names the constant 1 in X.
   - **L11 interactive slides (not yet published):** the two road figures on
     "Who the expert is" are larger.

   .. rubric:: References

   - **L11 references:** add Qin, Wang and Li (2020), Ultra Fast
     Structure-aware Deep Lane Detection.

.. dropdown:: v2.54.1: L11 Interactive Slides, Two Sentences Made Clearer, Not Yet Published (2026-12-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** Step 2 of behavior
     cloning says that the last column of X is a constant 1, the column the
     table names bias. Step 4 says that the comparison is with an object
     detector.

.. dropdown:: v2.54.0: L11 Interactive Slides Get a Break Timer and One Slide per Step, Not Yet Published (2026-12-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** "Behavior cloning in four
     steps" is now four slides, one step each, with a larger figure. A new
     slide, "The clone's lane detector", says why the clone's detector reports
     with an error while the expert reads the true state, and names a real
     lane detector, Ultra Fast Lane Detection (Qin, Wang and Li, 2020). The
     slides have a break timer (the Break button, or the B key). The road on
     the title slide has street lamps, lit in the dark theme. The deck taught
     in class is shorter; this web copy keeps every slide.

.. dropdown:: v2.53.0: L11 Explains Imitation Learning, DAgger and Learned Features, Not Yet Published (2026-11-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture (not yet published):** Imitation Learning opens with a
     definition of imitation learning and its family of methods, sorted as
     Osa et al. sort them. Behavior cloning compares ALVINN, NVIDIA and the
     clone. A new part explains how NVIDIA's data comes from two cars, with
     the steering stored as 1/r. DAgger gets a definition: a way to train a
     network, not a network. The Reinforcement Learning section walks through
     its loop in four steps on the lap. A new part of Inside the Networks
     shows how a network learns its features: PilotNet layer by layer with its
     weight counts, a small network that learns to find the lane lines from the
     steering label alone, and what NVIDIA found inside its network. Who builds
     which design now names Autoware and Apollo as modular stacks and explains
     Waymo's hybrid driver part by part. The interactive slides were updated.

   .. rubric:: References

   - **L11 references:** add the Autoware architecture page and Apollo's
     README.

.. dropdown:: v2.52.0: L11 Reinforcement Learning on Our Lap, Not Yet Published (2026-11-27)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture (not yet published):** the Reinforcement Learning section
     now runs reinforcement learning on the lecture's lap: the loop, a reward
     for lane keeping (the distance driven before a wheel leaves the lane), and
     450 tries in which a policy with the clone's three inputs learns, with no
     expert, to finish every test lap. It ends with why imitation learning still leads in
     driving. The interactive slides were shortened; GP4 and GP5 stay on this
     page.

.. dropdown:: v2.51.1: L11 Defines the Expert, Not Yet Published (2026-11-27)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture (not yet published):** "Ways to Learn a Driver" opens with
     a definition of the expert, the three kinds the lecture uses (a person, a
     program that reads the true state, a trained driver) and what an expert
     gives. The references add Osa et al. (2018).

.. dropdown:: v2.51.0: L11 Follows the Map of the Field, Not Yet Published (2026-11-27)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 lecture (not yet published):** the page follows the interactive
     slides: Introduction (who builds which design), Imitation Learning (six
     parts on behavior cloning, then cost learning and a model of the world),
     and Reinforcement Learning. Each part opens with what it is about. New
     figures of NVIDIA's network and diagrams, the Tesla Model 3 and GP5, and
     a "More detail" box with the modular pipeline each field used before
     end-to-end learning.
   - **L11 quiz and exercises:** seven new quiz questions (32 in all) and a
     sixth exercise.
   - **L11 references:** the slides' 48 numbered references, each with the
     sections that cite it.

   .. rubric:: Glossary

   - Six L11 terms: causal confusion, cost learning, MILE, recovery data,
     reinforcement learning and TransFuser.

.. dropdown:: v2.50.0: Parts and Section Banners in the L11 Interactive Slides, Not Yet Published (2026-11-25)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** the four long sections
     (Introduction, Behavior Cloning, DAgger, and Modular or End-to-End) are
     split into parts, each opened by its own slide, and every slide names its
     section and part at the top left. Section and part slides carry a banner.
     The four quiz checks left the slides; their questions are in the L11 quiz.
     In full screen on a wide screen, the slide fills the screen from edge to
     edge, and pressing the up arrow twice opens the contents. 114 slides.

.. dropdown:: v2.49.0: Shorter Text on Six L10 Interactive Slides (2026-11-22)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** six of the wordiest slides say the same with
     fewer words: the conditions on the distance along the road, Werling's
     cost, the two "Try it" slides on the 324 candidates, holding a speed
     against drag, and the ghost car. Every number stays the same. Zooming is
     turned off in full screen.

.. dropdown:: v2.48.0: Every L10 Interactive Slide Has a Number (2026-11-22)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** every slide now shows its own number, from 1
     to 148, including the four quiz checks and the demo slides, so typing a
     slide number reaches any of them. These numbers no longer match the PDF's
     page numbers.

.. dropdown:: v2.47.0: Shorter Text on Six L11 Interactive Slides, Not Yet Published (2026-11-22)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** six of the wordiest slides
     say the same with fewer words: the expert's rule, how a small error
     compounds, why the offset weight is too small, the general result, a slow
     model needs a fast partner, and how GP4 scores your stack. Every number
     stays the same.

.. dropdown:: v2.46.0: Cleaner Quiz Checks in the L10 and L11 Interactive Slides (2026-11-22)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** each quiz check opens with its question, with
     no line of instructions above it.
   - **L11 interactive slides (not yet published):** the same change to the quiz
     checks; the DAgger card has no title, and its loop is drawn in white on the
     green panel; on "Where that leaves us", the check mark no longer covers the
     first bullet.

.. dropdown:: v2.45.0: L11 Interactive Slides Gain a DAgger Card, Not Yet Published (2026-11-22)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** a new slide opens the
     DAgger section with DAgger at a glance: what it fixes, who drives, who
     labels, how the data grows, and how many test laps the clone finishes
     before and after DAgger.

.. dropdown:: v2.44.0: Search and Quiz Checks in the L10 and L11 Interactive Slides (2026-11-21)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** Ctrl+K searches the slides by their words.
     Four "Check" slides each ask a question from the L10 quiz; click an
     answer to see whether it is right and why. Definition, conclusion and
     warning boxes carry the same icons as the PDF slides, and code in the
     dark theme is grey instead of amber.
   - **L11 interactive slides (not yet published):** the same search, checks
     and icons. The gains slide is split in two, each gain drawn as a
     modular stack above an end-to-end driver.

.. dropdown:: v2.43.0: L11 Interactive Slides Reworked, Not Yet Published (2026-11-21)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** the reworked deck, 100
     slides. The slide number at the top right reads "Slide N / 100": click
     it, type a number or press G to jump to a slide.

.. dropdown:: v2.42.0: L10 Interactive Slides Updated (2026-11-21)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** the slide number at the top right now reads
     "Slide N / 108": click it, type a number or press G to jump to a slide.
     A new slide fades in, with no camera motion. Sliders and buttons go back
     to their start when you leave a slide, and nothing on a slide moves when
     you change a control.
   - **L10 cover:** the University of Maryland seal, and a road scene where
     the AV's lidar marks red points on the car ahead.
   - **L10 slides:** the references slides say "References" in their top
     left corner, and Next Class has its own design.
   - **L10 lecture:** the interactive panels follow the slides again.

   .. rubric:: Site

   - **Reference cards:** a click on a citation pins its card and a second
     click closes it; Esc no longer closes a pinned card.

.. dropdown:: v2.41.1: L11 Adds Alpamayo 2 Edge, Not Yet Published (2026-11-21)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 (not yet published):** the VLA section adds NVIDIA's Alpamayo 2
     Edge, a 2B-parameter model built to run in the car: its 64 waypoints out
     to 6.4 s, and 160 ms to 190 ms per answer on DRIVE AGX Thor-X (1.3 m to
     1.5 m driven at 8 m/s). Two new reference cards; the interactive slides
     show it too.

.. dropdown:: v2.41.0: L11 Interactive Slides and Dark Figures, Not Yet Published (2026-11-21)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11 interactive slides (not yet published):** the slides as a web
     page you can try: drive the clone on any of the 20 test laps, change the
     detector noise and watch the fitted offset weight, step through DAgger.
     The L11 page links them once L11 is published.
   - **L11 figures** have a dark version that the dark theme shows.
   - **L11 lecture:** the DAgger data line now says a wheel left the lane on
     two of the five DAgger laps, but no lap reached the 1.6 m stop.
   - **L10 overview:** the interactive slides line no longer splits the
     sentence about the "More detail" boxes from the lecture notes line.

.. dropdown:: v2.40.0: L11 Rewritten for the New Deck, Not Yet Published (2026-11-21)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L11, End-to-End Driving (not yet published):** the lecture, exercises,
     quiz and references pages are rewritten to follow the new L11 deck:
     behavior cloning on one lap of Town01, compounding error, DAgger,
     conditional imitation, end-to-end architectures, VLA models, and open-loop
     against closed-loop evaluation. The page appears when L11 is published.
   - **Lecture schedule:** the L11 row lists the new deck's topics.

   .. rubric:: Glossary

   - **L11 terms** follow the new deck: compounding error, conditional
     imitation, open-loop error, policy and privileged information are new;
     DriveTransformer and reinforcement learning are gone, and DAgger no longer
     claims an error that stays constant.

.. dropdown:: v2.39.5: L10 Slide 96 Shows the Controller Node Live (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides, slide 96:** the controller node's diagram is
     live. Click a part or a topic to see which inputs feed the steering and
     which feed the speed, or run one control step to watch the lock step:
     messages in, Pure Pursuit, the PID, and the command out to the node
     that steps CARLA.

.. dropdown:: v2.39.4: L10 Section View, Slide Ranges and Numbers (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides, section view:** each row of cards shows its
     slide range on the left, and a card you point at grows a little and
     shows its slide number.

.. dropdown:: v2.39.3: L10 Drag Windows Open on a Click (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, slide 74 and its Try it panel:** the rolling resistance and air
     drag windows start closed; click a title to open its window.

.. dropdown:: v2.39.2: L10 Interactive Slides on Phones (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** on a phone, swipe left or right, or tap the
     large arrows, to change slides. Turned sideways, the slide fills the
     screen; held upright, a note asks you to turn the phone.

.. dropdown:: v2.39.1: L10 Panels on Phones, Lighter Math (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 lecture:** the Try it panels fit a phone screen: one column, rows
     that wrap, and a wide table or formula scrolls on its own. On the
     trajectory panels, the lane labels are no longer cut, and the first
     figure's description names its colors correctly.

   .. rubric:: Site

   - **Math:** the site loads MathJax for TeX only, so pages with Try it
     panels load faster.

.. dropdown:: v2.39.0: L10 Lecture, Nine New Try It Panels (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 lecture:** nine new "Try it" panels for parts the slides do not
     show: the two errors, Stanley's law, the steering delay, throttle
     saturation, MPC's plans, Werling's cost weights, the two timings, the
     pedal split and the actuators. Each uses the numbers of the text
     around it; a value the text does not give is marked "chosen for this
     example".
   - **L10 interactive slides:** full screen (F) fills the screen with the
     slide, and slide 35 draws its curves gradually only on the first visit.

.. dropdown:: v2.38.0: L10 Lecture, Try It Panels and References on Hover (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 lecture:**

     - 43 "Try it" panels from the interactive slides sit in the lecture,
       each after the part it shows: sliders, step tables, plays and
       animations, in light and dark. The text around them is unchanged.
     - Hover a citation, such as "(Werling et al., 2010)", to see the full
       reference in a card beside it. Click the citation to keep the card
       open.
     - The first two figures, the layer stack and the lecture's flowchart,
       follow the site's theme.
   - **L10 interactive slides, slide 74:** rolling resistance has its own
     window with the tire, and air drag a new one: the AV seen from above,
     the air pushed aside, and a speed slider that computes the air drag.

.. dropdown:: v2.37.4: L10 Interactive Slides, References on Hover (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** hover a citation, such as "(Werling et al.,
     2010)", to see the full reference in a card beside the slide, with its
     number and links. Click the citation to keep the card open.

.. dropdown:: v2.37.3: L10 Interactive Slides, Pure Pursuit Formulas and Plan Colors (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:**

     - Slide 95, step 5: the two Pure Pursuit formulas appear under the
       zoomed sketch, each with its result, and the sketch labels the
       wheelbase they use.
     - Slide 4: each plan has its own color and track (plan 1 blue, plan 2
       green), so the new plan no longer hides the old one.

.. dropdown:: v2.37.2: L10 Interactive Slides, Pure Pursuit Zoom on Slide 95 (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides, slide 95:** clicking step 5 (compute the
     steering angle) zooms in on the AV and labels the three Pure Pursuit
     quantities on the sketch: the angle to the lookahead point, the radius
     of the arc and the wheel angle, with the lecture's numbers. The slow
     play stops when you leave the slide.

.. dropdown:: v2.37.1: L10 Interactive Slides, Changed Values in Orange (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:** the numbers and words a slider or a button
     changes are now dark orange instead of teal, which was hard to see on the
     light theme. The help window's color key has a line for it.

.. dropdown:: v2.37.0: L10 Interactive Slides, Live Values and a Step-by-Step Control Loop (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 interactive slides:**

     - The page carries its own fonts, so every slide fits in any browser.
       Before, a browser without Fira Sans used a wider font and the text ran
       past the bottom of some slides (slide 85 among them).
     - Slide 4 plays one second with a road under the two clocks: the AV moves
       0.4 m at each control step and gets a new plan at each planning cycle,
       and the table row of each clock flashes when it fires.
     - Slide 95 walks through one control step, one step at a time: click a
       step, or play them all slowly. A sketch with the lecture's numbers shows
       what each step computes.
     - When you move a slider or press a slide's button, the numbers and words
       it changes turn teal.
     - The help window (H) says how the slides are made.
     - The Read the Docs version menu sits flush in the bottom-right corner.

.. dropdown:: v2.36.6: GP3, GP4 and LiDAR SLAM Figures in Light and Dark (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Group Projects

   - **GP3 and GP4:** the flowchart that shows how the projects connect
     follows the site's theme.

   .. rubric:: Pre-Read Material

   - **LiDAR SLAM:** seven figures follow the site's theme. The visual SLAM
     reading and GP1 and GP2 keep their white figures for now (camera images,
     and figures whose input recordings are not at hand).

.. dropdown:: v2.36.5: Filters Reading in Light and Dark (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read Material

   - **Nonlinear filters:** all 23 figures have a light and a dark version and
     follow the site's theme.

.. dropdown:: v2.36.4: L1, L3, L4, L5 and L6 Figures in Light and Dark (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L6, L5, L4, L3 and L1:** the generated figures have a light and a
     dark version and follow the site's theme: L6 63, L5 48, L4 41, L3 6,
     L1 1. Photos and camera images inside a figure keep their colors.
   - **Kept on a white background:** figures drawn by hand, photos and
     screenshots, and six L4 figures whose cell colors are the data (gray
     levels, color channels, a feature map).

.. dropdown:: v2.36.3: L7 Figures in Light and Dark (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L7, Lecture, More detail and search steps:** 39 figures have a light
     and a dark version and follow the site's theme. The figures drawn by hand
     and the map photos keep their white background.

.. dropdown:: v2.36.2: L8 Figures in Light and Dark (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L8, Lecture and More detail:** every figure but three has a light and a
     dark version and follows the site's theme. In the dark theme the cars
     drawn from the side are light, and the flowcharts have no panel behind
     them.
   - **L9 and L10:** four figures (two grids, the drive-by-wire sketch and the
     lane-change setup) lose their remaining white panel.

.. dropdown:: v2.36.1: L9 Figures in Light and Dark (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L9, Lecture and More detail:** every figure has a light and a dark
     version and follows the site's theme.
   - **All themed figures:** a figure that shares its file name with another
     lecture's figure now finds its dark version too.

.. dropdown:: v2.36.0: L10 Figures in Light and Dark (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Lecture:** 59 figures have a light and a dark version and follow
     the site's theme, with no white box around them in the dark theme.
     Twelve keep their white background for now: eleven versions made for
     these pages only, and one screenshot.
   - **L10, Interactive Slides:** the figures, plots and flowcharts follow the
     light and dark themes.

.. dropdown:: v2.35.1: L10 Interactive Slides, Readable Figures (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Interactive Slides:** no label in a figure is cut off, crossed
     by a line or covered by a car, at any slider position. The tire of
     slide 74 turns, and slide 76's PID diagram is live, with each term's
     value and the pedal it presses. The left and right arrows always
     change the slide, and the overview shows only the title.
   - **L10, Lecture:** the car in the Ackermann and bicycle model figures
     is drawn in the same light blue-gray as in the interactive slides.

.. dropdown:: v2.35.0: GP5 Project Setup, L10 Slide 35 Live (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP5:** a new section, Setting Up the Project: the ``gp5`` branch,
     the Python packages, how to reach CARLA's ``agents`` module (the
     ``pip`` package does not include it), the folder structure, and a table
     of the files you create and the GP4 files you reuse.

   .. rubric:: Lectures

   - **L10, Interactive Slides:** slide 35 is a live plot. Sliders set the
     AV's speed and the end of each worked move, and the curves draw
     gradually, in time order.

.. dropdown:: v2.34.6: GP5 Model Diagram (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP5:** the model's three parts are drawn as a diagram instead of a
     text sketch, with the size of each vector and which parts are frozen
     or trained. A box under the diagram explains each part.
   - **GP5:** the throttle limit is 0.75 everywhere on the page, the
     ``max_throttle`` of GP4's starter code. Task 2 said 0 to 1.

.. dropdown:: v2.34.5: L10 Interactive Slides, Contents and Wheel Angles (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Interactive Slides:** the table of contents follows the cover
     again, and the Ackermann slide shows each front wheel's angle in a
     close-up of the front axle.

.. dropdown:: v2.34.4: L10 Interactive Slides, Diagram Fixes (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Interactive Slides:** the state boxes of slide 9 fit their
     labels, and the check marks on the section diagrams are centered.

.. dropdown:: v2.34.3: L10 Interactive Slides in the Menu (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Interactive Slides:** a page of their own in the L10 menu,
     after the lecture notes.

.. dropdown:: v2.34.2: L10 Interactive Slides, Worked Steps as Lists (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Interactive Slides:** worked steps are lists, one step per
     line, and the trajectory-candidate frames have a key for their dots,
     crosses and cars.

.. dropdown:: v2.34.1: L10 Interactive Slides Open (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Interactive Slides:** the button now opens the slides; the
     page itself was missing from the site.

.. dropdown:: v2.34.0: L10 Interactive Slides (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Interactive Slides:** the slides from class as a web page you
     can try, opened from the L10 page: sliders, tables you step through row
     by row, and the 324 trajectory candidates generated live. It runs in
     the browser, with nothing to install.

.. dropdown:: v2.33.1: GP5 Task 2 in Words (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP5, Task 2:** the model is described part by part, with its sizes;
     you write its code.

.. dropdown:: v2.33.0: GP4 Behavior Tree and Optional GP5 (2026-11-20)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP4, Task 4:** the behavior is now a behavior tree, built from the
     node types of L10's hands-on (Condition, Action, Sequence, Fallback),
     in place of the state machine. The four behaviors, their order, the
     speeds, the points and what the tests expect are the same. Pull the
     updated starter: three files changed (``behavior_core.py``,
     ``behavior_node.py``, ``test_gp4_behavior.py``).
   - **GP5 is posted, optional and not graded:** end-to-end driving with a
     vision-language-action model on your own pipeline. No points, no
     deadline, nothing to submit.

.. dropdown:: v2.32.0: GP4 Planning and Control (2026-11-19)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP4 is posted:** Planning & Control, due Thursday, Dec 10 (the
     Thanksgiving week is not counted). Your robotaxi drives a trip across
     Town01 on your own GP1 to GP3 pipeline: a route planned with A*, Pure
     Pursuit and a PID, and a behavior layer that stops for red lights,
     people and cars. The page has a video of our reference driving the trip.
   - **Final Project page:** the GP4 row is added to the table of group
     projects.

.. dropdown:: v2.31.1: Schedule Change for Lectures 10 to 13 (2026-11-14)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Syllabus

   - **Course Schedule:** no class on 11/12. L10, Trajectory Generation &
     Control, is taught on 11/19, with Quiz 4, which covers L9, Motion
     Planning. L11 moves to 12/03 and L12 to 12/10. L13 becomes a
     pre-recorded lecture, with the Automotive Cybersecurity reading. L11 to
     L13 are for general knowledge; GP4 does not need them. The project dates,
     Quiz 5 and the GP4 deadline do not change.

.. dropdown:: v2.31.0: Lecture 10 Exercises (2026-11-14)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Exercises:** a new page with four take-home exercises, not
     graded, each with worked guidance: a speed profile for another curve,
     one Pure Pursuit step by hand (and where the 0.7 rad limit cuts in),
     the speed PID at a 12 m/s target (the gap P leaves, and how large the
     clamp must be), and a quintic lane change over 5 s. Linked from the
     L10 page.

.. dropdown:: v2.30.0: Lecture 9 Published (2026-11-14)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L9: Motion Planning is published:** the lecture notes, Going Further
     (the appendix), the hands-on code page, the exercises, the quiz and the
     references, all in the lectures menu. They follow the slides shown in
     class: configuration space, collision checking with circles, the Frenet
     frame, sampling and scoring candidate paths, behavior (FSMs, the lane
     change as a game), and the garage planners (grid search, hybrid A*,
     RRT, RRT*).

   .. rubric:: Glossary

   - **L9 terms:** the section is now "L9: Motion Planning", and each L9
     term links to the lecture.

.. dropdown:: v2.29.0: Lecture 10 MPC Walkthrough, Choosing a Controller, No Exercises Page (2026-11-14)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, MPC by its four steps:** every MPC section uses the idea's four
     steps, predict, optimize, apply, repeat. The definition opens the
     part. "Step 1, Predict" covers the full bicycle model and the 729
     candidate plans 2 m before the curve; "Step 2, Optimize" scores them
     (path error plus steering effort) and keeps the lowest; "Steps 3 and 4,
     Apply and Repeat" draws the best plan's 60 steps and says why only step
     1 is applied; a new diagram puts the four steps together. Our MPC sets
     only the steering; the speed comes from the speed profile.
   - **L10, "Choose a Steering Controller":** where Pure Pursuit, Stanley and
     MPC each fit. The five-run comparison table moved into the Snider
     "More detail" box.
   - **L10, "Weigh MPC Against Pure Pursuit and Stanley":** the limits and
     the model rows say what they mean.
   - **L10, wording:** the test road's bend is a curve, not a turn; "jumps
     in the path" are breaks in the path.
   - **L10, "Let a Computer Drive":** what a CAN bus and an ECU are, in one
     sentence each.
   - **L10, "Summary":** in a summary box, with the behavior layer and the
     quintic; the "Today" box left "Next Class".
   - **L10, Longitudinal Control, rewritten in order:** the car's speed model
     (pedals, the 0.75 throttle cap, engine lag, rolling resistance and air
     drag), then P, I and D each defined before its run, saturation before
     windup, the clamp and how to size it, the full formula, the pedal split
     and a table of every run. D, the clamp size and the formula are sections
     again, no longer "More detail" boxes.
   - **L10, "Keep Three Clocks Apart":** the planning cycle (0.5 s), the
     control step (0.05 s) and the simulation step (0.01 s), named wherever
     they appear.
   - **L10, drive-by-wire:** a car without drive-by-wire and the same car
     with the CAN bus and the ECUs, both drawn on the car.
   - **L10, "Hand Over" sections:** at the end of each part, what the
     flowchart box just finished produced and how the next box uses it.
   - **L10, key rules:** five more key boxes: a behavior tree needs no arrow
     between behaviors, a curve caps the speed, steer for a curvature, scale
     the lookahead with the speed, and size the anti-windup clamp.

   .. rubric:: Removed

   - **L10 exercises page.**
   - **L10, three unused images** (no page showed them).

   .. rubric:: Quizzes

   - **L10 quiz:** five new questions on MPC's plan and score, its inputs,
     and choosing a controller (26 questions).


.. dropdown:: v2.28.4: Lecture 10 Worked Trajectory and New Figures (2026-11-12)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, "Read a Trajectory: Where and When, Second by Second":** a worked
     example that reads one trajectory second by second. "Compare Path
     Tracking and Trajectory Tracking" now follows it, inside Trajectory
     Generation.
   - **L10, drive-by-wire:** one section, "Let a Computer Drive: One Command,
     from the Program to the Wheels". The actuators, the command chain, the
     ECUs, CAN, the 8-byte layout and fail safe are in its "More detail"
     box.
   - **L10, "Step 3, What Is Left":** a new section after the superstate.
     The superstate removes the arrows every behavior shares, not the 7
     arrows between the behaviors; adding a behavior shows when a behavior
     tree pays off.
   - **L10, "Read the Formula on Candidate A":** a new figure shows
     :math:`d_0`, :math:`\Delta d\, q(u)` at :math:`s` = 80 m and the flat
     part after :math:`s_0 + L`; writing all 31 candidates is now its own
     section.
   - **L10, figures:** motion lines behind every moving car; car B, the
     moving car in the left lane, in dark red; the moving-car scene and the
     two timings drawn along the road in :math:`s` and :math:`d`, the timings
     with the collision circles.
   - **L10, "Notation":** how to read :math:`d`, :math:`\dot d`,
     :math:`\ddot d`, :math:`\dddot d` and the same for :math:`s`, before
     the sections that use them.
   - **L10, curvature in two sections:** a top view of the corner with the
     circle that fits each arc, and where 0.1000 and 0.1673 come from
     (``Town03.xodr``'s arcs, 1.75 m outside the lane's center); then the
     curvature graph, zoomed on the corner, in the same colors.
   - **L10, "Work One d(t)":** a figure of where it starts and where it must
     end; then one lateral quintic worked with numbers (a "More detail"
     box solves its three equations step by step):
     its six coefficients, and d, its speed and its acceleration second by
     second.
   - **L10, the quintic:** why Werling et al. use it, in two sections right
     after its definition: the six conditions as a table, and why the start
     fixes :math:`a_0` to :math:`a_2` and the end :math:`a_3` to :math:`a_5`;
     then the least jerk; the 18 samples across in their own section; where the two
     counts of 18 come from.
   - **L10, planning along the road in three sections:** what :math:`s(t)`
     must do (five numbered conditions to keep a speed, six to stop); why a
     quartic keeps a speed; the 18 samples along. A "More detail" box works
     one quartic, from 10 to 6 m/s in 4 s. A new figure shows where
     :math:`s(t)` starts and where it must end, for one move of each kind.
   - **L10, Werling's cost in two sections:** each cost read in words, then
     what raising each weight does. Two "More detail" boxes: the costs term
     by term (where 720 and 12 come from), and the two worked examples scored
     with each weight tried.
   - **L10, the drive in three sections:** the plans at 2.0 s (stop), 2.5 s
     (go behind car B) and 7.0 s (pass), each with its own figure. Car B is
     7.5 m/s faster than the AV at 2.5 s, not 5 m/s.
   - **L10, Test Turn and Speed Profile:** the section opens with the two
     ways to tell the controllers where and how fast (a trajectory, or a
     path plus a speed profile), and a new section says why we use the
     second.
   - **L10, the test turn:** a shorter path description; curvature read as
     the heading's turn per meter (0.1000 rad, 5.7°); a "More detail" box on
     where the radii come from in ``Town03.xodr``; the steps in curvature
     come from the map, which draws corners from lines and arcs.
   - **L10, speed profile step 2:** explained in words; the two distances
     are worked in a "More detail" box.
   - **L10, the steering delay:** a new figure of the wheel's answer to a jump
     in the command (the delay, then the lag); the other steering models
     moved to a "More detail" box.
   - **L10, our simulation:** each value says why it was chosen.
   - **L10, Ackermann steering geometry:** a box names the model's two
     issues: one angle per front wheel, and no sideways sliding.
   - **L10, the bicycle model in two places:** Vehicle Modeling keeps the
     turn rate; the full state and four equations open MPC, which predicts
     with them.
   - **L10, Pure Pursuit:** three steps, one figure each, the last zoomed
     on the car with δ, L and R; the steering law drawn on the AV and tied to
     step 3's rule; the four steps the node runs; the 3, 5 and 10 m runs on
     the road; the lookahead trade-off with a legend; the speed-scaled
     lookahead is one rule for straight road and curve.
   - **L10, Stanley:** the idea drawn at the front axle; the race facts and
     Snider's comparison in a "More detail" box.
   - **L10:** "curve" instead of "corner"; CARLA Implementation now follows
     the Control-to-Actuator Interface.
   - **L10 quiz and exercises:** section titles they point to match the
     lecture again.
   - **L10, Trajectory Generation in subsections:** Step 1: Sample, Step 2:
     Score, Step 3: Check, Steps 4 and 5: Pick and Repeat, Explain the
     Result, and Track a Path or a Trajectory.
   - **L10, the two timings, in three steps, after the planner:** the same
     path at two speeds; both checked against car B, moment by moment; why
     one crashes. They explain the planner's result (slow to 7 m/s, let car B
     pass); the trajectory definition now opens the planner part.
   - **L10, Path Generation:** last class's path planner is now its own
     section; Trajectory Generation starts at the moving car and says why a
     path cannot plan around it. In the flowchart, the local planner box
     reads "a path (L9) or a trajectory (today)".
   - **L10, last class's candidates:** the figure marks both lane centers;
     why no candidate passes on the right; a new section compares the same
     lane change over 20, 30, 40 and 60 m (60 m, never sampled, would have
     been cheaper).
   - **L10, two key boxes:** a path planner works in meters (a distance
     ahead, maneuver lengths); a trajectory planner works in seconds (a time
     ahead, durations). Both sample sets are fixed beforehand.
   - **L10, "Let the Planner Sample Trajectories":** last class's loop for
     paths beside Werling et al.'s loop for trajectories (sample, score,
     check, pick, repeat); each section after it opens with its step.
   - **L10, the quintic:** split in two sections. The first says what
     :math:`d(t)` must do; the second says why a quintic meets it, from
     Werling et al. and last class's S curve.
   - **L10, "From 31 Candidates to One Path":** a summary of the six steps
     that pick last class's path, before the moving car.
   - **L10, "Compare the Two Timings":** the two timings' numbers in a table,
     in their own section after the figure.
   - **L10 order:** Control-to-Actuator Interface is now the last section,
     after CARLA Implementation. "Measure the Steering Delay" moved into Test
     Turn and Speed Profile, before the simulation whose steering delay it
     explains.
   - **L10:** "The Turn" is now "Test Turn and Speed Profile". The test
     path's map has no tags, and the curvature section says what the steps
     mean for the controllers.
   - **L10, Ackermann, bicycle and dynamic bicycle model figures:** redrawn
     for the course, with numbered tags; the bicycle figure says it is drawn
     for a 5 m turn.


.. dropdown:: v2.28.3: Lecture 10 Checked and Reordered (2026-11-12)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 corrections:** the speed PID's gains in the course's simulation
     (:math:`K_i` = 0.3, clamp 1 m) are kept apart from the CARLA controller
     node's defaults (:math:`K_i` = 0.05, clamp 2.0); of the 162 trajectory
     candidates that end in the left lane, 135 hit car B and 27 are too
     hard; Stanley's front axle tracks closer than its rear only at
     :math:`k` = 1; each MPC input is held for 1 s (729 candidates).
   - **L10 order:** the recap of last class's path now opens Trajectory
     Generation, and the recap of the behavior layer opens Scaling the
     Behavior Layer.
   - **L10, behavior trees:** a road scene before the two ticks; the two
     leaf types in the node table; what an FSM and a behavior tree each gain
     and cost; our script and its new GUI, and the libraries for Python and
     ROS 2 (py_trees, py_trees_ros, BehaviorTree.CPP).
   - **L10, "why a polynomial":** the box that finds 10, −15 and 6 now starts
     from what the curve must do, with two new figures.
   - **L10:** "Plan Along the Road" is back in the notes as a section; every
     "Goal:" is in bold.

   .. rubric:: References

   - **L10:** py_trees, py_trees_ros and BehaviorTree.CPP.


.. dropdown:: v2.28.2: Lecture 10 Flowchart and Section Openings (2026-11-12)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10 flowchart, corrected:** it now uses L9's boxes. The behavior layer
     and the local planner come first; the planner's path, and the behavior
     layer's target speed, go to the controller node, which caps the speed
     in the curves (the speed profile) and steers along the path. The
     section is now titled "From the Inputs to a Steering Command".
   - **L10, Longitudinal Control and CARLA Implementation:** "In this
     section" lists only what the section covers in class.


.. dropdown:: v2.28.1: Lecture 10 Recap Made Clearer (2026-11-12)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, "Write Every Candidate with One Formula":** says what
     :math:`d(s)` is, the path's sideways offset at a point :math:`s`, and
     lists the lane shifts and the stop behind separately.
   - **L10, new section "See Two Candidates on the Road":** candidates A and
     B drawn on the road before the costs are applied.
   - **L10, path tracking against trajectory tracking:** the table's rows
     say what each controller follows, where its speed comes from, what
     happens when the AV is 1 s late, and which controllers use it today.


.. dropdown:: v2.28.0: Lecture 10 Published (2026-11-12)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L10, Trajectory Generation & Control:** the lecture notes, exercises,
     quiz and references are online. The notes follow the slides in class
     order. What was cut from class for time sits in closed **More detail**
     boxes right after the part it explains; the quiz and the exercises do
     not use them.
   - **More detail links:** a slide's "More detail" link opens the notes at
     its box, and the box opens by itself.

   .. rubric:: Glossary

   - **L10 section:** its terms now link to the L10 page.


.. dropdown:: v2.27.0: Lecture 9 Topics and Two Glossary Terms (2026-11-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **Lectures table:** the L9 row now lists the limits on how the AV
     moves, the lane change as a game (Nash equilibrium), MDPs beside finite
     state machines, and RRT* beside RRT.

   .. rubric:: Glossary

   - **End-to-End Driving:** moved to the L9 section, with the definition
     from Chen et al. (2024). L11 links to it.
   - **Markov Decision Process (MDP):** new, in the L9 section.


.. dropdown:: v2.26.4: GP3 Dates Moved (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP3:** posted Tuesday, November 3, and due Friday, November 20 (was
     Sunday, November 1, to Thursday, November 19). The suggested schedule
     moves with it and still leaves three days of slack.
   - **Final Project page:** the GP3 row says 18 days, due Fri, Nov 20.

   .. rubric:: Syllabus

   - **Course Schedule:** GP3 posted (Tue, Nov 3) in Week 10, and GP3 due
     (Fri, Nov 20) in Week 12.


.. dropdown:: v2.26.3: GP3 Links Its EKF Reading (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP3, At a Glance:** a new "Pre-read" row links the Nonlinear Filters
     reading, which teaches the EKF that Task 2 asks you to build. Before, the
     link was only inside the Task 2 dropdown.


.. dropdown:: v2.26.2: Reference Titles and a Glossary Link (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **L6, L7 and L8 references:** a period now goes after the closing quote
     of a title or a quoted sentence, as on the rest of the site.

   .. rubric:: Glossary

   - **RRT\*:** the entry is now "RRT* (RRT star)", so a link to it lands on
     RRT* and not on RRT.


.. dropdown:: v2.26.1: Lecture 9 Topics (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **Lectures table:** the L9 row now lists what Lecture 9 covers:
     configuration space, the Frenet frame, sampling and scoring paths,
     collision checking with circles, behavior as a finite state machine,
     and grid search, hybrid A* and RRT in a parking garage.


.. dropdown:: v2.26.0: Filters Reading, Definitions First and an Easier EKF Section (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read

   - **Nonlinear Filters reading, "Words This Page Uses":** 14 short
     definitions at the top, before you meet the words: mean, standard
     deviation and variance, bell curve, the plus-or-minus notation, 1-sigma
     and 2-sigma, probability density, random draw, state, covariance and
     :math:`P`, noise, transpose and inverse, belief, uncertainty ellipse
     and slope.
   - **EKF section:** every worked number now checks by hand; the range's
     changing slope is explained with the line-of-sight angle; the time step
     :math:`k`, the noise terms and atan2 are explained where they first
     appear; a new example shows how the EKF can settle on a wrong position
     while :math:`P` keeps shrinking.
   - **Corrections:** the mean is the average, not the most likely value;
     "spread" now always means :math:`\sigma`; in the EKF hands-on, the
     position and heading errors are RMS errors, and "inside
     :math:`1\sigma`" counts the heading only, as the code computes it.


.. dropdown:: v2.25.0: Filters Reading, the UKF Steps Rewritten (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read

   - **Nonlinear Filters reading, "Place, push, rebuild":** rewritten with the
     heading example. It shows where each sigma point and weight comes from,
     checks that the points keep the bell curve's mean and spread, and works
     out the UKF's answer, 16.94 m plus or minus 2.12 m, step by step. The
     symbols come last, in a box.


.. dropdown:: v2.24.2: GP3 Team Size (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP3:** the team is your GP2 team, and you submit on the ``gp3`` branch
     of your team's repository. Most teams are three students.


.. dropdown:: v2.24.1: Filters Reading, the Range Example Repeated (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read

   - **Nonlinear Filters reading:** the range-to-a-sign scene and its graph,
     from the first figure, now appear again right before the figure of the
     EKF's tangents, so you do not have to scroll back to it.


.. dropdown:: v2.24.0: GP3 Drives Given (2026-11-02)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP3: you no longer record your own drive.** We recorded a 90 s drive
     for each rig, with your rig's GNSS antenna. Download your rig's file
     from the link on Canvas (``team_1_gp3_drive.tar`` for rig A, up to
     ``team_5`` for rig E), check it with ``SHA256SUMS`` and unpack it, as
     the new section "Your Team's Drive" shows. Tasks 2 to 4 run on it.
   - **GP3 Task 1** is now "Your Node and Your Drive": you still extend your
     GP1 node to record ground truth, and recording a drive with CARLA is
     optional. The rubric checks your tests, your GNSS mount in the YAML,
     and ``drive_info.txt`` and ``playback.txt`` from the given drive.


.. dropdown:: v2.23.0: Filters Reading, Every Figure Redrawn (2026-11-01)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read

   - **Nonlinear Filters reading:** every figure is now labeled in words
     and explained in a "Reading the figure" box: the EKF's tangents, the
     range to a landmark, the EKF's covariance on a bend, the banana-shaped
     belief, the UKF's sigma points and the particle filter in the tunnel.
   - **Line or curve:** the first figure now shows, from above, the AV
     scene behind each of its three graphs.
   - **Bell curves:** every bell curve and histogram has a labeled y axis,
     the probability density, and the box says what its height means. The
     curve example now compares itself with the straight-line example, row
     by row.
   - **Corrections:** the EKF's ellipse after 3 s is 1.58 m the long way,
     :math:`75^\circ` from the heading, and 0.30 m the short way. In the
     tunnel, the third cluster sits at 568 m, and the weighted average stays
     more than 10 m off until 20.9 s.


.. dropdown:: v2.22.0: Filters Reading, First Figures Redrawn (2026-11-01)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read

   - **Nonlinear Filters reading:** the first four figures are redrawn with
     words on the figure instead of numbered tags: why a matrix gives only
     straight lines, the road from above, and a bell curve pushed through a
     straight line and through a curve, read in three steps. Each figure now
     has a short caption and a "Reading the figure" box that explains it,
     and so do the run 1 and run 2 figures.
   - **What a bell curve is:** the reading now says what ":math:`20 \pm 1`
     m" means (a bell curve with its mean and spread) before it uses one.


.. dropdown:: v2.21.1: Clearer EKF Figures in the Filters Reading (2026-11-01)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read

   - **Nonlinear Filters reading:** a new top view shows the AV on the road at
     30° from east and where it can end up. The close-up of run 1 and the plot
     of run 2 are redrawn with each line and point labeled in words, so you
     can read them without the caption.


.. dropdown:: v2.21.0: Reading on the EKF, UKF and Particle Filter (2026-11-01)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read

   - **New reading: Nonlinear Filters, EKF, UKF and Particle Filter.** Read it
     before GP3 Task 2. It shows why the Kalman filter breaks on a curve, how
     the EKF uses the Jacobian, how to check a Jacobian with finite differences,
     how the UKF and the particle filter work without one, and how to check a
     filter with NIS. It follows the Lecture 3 slides and figures.

   .. rubric:: Assignments

   - **GP3:** Task 2 points to the new reading.


.. dropdown:: v2.20.0: GP3 Fusion and Localization (2026-11-01)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Assignments

   - **GP3 is posted:** Fusion & Localization, due Thursday, Nov 19. You
     record a drive with your GP1 node, build an EKF for your rig's GNSS
     antenna, place GP2's detections on the map with the LiDAR, and track
     them on the map with your GP2 tracker. The page shows how GP1 and GP2
     feed GP3, and a video of our reference running on a demo drive.
   - **Final project page:** GP3 is in the table of group projects.


.. dropdown:: v2.19.1: GP3 Posted Nov 1 (2026-10-30)
   :icon: tag
   :class-container: sd-border-success

   - **Syllabus**: GP3 is posted on Sunday, Nov 1, not on Oct 29. Its due
     date stays Thursday, Nov 19.
   - **Assignments**: the Final Report runs from Week 12 (posted Nov 19) to
     Week 15 (due Dec 17). Week 14 has a class; only Week 15 has none.


.. dropdown:: v2.19.0: Final Report Scenarios (2026-10-30)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Final Project

   - **Final Report:** three evaluation scenarios instead of five: urban
     intersection, pedestrian crossing and adverse weather. Highway merging
     and the construction zone are removed, because both need a lane change
     in closed loop, which no group project builds.


.. dropdown:: v2.18.9: Lecture 8 Junction Shading (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** the junction is shaded tan in the map figure and in the
     figure of the true futures, as in the later Lecture 8 figures. Captions
     and alt text say so.


.. dropdown:: v2.18.8: Lecture 8 Review, Figures and Reading Material (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** "car A" everywhere the lecture means car A. Scoring
     says that ADE, FDE, minADE and minFDE are computed afterwards, from the
     truth, never while the AV drives, with a new figure of the two loops.
     A hit is defined (FDE of 2.0 m or less). minADE and minFDE are defined
     in plain words. New figures: car A on its candidate lanes (Step 1),
     three left-turn modes on a time line, the two runs from above, and a
     side view of what a PET bar is. Step 2's graph reads in driving order;
     Step 3 defines the likelihood; Step 4 defines the prior. New summary of
     several futures; a behavior model is defined in Other Drivers. The two
     runs are named run #1 and run #2.
   - **Reading material:** the map-aware predictor's detailed results, its
     calibration, where it goes wrong, hands-on part 3, and the IDM written
     out and worked by hand move to Going Further; the lecture page keeps a
     summary of each.
   - **Quiz and exercises:** the calibration and IDM-by-hand questions are
     removed (that material is now reading); Exercise 7 covers gap acceptance
     only.
   - **Glossary:** new entry: behavior model; the likelihood entry gains the
     lecture's example; the FDE entry defines a hit.

.. dropdown:: v2.18.7: Lecture 8 Fit, CTRV and Separate Runs Explained (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** Step 1 defines the fit; the CTRV section says what
     CTRV and CTRA are for; the three physics predictions from t = 0 are
     marked as separate runs made to compare the models; the junction
     section no longer names Town01.

.. dropdown:: v2.18.6: Lecture 8 Verdicts for Each Predictor (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** CTRV and the map-aware predictor each end with a clear
     verdict: CTRV beats CV only once a turn is under way, for about a
     second; the map's lanes pick the right path near a junction, often at
     the wrong speed, so the AV keeps a CV mode too.

.. dropdown:: v2.18.5: Lecture 8 When to Trust Constant Velocity (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** one clear answer on constant velocity, the same in
     every section: trust it only for short horizons with no maneuver ahead,
     and keep it as one mode and as the fallback near a junction. Step 2
     shows its 50 horizons in a table; the turn rate has a definition.
   - **Glossary:** the constant velocity entry says when to trust it; new
     entry: turn rate.
   - **Quiz and exercises:** the 0.049 rad/s answers say in plain words where
     the number comes from.

.. dropdown:: v2.18.4: Lecture 8 Hands-On Answers and Run 2 (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Hands-on, part 1:** the answers to "when can you tell that car A slows
     down, and that it turns", measured in the simulation.
   - **Lecture page:** constant velocity has a definition box; Step 1 says
     why the fit uses 1.5 of the 2 s of track; run 2 explains A's 3.0 s gap
     and where the 0.86 m error comes from.

.. dropdown:: v2.18.3: Lecture 8 Tempe Explained (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** the Tempe section says why the ADS predicted her
     along the lane while it tracked her moving across: each path started
     from her class's goal, and only a pedestrian could get a path from its
     sideways motion.
   - **Quiz:** Question 21's answer gives the same reason.

.. dropdown:: v2.18.2: Lecture 8 Clearer Explanations (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** Step 1's figure has a legend for the band and the dot,
     and the text says what the graph shows. The three levels of motion model
     (Lefèvre's word), the 17.3 m in the map steps, and the 6.0 s gap in gap
     acceptance are explained in words.
   - **Quiz:** the map question's answer no longer quotes numbers that only
     the Going Further page shows.

.. dropdown:: v2.18.1: Lecture 8 Colors and Clearer Steps (2026-10-29)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Figures:** car A and its path are green, the predicted lane paths
     magenta, so the red cross where A's turn crosses the AV's lane stands
     out. The browser hands-on uses the same colors.
   - **How far ahead to predict:** the story comes first, then the reaction
     time, braking time and stopping time, each named and explained. The
     figure shows the obstacle and that the AV is moving.
   - **Lecture page:** clearer wording in the scene, physics models,
     scoring and several futures sections; the 5 s horizon says why it was
     chosen.
   - **Exercises:** Exercise 1's answers explain the average braking speed.
   - **Quiz:** the horizon question's answer gives the 1.83 s to spare.

.. dropdown:: v2.18.0: Lecture 8 Renamed Trajectory Prediction, New Sections (2026-10-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **New title:** Trajectory Prediction and Behavior Modeling, on the
     lecture, the schedule, the syllabus and the glossary.
   - **Lecture page:** a new section defines trajectory prediction, road
     user, track, trajectory and horizon. The Tempe section has a figure of
     her path against what the ADS predicted, and says why it never
     predicted her crossing. A new section shows the tracker's one step
     against the planner's 50. Three discussions: trusting the
     probabilities, a learned predictor on our streets, and drivers who
     react to the AV.
   - **Figures:** the vehicles are sharp vector icons in every figure and in
     the browser hands-on.
   - **Quiz:** Question 21's answer follows the new Tempe section.
     **Exercises:** Exercise 4's answer says what the planner does with a
     wider region.
   - **Code page:** lists ``vehicle_icons.py`` and its icons.

   .. rubric:: Lecture 7

   - **Next class:** names L8 by its new title.

.. dropdown:: v2.17.0: Publish Lecture 8, Prediction and Behavior Modeling (2026-10-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture 8 is open:** the lecture, Going Further (appendix), code,
     exercises, quiz and references pages, and the hands-on that runs in the
     browser. The glossary's L8 section is published and its terms link to
     the L8 index.

   .. rubric:: Pre-Read Material

   - **Foxglove:** the reading that goes with L8, a second viewer for ROS 2
     topics, live or recorded, shown on a demo of L8's predictions.

.. dropdown:: v2.16.2: Lecture 8 Figure Label (2026-10-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** the opening figure's input box names only L5's tracks.
     Still hidden until Lecture 8 is published.

.. dropdown:: v2.16.1: Lecture 8 Introduction (2026-10-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture page:** the opening note tells how L5's tracks and L7's map
     lead to prediction, and the figure below it lists two outputs: where
     each road user will be and how sure that is, and which of several
     futures, how likely. Still hidden until Lecture 8 is published.

.. dropdown:: v2.16.0: Lecture 8 Hands-On in the Browser (2026-10-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Code page:** a link to the hands-on running in the browser: one tab for
     each of the four parts, with the same now slider and questions, and a tab
     where you edit ``l8sim.py`` and run every part again. No Python is needed
     on your computer. Still hidden until Lecture 8 is published.

   .. rubric:: Tools

   - **make_l8_handson_html.py:** builds that page from the lecture8 scripts
     of the course's Python repo.

.. dropdown:: v2.15.1: Lecture 8 Wording (2026-10-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Lecture and Going Further pages:** shorter wording that matches the
     revised slides, and one correction: with no turn ahead, the most likely
     mode does worse than CV (FDE 3.91 against 3.64 m). Still hidden until
     Lecture 8 is published.

.. dropdown:: v2.15.0: Lecture 8 Audit, New Test Set and New Figures (2026-10-28)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Test set:** the simulated drivers no longer drift above their cruising
     speed before a turn, so every test-set number is new (2476 predictions).
     The pages now say where CV's misses come from (cars braking for a turn)
     and split the 95% region check into straight and turning routes.
   - **New sections:** a graph of the speed each path expects (Step 2),
     calibration of the predicted probabilities, and post-encroachment time
     (PET). New figures show the stopping distance, the dataset windows, when
     each future puts car A in the AV's lane, the calibration check and PET.
   - **Corrections:** the IDM's gap term, the MTR quote, the average of two
     futures, minADE and minFDE, gap acceptance, Waymo's World Decoder, and
     several arithmetic steps. The quiz gains questions on PET and
     calibration; the glossary gains Calibration (Prediction) and
     Post-Encroachment Time. These pages stay hidden until Lecture 8 is
     published.

.. dropdown:: v2.14.2: GP1 Rig Tool Pitch Sign (2026-10-26)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Tools

   - **make_team_configs.py:** ``--answers`` now uses CARLA's sign for the
     camera pitch, so each rig's matrix matches the one CARLA computes from
     the same mounts. The rig table in GP1 is unchanged.

.. dropdown:: v2.14.1: Lecture 8 Wording (2026-10-25)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **Several Futures and Using the Map:** three notes now say plainly what
     minADE and minFDE check, why car A's prediction scores well (under the
     2 m miss threshold), and what A's speed shows. Still hidden until
     Lecture 8 is published.

.. dropdown:: v2.14.0: Lecture 8 Follows the Revised Slides, and a Foxglove Reading (2026-10-25)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 8

   - **All pages** follow the revised slides: Learned Predictors is now part
     of the lecture, with a new section on what Waymo and Tesla say they use;
     ADE and FDE each get a formula; a flowchart shows the plan for car A;
     Step 3 shows the bell curve and reads its formula in words; the IDM is
     split into its acceleration, the gap it wants, and car B by hand. The
     References page groups the learned predictors' sources, and the Code
     page points to the new Foxglove reading. These pages stay hidden until
     Lecture 8 is published.

   .. rubric:: Pre-Read Material

   - **Foxglove: A Second Viewer for ROS 2:** a new reading that goes with
     Lecture 8, with a live demo of the lecture's predictions on CARLA
     (``l8_foxglove_demo``), a layout to import, and six exercises. Hidden
     with Lecture 8.

   .. rubric:: Lectures

   - **Schedule:** L8's Key Concepts list the learned predictors as lecture
     content.

   .. rubric:: Glossary

   - **L8 (not yet published):** new terms Learned Predictor and Marginal
     Prediction.

.. dropdown:: v2.13.0: Lecture 7 Published (2026-10-24)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 7

   - **Route Planning is open:** the lecture, Going Further, the step by
     step searches, code, exercises, quiz and references. One trip in
     Town01, from the map file to a weighted graph, lane change edges in
     Town03, three edge costs, re-planning on GP4's two triggers, and the
     route as maneuvers.

   .. rubric:: Lectures

   - **Schedule:** L1 to L7 are open.

   .. rubric:: Glossary

   - **L7: Route Planning:** the section is published, and its terms link
     to the lecture.

.. dropdown:: v2.12.0: Lectures 7 and 8 Follow the Reviewed Slides (2026-10-24)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 7

   - **All pages** follow the reviewed slides: the pipeline from the map
     file now splits into the toy graph, searched by hand, and the routing
     graph GP4 uses; Town01 has 124 segments; the turn speed comes with a
     worked example and three slides on reading a curve's radius, from the
     map file and from the waypoints. Eight detail slides moved to Going
     Further. The quiz and exercises use only the lecture's main content,
     and a new first exercise finds the trip's start in the map file. The
     Code page quotes the scripts' output: 160 waypoint pairs from
     ``get_topology()``. These pages stay hidden until Lecture 7 is
     published.

   .. rubric:: Lecture 8

   - **Lecture, Going Further, code, quiz, exercises and references** are
     rewritten from the slides: one Town01 junction and three road users,
     physics models, scoring a prediction, several futures, the map's lanes
     with Bayes' rule, and drivers who react to each other. These pages
     stay hidden until Lecture 8 is published.

   .. rubric:: Lectures

   - **Schedule:** the Key Concepts for L7 and L8 list what each lecture
     now covers. L1 to L6 are open.

   .. rubric:: Glossary

   - **L7 (not yet published):** Toy Graph, Waypoint Graph and Weighted
     Graph are new; Routing Graph now means the waypoint graph with lane
     change edges.
   - **L8 (not yet published):** 17 terms from the slides, among them ADE,
     FDE, minADE, minFDE, miss rate, CTRV, the Intelligent Driver Model and
     critical headway.

.. dropdown:: v2.11.0: Lecture 7 Pages Follow the Slides (2026-10-24)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 7

   - **Lecture, appendix, code, quiz, exercises and references** are
     rewritten to follow the slides: one trip in Town01, from the map file
     to a routing graph, lane change edges in Town03, three edge costs,
     re-planning on GP4's two triggers, and the route as maneuvers. These
     pages stay hidden until Lecture 7 is published.

   .. rubric:: Lectures

   - **Schedule:** the Key Concepts for L7 now list what the lecture
     covers.

   .. rubric:: Glossary

   - **L7 (not yet published):** 29 new terms from Lecture 7, among them
     road, carriageway, route, path, trajectory, routing graph, segment,
     junction, edge cost, travel time, hysteresis and maneuver.
     Configuration space moved here from L9, which now lists it under
     "Also used here". A* Search, Dijkstra, Lanelet2 and OpenDRIVE follow
     the lecture's wording.

.. dropdown:: v2.10.1: GP2 Fixes from a Full Check (2026-10-17)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP2, weight:** GP2 is graded out of 100 points and counts for 40% of
     the group-project grade, which is 34.0% of the final project grade and
     27.2% of the course grade. The Projects page now lists 100 points for
     GP1 and GP2; the weights did not change.
   - **GP2, individual grade:** 60% team grade for GP2 plus 40% peer review
     score, as before; the page now says "team grade" where it said "project
     grade".
   - **GP2, lectures:** L2 (projection) is listed with L3, L4 and L5.
   - **GP2, Task 2:** start ``ros2 launch`` from the package root, where the
     weights are; ``replay_drive.py`` takes ``--topic <name>`` if your GP1
     camera does not publish on ``/carla/camera/rgb/image``.
   - **GP2, Task 3:** the AP and mAP follow L4's appendix without COCO's
     limit of 100 boxes per image, as ``check_coco.py`` already did.
   - **GP2, data:** ``gt_boxes.load_frame`` reads the depth, semantic and
     meta files and gives the image's path.
   - **GP2, wording:** shorter in a few places; no task, point or date
     changed.

.. dropdown:: v2.10.0: Lecture 6 Matches the Slides (2026-10-17)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 6

   - **Lecture, appendix, quiz, exercises, code and references** follow
     the final slides: scan registration with ICP and a k-d tree, ICP's
     second step in six named steps, four ways to score a scan and which
     one an AV uses when, scenes that cannot pin down the pose, and the
     pose graph built in Python. The pose graph example uses sigmas of
     0.5 m and 0.3 m, as on the slides.
   - Mentions of the removed NIS plot are gone. Figures are the slides'
     current ones.

   .. rubric:: Schedule

   - Lecture 7 is now called **Route Planning**.

.. dropdown:: v2.9.2: SLAM Pages Link Their Code (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read Material

   - **SLAM with a LiDAR** and **Visual SLAM** link to the code that
     measured them, ``lecture6/slam`` in the course's Python repository.
     Run it and you get the same numbers.

.. dropdown:: v2.9.1: GP2 Fixes from a Full Check (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP2, commands:** the RT-DETR-L check in the submission checklist
     loads ``rtdetr-l.pt``. Results go to ``../results/gp2/`` from the
     package root, where the folder tree puts them. The install uses
     ``python3 -m pip install --user --break-system-packages``.
   - **GP2, tests and grading:** source ROS 2 before the tests. Task 3
     checks with ``check_coco.py`` first; ``grade.py`` also runs the Task 4
     tracker, so it comes once Task 4 works. Run your chosen confidence cut
     last, then copy ``results.json``.
   - **GP2, smaller fixes:** ``*.pt`` in ``.gitignore``, how to record
     ``node_hz.txt``, a CPU note, the Google Drive download tips, a fuller
     submission checklist, ``README.md`` in the folder tree, two L5 line
     ranges, and the ID-switch count in a figure's description.
   - **GP1:** the folder name uses your team number (``GP1_Team3``), and
     the rig table says which rig each team has (Team1 has rig A, up to
     Team5 with rig E).
   - **Projects page:** GP1 and GP2 are posted.

   .. rubric:: Syllabus and site

   - Ranges and pauses written with words instead of dashes, in the
     syllabus and the projects page. No date changed.
   - The tooltips of the top bar icons are readable in dark mode.
   - The GP2 pre-read is marked "read before you start GP2".

.. dropdown:: v2.9.0: SLAM Reading Pages (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Pre-Read Material

   - **New: SLAM with a LiDAR.** The SLAM problem, EKF-SLAM, FastSLAM and
     grid maps, and graph SLAM solved by Gauss-Newton, with a LiDAR front
     end and Scan Context loop detection. Every number is measured on a
     simulated world or on the L6 drive.
   - **New: Visual SLAM.** The camera model, ORB features, stereo depth,
     PnP tracking, a bag of visual words and a robust back end, measured on
     the L6 route recorded with a stereo camera.
   - The pre-read titles no longer start with "Pre-Read:".

   .. rubric:: Lectures

   - **L6:** the SLAM section links to the two new reading pages.

   .. rubric:: Projects

   - **GP2:** the At a Glance box links to the starter code. Before copying
     the starter, a warning shows how to check that none of its files
     already exists in your package. The test command is explained part by
     part.

.. dropdown:: v2.8.7: Teams of Three (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Syllabus and projects

   - **Teams have 3 students**, not 4: the syllabus, the projects page and
     GP1 to GP4 now say so. Teams form in Week 3.
   - **GP1:** the suggested schedule's total is 35 person-hours, the sum of
     its steps, about 12 hours each for a team of three.
   - **GP2:** how a team of three splits the four coding tasks, and "The
     Situation" now sits in one box.

.. dropdown:: v2.8.6: GP2 Opening Image (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP2:** an opening image, as on GP1: the night street, the
     perception lead's three questions, and the two detectors' boxes.

.. dropdown:: v2.8.5: Project Summary Boxes Follow the Theme (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP1 and GP2:** the "At a Glance" box was dark in light mode. It now
     follows the light and dark themes.

.. dropdown:: v2.8.4: GP2, Add the Instructor as a Collaborator (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP2, Submission:** add the instructor, GitHub user ``rubixcubic``, as
     a collaborator on your private repository. It is now a step of its own
     and an item on the checklist.

.. dropdown:: v2.8.3: GP2, Your Archive's Name (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP2, Your Team's Drives:** your archive is named after your team
     number on Canvas, for example ``team_3_drives.tar`` for Team3.

.. dropdown:: v2.8.2: GP2, Check Your Download (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP2, Your Team's Drives:** a new step checks that your archive
     downloaded completely (``SHA256SUMS``, in the same folder as the
     archives). The page now gives the archive sizes: 1.1 GB to 2.8 GB.

.. dropdown:: v2.8.1: Quiz Answers Hidden Until You Open Them (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Quizzes

   - **Lectures 3 to 6:** the correct option of a multiple-choice question
     was printed in bold, so the answer showed before you opened its box.
     All options now look the same; the answer is only in the box.

.. dropdown:: v2.8.0: Lecture 6 and GP2 Published (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **Lecture 6 (Localization & SLAM)** is published: lecture notes, Going
     Further, the hands-on code page, quiz, exercises and references. The
     glossary's Lecture 6 terms now link to it.
   - **Lecture 4 and the glossary:** "mAP\@0.5" showed as an email link; it
     is plain text again.

   .. rubric:: Projects

   - **GP2: Perception (YOLO vs. RT-DETR)** is posted. You grade the two
     pretrained detectors on your team's own recorded drives, by day and by
     night, and track their detections in the image.

   .. rubric:: Pre-read

   - **New: Grading a Detector and a Tracker.** IoU, precision and recall,
     AP, mAP\@0.5 and mAP\@0.5:0.95, ID switches and MOTA, one step at a
     time. Read it before GP2, Task 3.

.. dropdown:: v2.7.4: Projects in Preparation (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Projects

   - **GP3 and GP4** are being updated to match GP2. They stay hidden;
     nothing new to open yet.

.. dropdown:: v2.7.3: GP2 Moves to Wednesday, October 14 (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Syllabus

   - **GP2 is posted on Wednesday, October 14 (Week 7)**, not with GP1's
     deadline on October 11. It is still due on Thursday, October 29.
   - **GP2 trains no models.** It compares the two pretrained detectors
     from L4, YOLOv8s and RT-DETR-L, on your own CARLA drives. The project
     table and the hardware note now say so.

   .. rubric:: Lectures

   - **Lecture 4:** the "This week" box gives the new GP2 date.

.. dropdown:: v2.7.2: Lecture 6 in Preparation, Continued (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **Lecture 6 (Localization & SLAM)** is still being written and stays
     hidden; nothing new to open yet.

.. dropdown:: v2.7.1: Lecture 6 in Preparation (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **Lecture 6 (Localization & SLAM)** is being written. Its pages stay
     hidden until its slides are final; nothing new to open yet.

.. dropdown:: v2.7.0: Lectures Renumbered, 13 in Total (2026-10-10)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture numbers

   - **The lectures after L5 move down by one**, so there is no gap: L6 is
     now Localization & SLAM, L7 Navigation & Route Planning, L8 Prediction,
     L9 Motion Planning, L10 Trajectory Generation & Control, L11 End-to-End
     Driving, L12 Simulation & Testing, L13 System Integration & Safety.
     The old L6 (tracking and deep fusion) is part of L5.
   - Updated on the schedule, the lectures page, the pipeline figure in L1,
     the glossary and every lecture page that names another lecture. Older
     entries in this changelog keep the numbers they had at the time.
   - **Glossary filter:** one button per published lecture.

.. dropdown:: v2.6.0: Lecture 5 Published (2026-10-10)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 5: Perception II, 3D Detection, BEV, Fusion & Tracking

   - **Lecture notes** for the whole deck: 3D detection, segmentation, BEV
     and occupancy, fusion, and tracking.
   - **New page: Going Further**, the deck's appendix (inside CenterPoint,
     one pixel onto the grid, Lift and Splat by hand, BEVFormer, the match
     distance, tracking in industry).
   - **Quiz** (38 questions) and **exercises** (7) on the class material,
     and **references** for every source the slides cite.

.. dropdown:: v2.5.0: Lectures 6 to 14 Hidden, GP1 Date, L5 Overview (2026-10-09)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lectures

   - **Lectures 6 to 14 are hidden** until their slides match the syllabus.
     They open one at a time; the Lectures page still lists the plan.
   - **L5 overview rewritten** to match the deck: 3D detection,
     segmentation, BEV and occupancy, fusion and tracking, with five
     learning objectives. The next lecture is L7, Localization and SLAM.
   - **L5 code page:** the tracking exercise's totals corrected to the
     table students work from (NN 13.0 or 11.3, GNN 11.3).
   - **Figures** in L3 and L5 that were transparent now have a white
     background, so they read on the dark theme.

   .. rubric:: Syllabus and assignments

   - **GP1 is due, and GP2 is posted, on Sunday, October 11**: on the
     schedule, the GP1 page, the assignments page and the L4 overview.

   .. rubric:: Glossary

   - **Duplicates merged** (EKF, UKF, extrinsic and intrinsic calibration,
     complementarity, time of flight), five entries no lecture covers
     removed, and every dash taken out.

.. dropdown:: v2.4.0: New Look, Colored Schedule and a Larger Glossary (2026-10-09)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Site

   - **New logo** in the navbar, one for each theme. The navbar text next to
     it is gone, since the logo already names the course.
   - **Light theme** uses a warm sand palette.
   - **The version menu** (bottom right) follows the site's theme, with
     rounded corners.
   - **Course code:** the home page links the two code repositories,
     ``enpm818z-fall-2026-carla-python`` and ``enpm818z-fall-2026-carla-ros``.

   .. rubric:: Syllabus and pre-reads

   - **Course schedule in color:** pre-reads, quizzes and assignments each
     have their own color, and the Thanksgiving recess row is tinted.
   - **Pre-reads in the schedule**, in the week each one is due.
   - **Further reading** added to the Development Environment and
     Automotive Cybersecurity pre-reads.

   .. rubric:: Lecture 3

   - **Matched to the deck:** the reading slide "Matrices can only scale and
     add" is now on the lecture page; the particle filter figure text and the
     UKF worked example agree with the deck.
   - **Exercise 3** states the motion-model rules it uses, so it no longer
     depends on the appendix.

   .. rubric:: Glossary

   - **108 new terms** from L1 to L4 and the L5 code page, and 31 entries
     corrected against the lectures.

.. dropdown:: v2.3.0 -- L3 Updated to Slide Deck v3.0 (2026-10-04)
   :icon: tag
   :class-container: sd-border-success

   .. rubric:: Lecture 3: Probabilistic State Estimation & Sensor Fusion

   - **Lecture notes rewritten to follow the v3.0 deck**: the tunnel example
     with sign matches, the Kalman filter step by step, what breaks its
     assumptions, the EKF, and the NIS test. All figures now come from the
     deck.
   - **New page: Going Further**, the deck's appendix (worked models, the
     UKF and the particle filter in detail, notation).
   - **Quiz and exercises rebuilt** on the class material only; nothing
     from the appendix is tested.
   - **Glossary**: 23 new L3 terms; data association and fusion
     architectures moved to L6.

.. dropdown:: v2.2.0 -- L3 Released (2026-09-12)
   :icon: tag
   :class-container: sd-border-success

   Lecture 3 is now published. It was previously index only, with its
   notes, exercises, quiz and references held back while they were written.

   .. rubric:: Lecture 3: Probabilistic State Estimation & Fusion

   - **New Terminology section.** Variance, standard deviation, uncertainty,
     noise, bias and confidence are each defined before they are used, with
     worked numbers rather than formulas alone. Six GNSS readings of a car
     at a surveyed point run through the whole section, so the same data
     produces the mean, the variance, the sigma bands and the confidence
     interval.
   - **Formal definitions are now cited**: ISO 3534-1:2006 for variance and
     confidence interval, JCGM 100:2008 (GUM) and JCGM 200:2012 (VIM) for
     measurement uncertainty and coverage interval, and Gelman for credible
     regions. VIM is the same document L2 quotes for calibration.
   - **New Notation section** with three symbol tables covering statistics,
     the state and the two models, and the update. It also flags the two
     symbols that do double duty.
   - **The innovation is now written** :math:`\nu` **rather than**
     :math:`y`, because :math:`y` is the across-road coordinate in this
     lecture and the two collided in the NIS and Mahalanobis formulas. Most
     textbooks use :math:`y`, and the notes say so.
   - **New: What a Filter Is.** The word was previously used before it was
     defined. There is now a definition, four reasons a vehicle cannot just
     use the newest reading, and a note on where the name comes from.
   - **New: where uncertainty actually comes from.** :math:`R` is measured,
     reported by the sensor, quoted on a datasheet, or set by you in
     simulation. :math:`Q` is none of those and is always tuned. The notes
     also admit that the worked examples simply hand you a sigma.
   - **New: the lecture contains almost no AI, and says so.** A table dates
     each technique from 1936 to 1999, explains why classical estimation
     still decides where the vehicle thinks it is, and points at L4, L5, L6,
     L9 and L12 for the learned parts of the stack.
   - **Three new figures**: two Gaussians combining into a sharper third,
     the Kalman gain against the noise ratio, and a three step covariance
     ellipse sequence showing prediction growing the ellipse and the update
     shrinking it.
   - **Reordered.** Fusion architectures now comes before combining two
     estimates, so late fusion motivates the question instead of
     interrupting the path from the weighting formula to the Kalman filter.
   - **New roadmap** pairing every section with the question it answers, and
     a transition block between each pair of sections.
   - **Corrected a contradiction with L2.** An earlier draft had students
     run the tracker under CARLA weather presets. L2 measured that CARLA
     does not model LiDAR attenuation, so the exercise now says plainly that
     any degradation comes from a constant you inserted yourself.
   - Tempe is recalled in full, with the NTSB/HAR-19/03 timings, and is
     placed as the third question the other two depend on.

   .. rubric:: Exercises, Quiz and References

   - **Six exercises.** Exercise 5, the divergence hunt, is the centrepiece:
     a filter that reports 0.115 m of uncertainty while sitting 29.7 m from
     the truth, with a mean NIS of 475 against a band topping out at 5.02.
     Every figure in the exercises was computed and checked, not estimated.
   - Exercise 6 works a data association cost matrix by hand, including one
     detection that the gate rejects for one track and accepts for another.
   - **Quiz expanded to 36 questions** (19 multiple choice, 11 true or
     false, 6 short answer), covering variance, the meaning of a confidence
     level, filter consistency and track lifecycle.
   - **References**: new groups for filter consistency and divergence
     (Bar-Shalom, Fitzgerald, Mehra, Blackman and Popoli) and for the
     formal definitions above.

   .. rubric:: Site-wide

   - **Glossary: 57 new terms**, taking it from 189 to 246. L3 coverage goes
     from 12 tagged entries to 57, and L2 from 17 to 37. A **Z** section was
     added for Zero-Doppler Filtering and Zhang's Method, and the A to Z
     navigation line now includes it.
   - ``conf.py`` no longer excludes the L3 pages. L4 to L14 remain index
     only.
   - Fixed a verification step in :doc:`Using CARLA from Python
     </carla/carla-python>` that told students to check their install with
     ``carla.__version__``, which the 0.9.16 wheel does not define and which
     therefore always raised ``AttributeError``.


.. dropdown:: v2.1.0 -- L1 Rewritten from Slide Deck v1.0 (2026-09-03)
   :icon: tag
   :class-container: sd-border-success

   Lecture 1 was rewritten to match the **L1 slide deck v1.0**, and the
   syllabus and glossary were brought in line with it. L2--L14 are now
   index-only while their content is revised.

   .. rubric:: Lecture 1: Course Introduction & AV Landscape

   - **Corrected two widely misquoted figures.** Road deaths updated to
     ~1.19 million per year (WHO 2023). The "94% of crashes are caused by
     driver error" claim was replaced with what the NHTSA study actually
     found -- the *critical reason*, the last event in the causal chain --
     and an explanation of why the original phrasing is wrong. Removed the
     single-point market-size forecast in favour of a note that such
     forecasts differ by a factor of ten.
   - **New terminology sections**: the six DDT subtasks with the lecture
     that teaches each, the DDT fallback (both triggers, and why leaving the
     ODD is not a fault), and the minimal risk condition as a *design
     artifact* with a table of candidate MRCs and the assumption each hides.
   - **Rewrote the SAE levels** as two tables split at the standard's own
     dividing line, plus a new "Three Things the Levels Are Not" section
     (not a quality ranking, not an answer to "what can it do", not what the
     badge says).
   - **New**: the long tail and why simulation is a necessity rather than a
     convenience; disengagement rates and why miles-per-disengagement is
     close to useless as a comparison.
   - **New**: *From Concept to Public Roads* -- the seven-stage pipeline
     (Framework, Specify, Build, Validate, Argue, Approve, Operate) with
     seven sequence diagrams, HARA/SOTIF/TARA and what each produces, and
     the safety case.
   - **Rewrote both case studies** as diagnose-before-the-reveal exercises
     with the findings behind dropdowns. Tempe now identifies *tracking* as
     the technical heart and includes the full NTSB multi-causal finding;
     the October 2023 pullover incident is framed around the MRC as a design
     artifact and as a SOTIF hazard.
   - **New**: *Where the Simulation Ends* -- what CARLA models well, roughly
     and not at all, and why "0.83 mAP" is a claim about CARLA rather than
     about driving.
   - Updated the industry landscape: Level 3 has contracted (Mercedes Drive
     Pilot and BMW Personal Pilot withdrawn during 2026), and per-company
     ride counts were removed in favour of structural observations, since
     those figures change quarterly.
   - Added the ADS pipeline figure mapping each stage to its lecture and
     group project.

   .. rubric:: Exercises and Quiz

   - **Both are now explicitly marked not submitted and not graded**, and
     distinguished from the five graded in-class quizzes.
   - Exercises: six instead of five. New -- classify five anonymized real
     systems by SAE level; write an ODD then find three scenarios it lets
     through that you did not intend; choose an MRC for four situations
     (one of which has no safe answer); diagnose a shadow-braking failure as
     26262 vs. SOTIF. Each now ends with a reasoning box.
   - Quiz: 15 MC + 10 T/F + 5 essay, revised throughout. Removed questions
     resting on perishable deployment figures; added the DDT subtasks,
     fallback triggers, MRC assumptions, the levels-are-not framing, the
     94% misquote, disengagement denominators, the safety case, and the fact
     that a vehicle is still Level 2 throughout Stage 4.

   .. rubric:: Glossary

   - Added: AEB, Conspicuity, DDT Fallback, Disengagement, Driving Automation
     Feature, Fallback-Ready User, Geofence, OEDR, Remote Assistance, Remote
     Driving, Safety Case, TARA, Triggering Condition, UNECE R157 -- all
     tagged to L1.
   - **Corrected MRC**, which previously described it as a response to a
     critical system failure only; leaving the ODD reaches it too, and the
     entry now covers the design-artifact framing. Re-tagged L1 · L14.
   - Expanded DDT to the six J3016 subtasks. Softened the UNECE GTR entry to
     match the deck's more cautious wording.
   - Lecture tags for L2--L14 now point at each lecture's **index** page
     rather than its lecture page, so they keep resolving while that content
     is held back. L1 tags still point at the lecture page.

   .. rubric:: Syllabus

   - Grade breakdown replaced with the six-component split (GP1 10.2%,
     GP2 27.2%, GP3 17.0%, GP4 13.6%, Final Report 12.0%, Quizzes 20.0%).
   - **New**: peer review at 40% of each individual project grade, the Week 3
     team charter, letter-grade cutoffs, the regrade policy, and the
     generative AI policy with its disclosure requirement.
   - Schedule updated: teams form in **Week 3** (was Week 2) after an
     individual pass/fail setup milestone, and quizzes move to weeks 4, 6, 9,
     12 and 14.
   - Hardware minimum raised to an NVIDIA GPU with 8 GB VRAM and 16 GB RAM,
     with a note that a VM is not adequate.

   .. rubric:: Lectures 2--14

   - Each lecture now publishes **only its index page**. The lecture notes,
     exercises, quiz and references are excluded from the build via
     ``exclude_patterns`` in ``conf.py`` and carry a "materials in revision"
     note. No source files were deleted -- removing a lecture's entry from
     ``exclude_patterns`` republishes it.


.. dropdown:: v2.0.0 -- Full Curriculum Released: L4--L13 (2026-04-01)
   :icon: tag
   :class-container: sd-border-success

   Complete documentation for all 14 lectures of the ENPM818Z Fall 2026
   curriculum.

   .. rubric:: Lecture 4: Perception II -- BEV Perception & Occupancy Networks

   - BEV motivation, Lift-Splat-Shoot (LSS), BEVFormer (spatial/temporal
     attention), 3D occupancy networks, multi-camera fusion, nuScenes
     benchmarks, Tesla's BEV approach.

   .. rubric:: Lecture 5: Perception III -- Segmentation, Tracking & Temporal Reasoning

   - U-Net, DeepLabv3+/ASPP, instance and panoptic segmentation, SORT,
     DeepSORT, ByteTrack, tracking metrics (MOTA/MOTP/IDF1/HOTA),
     temporal reasoning methods.

   .. rubric:: Lecture 6: Multi-Sensor Fusion

   - Fusion architectures (early/intermediate/late), Kalman Filter
     predict-update cycle with full equations, EKF (Jacobian), UKF (sigma
     points), particle filter, filter comparison, data association
     (NN/GNN/JPDA/MHT), cross-attention fusion (BEVFusion), CARLA code.

   .. rubric:: Lecture 7: Localization & SLAM

   - GNSS/RTK, dead reckoning, visual/LiDAR odometry, EKF and particle
     filter localization, SLAM frontend (ICP, feature extraction,
     keyframes), SLAM backend (pose graph optimization, loop closure),
     LOAM/LeGO-LOAM/LIO-SAM/KISS-ICP, evaluation metrics (APE/RPE).

   .. rubric:: Lecture 8: Motion Planning

   - Planning hierarchy, bicycle model, Dijkstra, A*, RRT/RRT*, PRM,
     lattice planners, collision detection, diffusion-based planning
     (Diffusion Planner, DiffusionDrive), algorithm comparison.

   .. rubric:: Lecture 9: Trajectory Planning & Control

   - Path vs. trajectory, polynomial/spline generation, optimization-based
     planning, MPC (formulation, receding horizon), Pure Pursuit, Stanley
     controller, PID, controller comparison, emergency maneuvers.

   .. rubric:: Lecture 10: Prediction & Decision-Making

   - Trajectory prediction (physics/maneuver/interaction-aware),
     transformer-based prediction, multi-modal futures, behavior planning
     (state machines), imitation learning, DAgger, traffic scenarios.

   .. rubric:: Lecture 11: End-to-End Driving & Foundation Models

   - Modular vs. E2E debate, UniAD, DriveTransformer, VLA models
     (Alpamayo, DriveVLM), chain-of-thought reasoning, Tesla FSD v12,
     NVIDIA RL approach, safety/interpretability concerns.

   .. rubric:: Lecture 12: World Models & Simulation

   - World model definition, video prediction transformers, GAIA-3,
     NVIDIA Cosmos, Vista, generative scenario generation, sim-to-real
     gap, model-based planning (Dreamer), CARLA vs. world models.

   .. rubric:: Lecture 13: System Integration, Safety & Industry Outlook

   - Full AV stack architecture, ROS 2/DDS middleware, real-time
     constraints, ISO 26262 (ASIL, V-model), SOTIF, UNECE GTR on ADS,
     cybersecurity (ISO/SAE 21434), V2X (DSRC/C-V2X), industry outlook
     (US vs. China), robotaxi economics, ethics/liability, career paths,
     course summary.

   .. rubric:: Other Changes

   - Removed all old ENPM605 content from lecture4/ through lecture8/.
   - Created new directories for lecture9/ through lecture13/.
   - Updated lectures/index.rst toctree with all 14 lectures.
   - Each lecture includes: index, lecture notes, quiz (10 MC + 5 T/F +
     3 essay with hidden answers), and categorized references.


.. dropdown:: v1.2.0 -- L2 and L3 Documentation Released (2026-04-01)
   :icon: tag
   :class-container: sd-border-warning

   .. rubric:: Lecture 2: Sensor Technologies & Calibration

   - Lecture notes covering: complementarity principle (Luo 1989), camera
     systems (telephoto, fisheye, stereo, monocular depth), LiDAR (ToF,
     mechanical vs. solid-state), RADAR (Doppler effect, imaging radar,
     stationary object filtering risk), IMU (drift) and GNSS (signal
     blockage), IMU+GNSS fusion, intrinsic calibration (camera matrix K,
     distortion coefficients), extrinsic calibration (6-DOF transformation),
     sensor placement and coverage patterns, failure mode analysis (single
     point of failure, degraded mode, MRC), design trade-offs ($5K budget
     for highway vs. urban), industry sensor configurations (Waymo, Tesla,
     Cruise, Aurora, Mobileye).
   - Quiz: 15 multiple choice, 10 true/false, 5 essay questions with
     hidden answers.
   - References: sensor technologies, calibration tools, depth estimation,
     industry reports, textbooks.

   .. rubric:: Lecture 3: Perception I -- Object Detection (YOLO to DETR)

   - Lecture notes covering: perception in the AV stack (sensing ->
     perception -> planning -> control), perception inputs/outputs,
     taxonomy of perception tasks (low/mid/high-level), deep learning
     revolution (AlexNet to ResNet), YOLO evolution (v1 to v11 with
     COCO mAP), backbone-neck-head architecture, anchor-based vs.
     anchor-free detection, CIoU loss, training on custom data (with
     Python code), DETR architecture (encoder-decoder, object queries,
     bipartite matching via Hungarian algorithm), Deformable DETR, DINO,
     RT-DETR, YOLO vs. DETR comparison table, ROS 2 perception node
     deployment (with code), preview of BEV/occupancy/E2E.
   - Quiz: 15 multiple choice, 10 true/false, 5 essay questions with
     hidden answers.
   - References: detection papers, DL foundations, segmentation/tracking,
     datasets and benchmarks, tools and frameworks, textbooks.

   .. rubric:: Other Changes

   - Removed old ENPM605 exercise files from lecture2/ and lecture3/.
   - Updated lectures index with 13-lecture v2 curriculum schedule table.
   - Added L2 and L3 to the lectures toctree.


.. dropdown:: v1.1.0 -- Syllabus and Glossary Added (2026-04-01)
   :icon: tag
   :class-container: sd-border-warning

   .. rubric:: Syllabus (new)

   - Grade breakdown (30% assignments, 20% quizzes, 50% final project).
   - 15-week course schedule mapped to 13-lecture curriculum.
   - Cumulative assignment pipeline: A1 (sensors) -> A2 (perception) ->
     A3 (fusion/localization) -> A4 (planning/control) -> Final Project.
   - Final project with standard track (modular ADS) and advanced track
     (end-to-end driving).
   - Required software/tools and hardware recommendations.

   .. rubric:: Glossary (rewritten)

   - Replaced ENPM605 Python glossary with AV-focused terminology from
     L1--L3: 70+ terms across 22 letter sections covering sensors,
     perception, detection architectures, safety standards, CARLA
     concepts, and evaluation metrics.

   .. rubric:: Configuration

   - Set ``header_links_before_dropdown: 7`` to display all navbar items
     without overflow to "More" dropdown.
   - Set ``show_toc_level: 1`` for collapsed right-side TOC with scroll-
     based expansion.


.. dropdown:: v1.0.0 -- Initial Release (2026-04-01)
   :icon: tag
   :class-container: sd-border-success

   Initial release of the ENPM818Z Fall 2026 course documentation.

   .. rubric:: Course Structure

   - Course description and landing page (``index.rst``) with prerequisites,
     learning outcomes, grading, and required software.
   - CARLA Simulator section with overview, Python API reference, CLI options,
     troubleshooting, and performance tips.
   - CARLA setup guide for ROS 2 Humble (native Ubuntu 22.04).
   - CARLA setup guide for ROS 2 Jazzy (Docker on Ubuntu 24.04).

   .. rubric:: Lecture 1: Course Introduction & AV Landscape

   - Lecture notes covering: automated vehicles overview, key terminology
     (DDT, ODD, OES, ADAS vs. ADS), SAE J3016 levels, current industry
     landscape (2026), technical challenges, safety standards (ISO 26262,
     SOTIF, UNECE GTR), ADS development pipeline, course focus areas,
     course overview and assessment, development environment setup
     (Git, VS Code, Linux shell), and CARLA simulator introduction.
   - Quiz with 10 sample review questions.
   - References page with standards, government/policy, simulation tools,
     industry reports, textbooks, and coding standards.
