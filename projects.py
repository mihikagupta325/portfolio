"""
All of the portfolio's project content lives here.

Each project is a dict:
  id           the URL slug, so "robotics" lives at /projects/robotics
  title        the project name
  summary      the short blurb on the home page card and under the page title
  meta         the small line above the title on the project page
  card_meta    the same line on the home page card (first item left, the rest right)
  skills       the skill chips
  sections     the writeup, as {"heading": ..., "text": ...}
  media        photos and videos as {"file": ..., "caption": ..., "section": ...}.
               "section" is the heading the picture sits under, or None to put it
               in the gallery at the bottom. Files live in static/. Use .jpg/.png
               for photos, .mp4 for videos (with a matching _poster.jpg still),
               and "yt:VIDEO_ID" for a YouTube link.
  card_images  which files show on the home page card (videos use their poster)
  card_stack   True stacks the card images instead of side by side
  tones        backup colors for card tiles that have no image

The order of this list is the order of the cards on the home page.
"""

PROJECTS = [
    {
        "id": "tripod",
        "title": "The Camera Carousel",
        "summary": "A motorized camera positioner that replaces gripping, twisting and fine adjustments with motorized height and pan control, so people with limited hand and wrist mobility can frame a shot with less effort.",
        "meta": ["Fall 2026", "Team of 6"],
        "card_meta": ["Fall 2026"],
        "skills": [
            "User research",
            "Concept selection",
            "CAD",
            "FEA",
            "Torque calcs",
            "Stepper motors",
            "Lead screws",
            "Arduino",
            "Laser cutting",
            "Load testing",
        ],
        "sections": [
            {
                "heading": "The problem",
                "text": "Tripods are adjusted with leg locks, clamps and pan handles that take grip strength and fine motor control. In our survey of people with conditions like wrist tendonitis and cerebral palsy, 8 of 10 struggled with tripod setup, 7 of 10 needed help setting up, and 8 of 10 had trouble positioning a shot.",
            },
            {
                "heading": "The design",
                "text": "We scored two concepts against weighted criteria (adjustability, stability, complexity, mobility) and chose a motorized base over a gyro-stabilized head because it beat it on the two highest-priority criteria. That idea evolved into a standalone positioner: a NEMA 17 stepper turns a T8 lead screw to raise a laser-cut acrylic camera platform along three guide rods, while a second stepper pans the assembly through a laser-cut gear pair. An Arduino with a CNC shield and a 12 V battery drives both motors.",
            },
            {
                "heading": "My role",
                "text": "I co-designed and developed the system as part of a team, taking individual ownership of structural analysis, budgeting and concept ideation. I led FEA testing on the lead screw and acrylic camera platform under a conservative 5 kg load case, modeling sliding constraints at the guide rods and a fixed constraint at the screw. The simulations showed minimal screw deflection (under 5 µm, FoS 76) and pinpointed the platform's central hub interface as the critical stress zone (24.1 MPa peak stress, FoS 3.11). Alongside testing, I co-developed our early design concepts and managed the bill of materials and budget.",
            },
            {
                "heading": "Testing and results",
                "text": "We timed a 15 cm raise under loads from 0 to 3.56 kg, spanning an average camera body up to one of the heaviest lenses sold. The raise took about 32.5 s at every load, under a 1% change against our 10% target. The pan function did not pass: the hardboard gears skipped because warping in the wood plate kept them from meshing consistently.",
            },
            {
                "heading": "What I'd change",
                "text": "Use a higher-torque pan motor and a stiffer gear material with tighter tolerances, add a cap that ties the top of the lead screw to the guide rods to stop it vibrating, switch the plywood base to a lighter material that won't warp, and swap the laptop commands for a simple joystick remote.",
            },
        ],
        "media": [
            {
                "file": "tripod_cad.jpg",
                "caption": "CAD render of the full assembly",
                "section": "The design",
            },
            {
                "file": "tripod_exploded.jpg",
                "caption": "Exploded view: lift and pan subassemblies",
                "section": "The design",
            },
            {
                "file": "tripod_elec.jpg",
                "caption": "Electrical architecture",
                "section": "The design",
            },
            {
                "file": "tripod_fea_platform.jpg",
                "caption": "FEA: acrylic camera platform",
                "section": "My role",
            },
            {
                "file": "tripod_fea_screw.jpg",
                "caption": "FEA: lead screw",
                "section": "My role",
            },
            {
                "file": "tripod_proto.jpg",
                "caption": "Assembling the prototype in the lab",
                "section": "Testing and results",
            },
            {
                "file": "tripod_test.mp4",
                "caption": "Load test: timing a 15 cm raise",
                "section": "Testing and results",
            },
        ],
        "card_images": ["tripod_cad.jpg", "tripod_exploded.jpg"],
        "card_stack": False,
        "tones": ["#cfc9bd", "#b8b2a6", "#e2ddd2"],
    },
    {
        "id": "neuro",
        "title": "Neurosphere Growth Simulator",
        "summary": "A 3D MATLAB simulation of how axons grow out of neurospheres, built to help design brain-cell-based computing platforms.",
        "meta": ["Jan – Aug 2026", "Biohybrid & Organic Robotics Group"],
        "card_meta": ["2026"],
        "skills": [
            "MATLAB",
            "Object-oriented programming",
            "Stochastic modeling",
            "Vector fields",
            "3D geometry",
            "Collision detection",
            "Unit testing",
            "GitHub",
            "Research communication",
        ],
        "sections": [
            {
                "heading": "The question",
                "text": "Neurospheres are small 3D clusters of neural cells that grow into connected networks, and the shape of that network decides how well they can compute. To design neurosphere-based biocomputing platforms reliably, the lab needs a model that predicts how axons grow out of them. My question: how does repulsion between neighboring neurons shape the geometry of that growth, and can a stochastic model reproduce what we see in the lab?",
            },
            {
                "heading": "How the model works",
                "text": "Each axon grows as a biased random walk. At every step it picks a new direction from a normal distribution, where one parameter sets how straight it grows and another sets how much it wanders. A gradient field pulls it toward a target and pushes it away from its own path and from other neurons, and it can branch along the way. The result looks biological: not perfectly straight, not completely random.",
            },
            {
                "heading": "What I built",
                "text": "I took over an existing codebase, cleaned it up, documented every parameter, and wrote tests for the core geometry functions. Then I built the pieces the model was missing: barriers that axons deflect off of in 2D (any enclosed shape, openings and channels) and 3D (spherical barriers made of triangles), a new environment class that grows many neurons together in a shared field with neuron-to-neuron repulsion, test cases for one, two and three neurons, and a free-exploration mode where neurons have no target and their paths are shaped only by each other.",
            },
            {
                "heading": "Debugging",
                "text": "A lot of the summer was finding out why things didn't move. A stray return in the step loop was restarting every axon at each step, a goal distance set too low ended runs before neurons could grow, and a placeholder goal placed a million units away blew a grid up to a 1.8 TB array. Each fix came from printing the field and stepping through the math until the behavior made sense.",
            },
            {
                "heading": "Collaboration",
                "text": "I met weekly with my mentor, presented at lab meetings, and joined a check-in every six weeks with the experimental team growing real neurospheres, so the simulator stays tied to what they can measure. I also presented the project to my SURA cohort and wrote its research proposal.",
            },
            {
                "heading": "What's next",
                "text": "Adding chemical attractant and repellent sources to the field, then measuring branch length, tortuosity and branching angle across many runs and comparing them with experimental neurospheres to calibrate the model.",
            },
        ],
        "media": [
            {
                "file": "neuro_single.jpg",
                "caption": "One neuron growing toward its target",
                "section": "How the model works",
            },
            {
                "file": "neuro_barriers2d.jpg",
                "caption": "2D barriers: an enclosed start with a channel to the goal",
                "section": "What I built",
            },
            {
                "file": "neuro_3d.jpg",
                "caption": "3D growth around a spherical barrier",
                "section": "What I built",
            },
            {
                "file": "neuro_multi.jpg",
                "caption": "Three neurons repelling each other on the way to a shared goal",
                "section": "What I built",
            },
            {
                "file": "neuro_free.jpg",
                "caption": "Free exploration: 10 neurons with no target",
                "section": "What I built",
            },
            {
                "file": "neuro_bug.jpg",
                "caption": "Early run where every neuron drifted right",
                "section": "Debugging",
            },
        ],
        "card_images": ["neuro_free.jpg", "neuro_multi.jpg"],
        "card_stack": True,
        "tones": ["#e9c9c9", "#cdbfbc", "#efe2df"],
    },
    {
        "id": "chair",
        "title": "Portable National Park Chair",
        "summary": "A rigid, weatherproof stool for day hikers at Mount Rainier that breaks down flat, with no folding mechanism to jam, and can be built with tools anyone can access.",
        "meta": ["Spring 2026", "Team of 4", "Best Execution award"],
        "card_meta": ["Spring 2026", "Best Execution award"],
        "skills": [
            "User interviews",
            "Requirements definition",
            "Concept selection",
            "SolidWorks",
            "Hand calcs",
            "FEA",
            "Design for assembly",
            "Rapid prototyping",
            "Material selection",
        ],
        "sections": [
            {
                "heading": "The brief",
                "text": "Design a camping chair for a specific national park, under $180, that our users could build themselves with accessible tools like a drill press, miter saw or 3D printer. We chose Mount Rainier, where most visitors are 25 to 64, come for the day in summer, and should expect rain on any day.",
            },
            {
                "heading": "Listening to hikers",
                "text": "We interviewed three people who hike at parks like Rainier. Everyone wanted something light that hangs off a backpack. One didn't want a folding mechanism that jams with dirt, one wanted real clearance off the ground, and one worried about plastics breaking down in the sun. We turned that into weighted requirements: a factor of safety of 2 at 300 lbf, at least a foot of ground clearance, rubber feet, no materials that absorb or trap water, and a body that packs down flat.",
            },
            {
                "heading": "From 20 ideas to 4",
                "text": "We sketched 20 concepts and cut them down by two questions: is it simple enough to analyze and build reliably, and can we keep iterating on it? That left eight, and we kept the four most different from each other, then built quick physical models and ran hand calcs on each.",
            },
            {
                "heading": "The design",
                "text": "The final design is a three-legged stool. The seat is a stack of four half-inch discs, a plywood top for comfort over three HDPE layers that shrug off water and wear, bolted together to form T-slots and angled holes for the legs. Each aluminum leg slides into its hole, and a leg support slides into the T-slot and hooks over the rim of the leg so it can't pull out. The leg supports are milled from the same HDPE discs and store back in the cutouts they came from, so the whole chair packs into a flat stack. The legs get rubber caps with drainage holes.",
            },
            {
                "heading": "Design review",
                "text": "Feedback from our TAs led to three changes. Backpackers don't open their packs until camp, so we added a tarp carrying case that straps to the outside. HDPE is slippery, so instead of trusting a friction fit we added a notch that mechanically locks each leg support in place. And we switched from UHMW to HDPE to stay well under budget.",
            },
            {
                "heading": "Results",
                "text": "We validated the final design with hand calcs and FEA, landing at a factor of safety of 5.9 at 300 lbf, almost three times our requirement. The finished chair won the Best Execution award.",
            },
        ],
        "media": [
            {
                "file": "chair_sketch1.jpg",
                "caption": "Brainstorming sketches, concepts 1 to 10",
                "section": "From 20 ideas to 4",
            },
            {
                "file": "chair_sketch2.jpg",
                "caption": "Brainstorming sketches, concepts 11 to 20",
                "section": "From 20 ideas to 4",
            },
            {
                "file": "chair_proto1.jpg",
                "caption": "Quick prototype",
                "section": "From 20 ideas to 4",
            },
            {
                "file": "chair_proto2.jpg",
                "caption": "Quick prototype",
                "section": "From 20 ideas to 4",
            },
            {
                "file": "chair_proto3.jpg",
                "caption": "Quick prototype",
                "section": "From 20 ideas to 4",
            },
            {
                "file": "chair_proto4.jpg",
                "caption": "Quick prototype",
                "section": "From 20 ideas to 4",
            },
            {
                "file": "chair_calcs.jpg",
                "caption": "Hand calcs for one of the top concepts",
                "section": "From 20 ideas to 4",
            },
            {
                "file": "chair_cad.jpg",
                "caption": "Full CAD assembly",
                "section": "The design",
            },
            {
                "file": "chair_discs.jpg",
                "caption": "Underside of the disc stack",
                "section": "The design",
            },
            {
                "file": "chair_legsupport.jpg",
                "caption": "Leg support subassembly",
                "section": "The design",
            },
            {
                "file": "chair_lock.jpg",
                "caption": "Section view of the leg lock",
                "section": "The design",
            },
            {
                "file": "chair_hdpe.jpg",
                "caption": "HDPE discs the leg supports are milled from",
                "section": "The design",
            },
            {
                "file": "chair_final.jpg",
                "caption": "The finished chair",
                "section": "Results",
            },
        ],
        "card_images": ["chair_cad.jpg", "chair_final.jpg"],
        "card_stack": False,
        "tones": ["#d9d3c7", "#c9c2b6", "#e4ded2"],
    },
    {
        "id": "robotics",
        "title": "Robotics Projects",
        "summary": "Everything I built in General Robotics, from a Rube Goldberg machine to a self-balancing robot, a ladder climber, a robot arm and a search-and-rescue robot for a mock disaster course.",
        "meta": ["Spring 2026"],
        "card_meta": ["Spring 2026"],
        "skills": [
            "Python",
            "OpenCV",
            "Image segmentation",
            "Kalman filtering",
            "PID control",
            "Bayes filtering",
            "Path planning (A*, Dijkstra, wavefront)",
            "Encoder odometry",
            "Inverse kinematics",
            "Linkage design",
            "Drivetrain design",
        ],
        "sections": [
            {
                "heading": "Overview",
                "text": "General Robotics at CMU is a build-heavy lab course where we made a new robot or system every couple of weeks. Each lab added a new piece: mechanisms, vision, odometry, control, planning and localization. By the end of the semester we were building full robots for a mock disaster course and a ladder climb.",
            },
            {
                "heading": "Rube Goldberg machine",
                "text": "A purely mechanical warm-up: a chain-reaction machine that carries a golf ball up to a set height and over to a target spot through a series of energy transfers. Making it work every time meant accounting for energy lost to friction and making sure each step hit the next with enough mass or speed to set it off.",
            },
            {
                "heading": "Computer vision",
                "text": "A Python pipeline that finds known objects in an image and estimates how far away each one is. It thresholds the image using its histogram, separates the objects with a queue-based flood-fill segmentation, then uses camera geometry to turn each object's size in the image into a distance.",
            },
            {
                "heading": "Line following and odometry",
                "text": "A LEGO robot that follows a line using a single light sensor, then switches to odometry to drive to a planned spot. The odometry turns each wheel's encoder counts into wheel speeds, combines them into the robot's speed and turn rate, and integrates those to keep track of its x, y and heading.",
            },
            {
                "heading": "Self-balancing robot",
                "text": "A two-wheeled robot that stays upright by itself. A Kalman filter combines accelerometer and gyroscope readings from the IMU into one clean tilt estimate, which feeds a PID controller we tuned to keep it balanced. Encoder odometry also holds it in place, so it drifted less than 10 cm over 45+ seconds of balancing.",
            },
            {
                "heading": "Path planning",
                "text": "We implemented A*, Dijkstra and wavefront planners on a grid map of a known course, inflating the obstacles to account for the robot's size. With no outside positioning, the robot drove the planned path on dead reckoning alone and reached its goal within 2 in after driving up to 75 in.",
            },
            {
                "heading": "Localization",
                "text": "A robot that figures out where it is on a 16-sector loop. A Bayes filter updates the odds of each position as the robot moves and reads its single time-of-flight sensor, and it converged on the right spot in under 80 seconds, even after the obstacles were rearranged.",
            },
            {
                "heading": "Urban search and rescue robot",
                "text": "A compact, rugged differential-drive robot built to cross rubble, stairs and 33° ramps in low light to reach a target. It ran on a two-motor, four-wheel geared drivetrain, with gear ratios chosen to give it enough torque for the inclines without making it too slow. To navigate, it used OpenCV color segmentation and centroid analysis to read direction arrows along the course, combined with encoder odometry to track how far it had gone.",
            },
            {
                "heading": "Ladder-climbing robot",
                "text": "A robot with no wheels at all that climbs a ladder using linkages, designed to climb as fast as possible.",
            },
            {
                "heading": "Robot arm",
                "text": "A two-joint (revolute-revolute) arm that moves its end effector from a start point to an end point without hitting obstacles. Inverse kinematics finds the joint angles for each position, and a motion planner routes the arm around the obstacles.",
            },
        ],
        "media": [
            {
                "file": "robo_rube.mp4",
                "caption": "Rube Goldberg machine: the golf ball making its way through the chain reaction",
                "section": "Rube Goldberg machine",
            },
            {
                "file": "robo_line.mp4",
                "caption": "Line following: the robot tracking the course from S to F",
                "section": "Line following and odometry",
            },
            {
                "file": "robo_path.mp4",
                "caption": "Path planning: the robot driving its planned route around the obstacles",
                "section": "Path planning",
            },
            {
                "file": "robo_usar.mp4",
                "caption": "Search and rescue: the robot climbing the ramp",
                "section": "Urban search and rescue robot",
            },
        ],
        "card_images": ["robo_usar.mp4", "robo_line.mp4"],
        "card_stack": False,
        "tones": ["#d9d3c7", "#c9c2b6", "#e4ded2"],
    },
    {
        "id": "crank",
        "title": "Breakaway Bike Crank",
        "summary": "A laser-cut acrylic bike crank bracket designed to snap at exactly 4 kg, so in a crash the part breaks instead of the bike or the rider.",
        "meta": ["Spring 2026", "Team of 4"],
        "card_meta": ["Spring 2026"],
        "skills": [
            "Parametric CAD",
            "FEA",
            "Hand calcs",
            "Combined stress",
            "Stress concentrations",
            "Laser cutting",
            "Tolerancing",
            "Failure analysis",
            "Iterative testing",
        ],
        "sections": [
            {
                "heading": "The brief",
                "text": "Design the lightest possible bike crank bracket that breaks on purpose. It had to hold about 4 kg (±0.5 kg) at a 44.31 mm offset and then fail, so a crash damages the part instead of the bike or the rider. It also had to stay under 10 g and could not break within 1 cm of either mounting hole. That meant designing for a factor of safety of about 1.0 at 40 N, which is a very different target than usual.",
            },
            {
                "heading": "Design approach",
                "text": "We kept the part as simple as possible so fewer things could vary: one sheet of laser-cut acrylic, no glued layers. A single triangular notch in the middle creates a stress concentration that decides exactly where the part breaks. We built the CAD parametrically, with notch depth set as a percentage of the beam's thickness, so we could quickly cut versions that break at different loads and label them by that percentage.",
            },
            {
                "heading": "First round",
                "text": "The first bracket broke exactly where we wanted, along the notch at 45°. That matches the plane of maximum stress for a part under combined bending and torsion. But it broke at 3 kg instead of 4, even though our FEA, which modeled the stop collars holding it, predicted a factor of safety of 1.1 at 4 kg.",
            },
            {
                "heading": "Iterating",
                "text": "We developed five major designs and many notch-depth variants of each. We thickened the beam and the material around both holes so we could start from a part that would break above 4 kg, then deepen the notch until it broke right at 4 kg. When the test stand's axle changed, the support hole fit loosely, and even 0.01 in of play caused point loading that made parts snap at the hole instead of the notch. Tighter tolerances didn't fix it consistently, so we added material around that hole, still keeping the part under 10 g.",
            },
            {
                "heading": "Analysis",
                "text": "Our hand calcs broke the stress at the notch into bending, torsion and shear. Bending and torsion dominated, with a combined stress of about 856 psi. That gives a factor of safety of 9.3, far above what we saw in testing, which told us our simplified hand model was missing something. FEA was the more reliable tool here, and it confirmed the final design would fail at the notch rather than at either hole.",
            },
            {
                "heading": "Results",
                "text": "The final design broke at the intended 4 kg in many practice tests, but broke at 3 kg in the graded test. We traced the inconsistency to variation in the laser cutter and the acrylic, and to how the load was applied. Next time I'd revisit the hand-calc model, tighten process control, and use 3D-printed PLA to reinforce the acrylic around the support hole.",
            },
        ],
        "media": [
            {
                "file": "crank_r1.jpg",
                "caption": "Round 1 bracket",
                "section": "Design approach",
            },
            {
                "file": "crank_r1_fea.jpg",
                "caption": "Round 1 FEA: stress concentrated at the notch",
                "section": "Design approach",
            },
            {
                "file": "crank_r1_broken.jpg",
                "caption": "Round 1 after testing: a clean break along the 45° notch face",
                "section": "First round",
            },
            {
                "file": "crank_variants.jpg",
                "caption": "Design variants, labeled by notch depth",
                "section": "Iterating",
            },
            {
                "file": "crank_calcs.jpg",
                "caption": "Hand calcs at the notch",
                "section": "Analysis",
            },
            {
                "file": "crank_fea.jpg",
                "caption": "Final design FEA",
                "section": "Analysis",
            },
            {
                "file": "crank_fea_close.jpg",
                "caption": "Final FEA close-up: stress peaking at the notch tip",
                "section": "Analysis",
            },
            {
                "file": "crank_fea_vectors.jpg",
                "caption": "Final FEA: principal stress directions through the bracket",
                "section": "Analysis",
            },
            {
                "file": "crank_final.jpg",
                "caption": "Final bracket before testing",
                "section": "Results",
            },
            {
                "file": "crank_final_broken.jpg",
                "caption": "Final bracket after testing",
                "section": "Results",
            },
        ],
        "card_images": ["crank_fea.jpg", "crank_final.jpg"],
        "card_stack": True,
        "tones": ["#d9d3c7", "#c9c2b6", "#e4ded2"],
    },
    {
        "id": "rack",
        "title": "The Martian's Coat Rack",
        "summary": "An ultralight laser-cut bracket that hangs a spacesuit clip between a pin and a roller support, analyzed by hand and in ANSYS, then trimmed down to just a few grams.",
        "meta": ["Fall 2025", "Team of 3"],
        "card_meta": ["Fall 2025"],
        "skills": [
            "Statics",
            "Free body diagrams",
            "Internal load diagrams",
            "Hand calcs",
            "ANSYS FEA",
            "Lightweighting",
            "Laser cutting",
            "Load testing",
        ],
        "sections": [
            {
                "heading": "The brief",
                "text": "Design the lightest bracket that can hang a spacesuit clip on a pin and a roller support without failing, then prove it would hold by hand analysis, FEA and a physical load test.",
            },
            {
                "heading": "Statics",
                "text": "We drew the free body diagram, assumed the suit clip spreads its load evenly and that the bracket's own weight is negligible, and solved for the reactions: 40 lb vertical at the pin and about 32.5 lb horizontal at each support. Then we split the bracket into two beam-like arms, a diagonal arm and a straight arm, and solved each one on its own.",
            },
            {
                "heading": "Internal loads and stresses",
                "text": "For each arm we drew axial, shear and bending moment diagrams. The diagonal arm carries the most, about 51 lb of axial force and 310 lb·in of bending moment. From the cross-section we calculated the axial, shear and bending stresses and predicted the bracket would break where the thin arm necks into the wider middle section.",
            },
            {
                "heading": "FEA",
                "text": "In ANSYS, the highest stress, 77 MPa, showed up inside the bolt holes, with a minimum factor of safety of 1.18. That agreed with our hand analysis that the bracket would hold.",
            },
            {
                "heading": "Lightweighting",
                "text": "Our first design survived testing with barely any deformation, which meant it was heavier than it needed to be. For the second design we trimmed material around the holes and thinned the arms, the only places with real savings left, bringing it to 5.9 g in ANSYS.",
            },
            {
                "heading": "Results",
                "text": "The final bracket weighed 4.5 g and held 40 lbf, about 4,000 times its own weight.",
            },
        ],
        "media": [
            {
                "file": "rack_fbd.jpg",
                "caption": "Free body diagram with dimensions and loads",
                "section": "Statics",
            },
            {
                "file": "rack_subfbd.jpg",
                "caption": "Splitting the bracket into two beam-like arms",
                "section": "Statics",
            },
            {
                "file": "rack_diagrams.jpg",
                "caption": "Axial, shear and bending moment diagrams",
                "section": "Internal loads and stresses",
            },
            {
                "file": "rack_stress.jpg",
                "caption": "Stresses and the predicted break location",
                "section": "Internal loads and stresses",
            },
            {
                "file": "rack_vm.jpg",
                "caption": "ANSYS von Mises stress",
                "section": "FEA",
            },
            {
                "file": "rack_fos.jpg",
                "caption": "ANSYS factor of safety",
                "section": "FEA",
            },
        ],
        "card_images": ["rack_vm.jpg", "rack_fbd.jpg"],
        "card_stack": True,
        "tones": ["#d9d3c7", "#c9c2b6", "#e4ded2"],
    },
    {
        "id": "c2c",
        "title": "Coast 2 Coast",
        "summary": "A term project for Fundamentals of Programming, built in Python with a partner. Watch the demo.",
        "meta": ["Python", "Team of 2"],
        "card_meta": ["Python"],
        "skills": ["Python", "Object-oriented programming", "Graphics", "Game design", "Debugging"],
        "sections": [
            {
                "heading": "Overview",
                "text": "Coast 2 Coast was my term project for 15-112, Fundamentals of Programming and Computer Science, built with Stephanie Grippando. The demo video walks through how it works.",
            },
        ],
        "media": [
            {
                "file": "yt:j9majHTi2yQ",
                "caption": "Project demo video",
                "section": "Overview",
            },
        ],
        "card_images": ["yt:j9majHTi2yQ"],
        "card_stack": False,
        "tones": ["#1b1b1b"],
    },
    {
        "id": "firstyear",
        "title": "First-Year Engineering Challenges",
        "summary": "Three hands-on builds from my first semester: a hand-crank generator, a line-counting robot and a wind tunnel drag experiment.",
        "meta": ["Fall 2024", "Individual"],
        "card_meta": ["Fall 2024"],
        "skills": ["SolidWorks", "3D printing", "Gear trains", "Arduino", "C++", "Sensors", "Wind tunnel testing", "Data analysis"],
        "sections": [
            {
                "heading": "Hand-crank generator",
                "text": "Design a gear train that turns a hand crank fast enough to spin a motor and light an LED. I calculated the gear ratios needed to reach the motor's speed, modeled the assembly in CAD, and 3D printed and laser cut the parts. The gears kept slipping off the motor shaft, so I went back into CAD, shrank the center hole and reprinted them for a tight fit. It worked as calculated and lit the LED, though pressing the parts tightly together made the crank stiff enough that the light flickered at high speed.",
            },
            {
                "heading": "Line-counting robot",
                "text": "Program an Arduino robot to drive forward, count a set number of black lines on the floor with its IR sensors, then approach an object and stop at a set distance using an ultrasonic sensor. I used while loops for both, so the robot reads its sensors continuously as it drives instead of rerunning the whole main loop, which kept it from stopping or skipping lines. On test day it veered left, likely because the wheels and motors shifted in transport, so I realigned the front wheels and retested until it ran straight.",
            },
            {
                "heading": "Wind tunnel drag",
                "text": "Measure the drag on a hemisphere in a wind tunnel, with both the curved side and the flat side facing the flow, and compare the results to a simulation. My experimental drag coefficients were off from the theoretical ones by more than a factor of 10. I traced it to trouble centering the hemisphere in the tunnel and to misreading forces in the simulation, and proposed more trials at several air speeds, plus different hemisphere sizes, to get a reliable comparison.",
            },
        ],
        "media": [
            {
                "file": "fy_gen_photo.jpg",
                "caption": "The finished hand-crank generator",
                "section": "Hand-crank generator",
            },
            {
                "file": "fy_gen_cad.jpg",
                "caption": "Gear train in CAD",
                "section": "Hand-crank generator",
            },
            {
                "file": "fy_gen_side.jpg",
                "caption": "Side view of the gear stack",
                "section": "Hand-crank generator",
            },
            {
                "file": "fy_gen_calcs.jpg",
                "caption": "Gear ratio calculations",
                "section": "Hand-crank generator",
            },
            {
                "file": "fy_bot_photo.jpg",
                "caption": "My robot on test day",
                "section": "Line-counting robot",
            },
            {
                "file": "fy_bot_code1.jpg",
                "caption": "Counting lines: a while loop reading the IR sensors",
                "section": "Line-counting robot",
            },
            {
                "file": "fy_bot_code2.jpg",
                "caption": "Approaching the object: reading the ultrasonic sensor until the target distance",
                "section": "Line-counting robot",
            },
            {
                "file": "fy_bot_calcs.jpg",
                "caption": "Robot calculations",
                "section": "Line-counting robot",
            },
            {
                "file": "fy_drag_sim.jpg",
                "caption": "Drag simulation results",
                "section": "Wind tunnel drag",
            },
            {
                "file": "fy_drag_calcs.jpg",
                "caption": "Drag and spring calculations",
                "section": "Wind tunnel drag",
            },
        ],
        "card_images": ["fy_gen_photo.jpg", "fy_bot_photo.jpg"],
        "card_stack": False,
        "tones": ["#d9d3c7", "#c9c2b6", "#e4ded2"],
    },
    {
        "id": "booth",
        "title": "Spring Carnival Booth: Coco",
        "summary": "A walk-through, five-room booth set in the Land of the Dead from Coco. As 3D crafts chair, I planned every room's 3D builds with my co-chair, and the booth placed 3rd overall on campus.",
        "meta": ["Spring 2026", "3D Crafts Chair", "Alpha Phi"],
        "card_meta": ["Spring 2026", "3rd place"],
        "skills": [
            "Concept sketching",
            "Spatial planning",
            "Design for fabrication",
            "Woodworking",
            "Paper mache",
            "Fire safety",
            "Team leadership",
            "Budgeting",
        ],
        "sections": [
            {
                "heading": "The booth",
                "text": "Every spring, organizations at Carnegie Mellon design and build a full-size walk-through booth for Spring Carnival. Ours took visitors through the Land of the Dead from Coco and back to the world of the living, across five themed rooms. The structure went through five rounds of plan submissions and inspections before the chapter built it, and it placed 3rd overall on campus.",
            },
            {
                "heading": "My role",
                "text": "I was the 3D crafts chair, and with my co-chair I planned everything three-dimensional inside the rooms: what each room needed, where every piece sat on the floor plan, how big it had to be to fit people walking through, and how to build it from wood, cardboard and paper mache. Then we led the chapter in building it all.",
            },
            {
                "heading": "Pepita",
                "text": "My biggest task this year was Pepita, the winged spirit guide that sat on top of the booth: a giant paper mache bird, dragon and cat hybrid, over 10 feet tall and 20 feet wide with her wings spread. She was built on a chicken wire and wood base, sealed so she could survive the rain, and screwed into the decorative roof.",
            },
            {
                "heading": "Room by room",
                "text": "The Ofrenda room centered on a wooden ofrenda under a cardboard arch, with tissue-paper marigolds, clay and paper mache food, and painted portraits. The Mausoleum had a wooden coffin, cardboard arches and pillars, and a wooden guitar head that houses our Guitar Hero–style video game. The Underworld room had a cardboard and wood bus plus a wooden bridge walkway 4′6″ long, 3′ wide and 3″ tall at its peak that visitors walk over. Ernesto's room got a wooden stage with cardboard screens, and Miguel's room a paper mache Miguel beside a wooden and cardboard well.",
            },
            {
                "heading": "Building it safely",
                "text": "Everything had to pass fire and safety inspection, so we planned crafts that fit inside the egress paths, treated them with flame-retardant spray, and attached anything large to the structure with screws.",
            },
        ],
        "media": [
            {
                "file": "booth_final.jpg",
                "caption": "The finished booth",
                "section": "The booth",
            },
            {
                "file": "booth_walk.mp4",
                "caption": "A walk through all five rooms",
                "section": "The booth",
            },
            {
                "file": "booth_trophy.jpg",
                "caption": "Our team with the 3rd place trophy",
                "section": "The booth",
            },
            {
                "file": "booth_render.jpg",
                "caption": "The full booth, rendered",
                "section": "My role",
            },
            {
                "file": "booth_frame.jpg",
                "caption": "The booth's framing",
                "section": "My role",
            },
            {
                "file": "booth_floorplan.jpg",
                "caption": "Floor plan with the major crafts laid out",
                "section": "My role",
            },
            {
                "file": "booth_pepita_roof.jpg",
                "caption": "Pepita up on the roof",
                "section": "Pepita",
            },
            {
                "file": "booth_pepita_night.jpg",
                "caption": "Pepita at night, before she went up on the roof",
                "section": "Pepita",
            },
            {
                "file": "booth_ofrenda.jpg",
                "caption": "Ofrenda room",
                "section": "Room by room",
            },
            {
                "file": "booth_mausoleum.jpg",
                "caption": "Mausoleum room",
                "section": "Room by room",
            },
            {
                "file": "booth_coffin.jpg",
                "caption": "Coffin, sketched to size",
                "section": "Room by room",
            },
            {
                "file": "booth_bus.jpg",
                "caption": "Underworld bus",
                "section": "Room by room",
            },
            {
                "file": "booth_bridge.jpg",
                "caption": "Underworld bridge walkway",
                "section": "Room by room",
            },
            {
                "file": "booth_stage_sketch.jpg",
                "caption": "Ernesto's stage, sketched",
                "section": "Room by room",
            },
            {
                "file": "booth_stage_plan.jpg",
                "caption": "Ernesto's stage, planned to scale",
                "section": "Room by room",
            },
            {
                "file": "booth_well.jpg",
                "caption": "The well in Miguel's room",
                "section": "Room by room",
            },
            {
                "file": "booth_build.jpg",
                "caption": "Build week, with Pepita already on the roof",
                "section": "Building it safely",
            },
        ],
        "card_images": ["booth_final.jpg", "booth_pepita_roof.jpg"],
        "card_stack": False,
        "tones": ["#b9b4ab", "#d6d0c4", "#9e998f"],
    },
]
