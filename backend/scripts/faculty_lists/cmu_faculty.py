"""
Carnegie Mellon University (CMU) Faculty Database
Comprehensive roster compiled from official CMU department pages and research databases (2025-2026)

Coverage: ~650+ faculty across Engineering, Computer Science, Sciences, and Social Sciences

Sources:
- CMU School of Computer Science: https://www.cs.cmu.edu/
- CMU Computer Science Department: https://www.csd.cmu.edu/people/faculty
- CMU Machine Learning Department: https://www.ml.cmu.edu/people/core-faculty.html
- CMU Language Technologies Institute: https://lti.cs.cmu.edu/people/faculty/
- CMU Robotics Institute: https://www.ri.cmu.edu/people/faculty/
- CMU Human-Computer Interaction Institute: https://hcii.cmu.edu/people/faculty
- CMU College of Engineering: https://engineering.cmu.edu/
- CMU Mellon College of Science: https://www.cmu.edu/mcs/
- CMU Dietrich College: https://www.cmu.edu/dietrich/
- CMU Heinz College: https://www.heinz.cmu.edu/
- CMU Tepper School of Business: https://www.cmu.edu/tepper/

Compiled: February 2026
"""

CMU_FACULTY = {
    # ==========================================================================
    # SCHOOL OF COMPUTER SCIENCE (~250 faculty)
    # ==========================================================================

    "CMU Computer Science": [
        "Tom Mitchell",  # machine learning
        "Ruslan Salakhutdinov",  # deep learning
        "Geoff Gordon",  # machine learning
        "Manuela Veloso",  # robotics, AI
        "Christos Faloutsos",  # data mining
        "Guy Blelloch",  # algorithms, parallel computing
        "Martial Hebert",  # computer vision
        "Eric Xing",  # machine learning
        "Roni Rosenfeld",  # NLP, speech
        "Katia Sycara",  # multi-agent systems
        "Tuomas Sandholm",  # AI, game theory
        "Deepak Pathak",  # computer vision, robotics
        "Deva Ramanan",  # computer vision
        "Umut Acar",  # programming languages
        "Anil Ada",  # algorithms
        "Leman Akoglu",  # data mining, graph analytics
        "Jonathan Aldrich",  # programming languages
        "George Amvrosiadis",  # systems
        "David Andersen",  # systems, networking
        "Daniel Anderson",  # theory
        "Maria Balcan",  # machine learning theory
        "Stephanie Balzer",  # programming languages
        "Nathan Beckmann",  # computer architecture
        "Daniel Berger",  # systems
        "Manuel Blum",  # theory, cryptography
        "Christopher Bogart",  # software engineering
        "Stephen Brookes",  # semantics
        "David Brumley",  # security
        "Randal Bryant",  # computer architecture
        "Jacobo Carrasquel",  # systems
        "Iliano Cervesato",  # logic, security
        "Beidi Chen",  # machine learning systems
        "Tianqi Chen",  # machine learning systems
        "Panos Chrysanthis",  # databases
        "Vincent Conitzer",  # AI, game theory
        "Thomas Cortina",  # computer science education
        "Keenan Crane",  # graphics
        "Lorrie Cranor",  # security, privacy
        "William Cusick",  # computer science education
        "Anupam Datta",  # security, privacy
        "Danny Dig",  # software engineering
        "Fernando Diaz",  # information retrieval
        "Mona Diab",  # NLP
        "Frank Pfenning",  # logic, verification
        "Phillip Gibbons",  # algorithms, systems
        "Robert Harper",  # programming languages
        "Michael Hilton",  # software engineering
        "Rashmi Vinayak",  # systems, coding theory
        "Bryan Parno",  # security, cryptography
        "Klaus Sutner",  # logic, automata
        "Jan Hoffmann",  # programming languages
        "Matt Fredrikson",  # security, machine learning
        "Jean Yang",  # programming languages
        "Heather Miller",  # programming languages
        "Yuvraj Agarwal",  # IoT, systems
        "Peter Lee",  # AI, healthcare
        "Jaime Carbonell",  # machine learning, NLP
    ],

    "CMU Machine Learning": [
        "Tom Mitchell",  # machine learning pioneer
        "Ruslan Salakhutdinov",  # deep learning
        "Eric Xing",  # machine learning
        "Geoff Gordon",  # reinforcement learning
        "Roni Rosenfeld",  # machine learning, speech
        "Pradeep Ravikumar",  # machine learning
        "Barnabas Poczos",  # machine learning
        "Yuanzhi Li",  # machine learning theory
        "Virginia Smith",  # federated learning
        "Zachary Lipton",  # machine learning
        "Matt Gormley",  # NLP, machine learning
        "Ameet Talwalkar",  # machine learning
        "J. Zico Kolter",  # machine learning, optimization
        "Aditi Raghunathan",  # trustworthy ML
        "Sai Praneeth Karimireddy",  # optimization
        "Leila Wehbe",  # computational neuroscience
        "Aaditya Ramdas",  # statistics, ML
        "Willie Neiswanger",  # Bayesian inference
        "Andrej Risteski",  # ML theory
        "Nina Balcan",  # learning theory
        "Nihar Shah",  # crowdsourcing, learning
        "Bryan Wilder",  # AI for social good
        "Carolyn Jane Anderson",  # ML fairness
        "Simon Shaolei Du",  # deep learning theory
        "Max Simchowitz",  # reinforcement learning
        "Tim Dettmers",  # efficient ML
        "Siva Balakrishnan",  # statistics, ML
        "Edward Kennedy",  # causal inference
    ],

    "CMU Language Technologies": [
        "Graham Neubig",  # NLP, machine translation
        "Mona Diab",  # NLP
        "Fernando Diaz",  # information retrieval
        "Roni Rosenfeld",  # speech recognition
        "Jamie Callan",  # information retrieval
        "Justine Cassell",  # conversational agents
        "Robert Frederking",  # machine translation
        "Daniel Fried",  # NLP, code generation
        "Alexander Hauptmann",  # multimedia
        "Alon Lavie",  # machine translation
        "Lori Levin",  # computational linguistics
        "Lei Li",  # NLP
        "Teruko Mitamura",  # NLP, QA
        "Louis-Philippe Morency",  # multimodal ML
        "David Mortensen",  # phonology, NLP
        "Eric Nyberg",  # question answering
        "Kemal Oflazer",  # NLP
        "Bhiksha Raj",  # speech, audio
        "Carolyn Rosé",  # learning sciences, NLP
        "Alexander Rudnicky",  # speech
        "Maarten Sap",  # social NLP
        "Michael Shamos",  # computational geometry
        "Rita Singh",  # speech forensics
        "Emma Strubell",  # NLP, green AI
        "Alexander Waibel",  # speech translation
        "Shinji Watanabe",  # speech recognition
        "Sean Welleck",  # NLP, reasoning
        "Chenyan Xiong",  # information retrieval
        "Yiming Yang",  # text mining
        "Yonatan Bisk",  # language grounding
        "Ralf Brown",  # machine translation
        "Carlos Busso",  # affective computing
        "Scott Fahlman",  # AI
        "Daphne Ippolito",  # NLP
        "Niloofar Mireshghallah",  # privacy in NLP
        "Adam Paulisick",  # speech
        "Akari Asai",  # retrieval-augmented NLP
    ],

    "CMU Robotics Institute": [
        "Manuela Veloso",  # multi-robot systems
        "Martial Hebert",  # computer vision
        "Deepak Pathak",  # computer vision, RL
        "Deva Ramanan",  # computer vision
        "Henny Admoni",  # human-robot interaction
        "Chris Atkeson",  # humanoid robotics
        "J. Andrew Bagnell",  # machine learning, robotics
        "Matthew Johnson-Roberson",  # field robotics
        "Oliver Kroemer",  # robot learning
        "Maxim Likhachev",  # motion planning
        "Katia Sycara",  # multi-agent systems
        "Sebastian Scherer",  # aerial robotics
        "Srinivasa Narasimhan",  # computer vision
        "David Held",  # robot learning
        "Kris Kitani",  # computer vision
        "Fernando De La Torre",  # computer vision
        "Zeynep Temel",  # autonomous systems
        "Laszlo Jeni",  # computer vision
        "George Kantor",  # agricultural robotics
        "Jessica Hodgins",  # animation, robotics
        "Nancy Pollard",  # motion planning
        "Matthew Travers",  # snake robots
        "Aaron Johnson",  # dynamic systems
        "Shubham Tulsiani",  # 3D vision
        "Wenshan Wang",  # autonomous driving
        "Carmel Majidi",  # soft robotics
        "Maysam Ghovanloo",  # biomedical devices
    ],

    "CMU Human-Computer Interaction": [
        "Jeffrey Bigham",  # accessibility
        "Jodi Forlizzi",  # interaction design
        "Jason Hong",  # usable privacy
        "Scott Hudson",  # user interfaces
        "Brad Myers",  # end-user programming
        "Ken Koedinger",  # learning sciences
        "Carolyn Rosé",  # learning analytics
        "Vincent Aleven",  # intelligent tutoring
        "Laura Dabbish",  # social computing
        "Sauvik Das",  # usable security
        "Motahhare Eslami",  # algorithmic transparency
        "Sarah Fox",  # participatory design
        "Mayank Goel",  # mobile health
        "Jessica Hammer",  # game design
        "Erik Harpstead",  # educational games
        "Chris Harrison",  # novel interfaces
        "Ken Holstein",  # AI-assisted learning
        "Aniket Kittur",  # crowdsourcing
        "Roberta Klatzky",  # haptics
        "Robert Kraut",  # social computing
        "David Lindlbauer",  # AR/VR
        "Nikolas Martelaro",  # design research
        "Chris Maury",  # design
        "Bruce McLaren",  # learning sciences
        "Dominik Moritz",  # data visualization
        "James Morris",  # HCI
        "Amy Ogan",  # learning technologies
        "Adam Perer",  # health informatics
        "Carolyn Rosé",  # collaborative learning
        "Dan Saffer",  # interaction design
        "Hong Shen",  # social computing
        "Hirokazu Shirado",  # collective intelligence
        "Daniel Siewiorek",  # mobile computing
        "John Stamper",  # learning analytics
        "Sherry Tongshuang Wu",  # human-AI interaction
        "Nesra Yannier",  # interactive learning
        "Haiyi Zhu",  # social computing
        "John Zimmerman",  # design research
        "Patrick Carrington",  # accessibility
        "Paulo Carvalho",  # learning sciences
        "Albert Corbett",  # intelligent tutoring
        "Geoff Kaufman",  # persuasive technology
        "Sara Kiesler",  # HCI
        "Marti Louw",  # design
        "Amy Melniczuk",  # design
        "Meg Neumann",  # design
        "Steve Rathje",  # social media
        "Julie Saunders",  # design
        "Skip Shelly",  # design
        "Danielle Thomas",  # accessibility
        "Laura Vinchesi",  # design
        "Randi Williams",  # educational technology
        "Alexandra Ion",  # fabrication
        "Tutaleni Asino",  # learning design
    ],

    "CMU Software Engineering": [
        "Jonathan Aldrich",  # programming languages
        "Claire Le Goues",  # automated program repair
        "David Garlan",  # software architecture
        "Eunsuk Kang",  # formal methods
        "Christian Kästner",  # software product lines
        "Joshua Sunshine",  # API usability
        "Bogdan Vasilescu",  # software analytics
        "Travis Breaux",  # requirements engineering
        "Rohan Padhye",  # software testing
        "Jan Hoffmann",  # resource analysis
        "Heather Miller",  # distributed systems
        "Bradley Schmerl",  # self-adaptive systems
        "Bill Scherlis",  # software engineering
        "Mary Shaw",  # software architecture
        "Fraser Brown",  # security, systems
    ],

    "CMU Computational Biology": [
        "Russell Schwartz",  # computational biology
        "Jian Ma",  # genomics
        "Robert Murphy",  # systems biology
        "Phillip Compeau",  # bioinformatics
        "Carl Kingsford",  # computational genomics
        "Ziv Bar-Joseph",  # systems biology
        "Andreas Pfenning",  # regulatory genomics
        "Kathryn Roeder",  # statistical genetics
        "Dannie Durand",  # comparative genomics
        "Aryn Gittis",  # neuroscience
        "Irene Kaplow",  # regulatory genomics
    ],

    # ==========================================================================
    # COLLEGE OF ENGINEERING (~180 faculty)
    # ==========================================================================

    "CMU Electrical & Computer Engineering": [
        "David Andersen",  # computer systems
        "Nathan Beckmann",  # computer architecture
        "José Moura",  # signal processing
        "Osman Yagan",  # networks, graph theory
        "Jelena Kovačević",  # signal processing
        "Pulkit Grover",  # information theory
        "Gauri Joshi",  # distributed ML
        "Soummya Kar",  # signal processing, ML
        "Yuejie Chi",  # signal processing, ML
        "Bruno Sinopoli",  # cyber-physical systems
        "Christoph Mertz",  # autonomous vehicles
        "Vyas Sekar",  # networked systems
        "Swarun Kumar",  # wireless systems
        "Anthony Rowe",  # embedded systems
        "Bob Iannucci",  # wireless systems
        "Marios Savvides",  # biometrics, vision
        "Diana Marculescu",  # ML hardware
        "James Hoe",  # computer architecture
        "Larry Pileggi",  # circuit design
        "Gianluca Setti",  # circuits
        "Jeyanandh Paramesh",  # RF circuits
        "Tamal Mukherjee",  # MEMS
        "Gary Fedder",  # MEMS
        "Xin Zhang",  # nanoelectronics
        "Lisa Porter",  # compound semiconductors
        "Carmel Majidi",  # soft electronics
        "Shawn Blanton",  # test, reliability
        "Mark Stehlik",  # CS education
        "Mahadev Satyanarayanan",  # edge computing
        "Aswin Sankaranarayanan",  # computational imaging
        "Vijayakumar Bhagavatula",  # biometrics
    ],

    "CMU Mechanical Engineering": [
        "Jonathan Cagan",  # design
        "Sarah Bergbreiter",  # microrobotics
        "Burak Aksak",  # robotics
        "Amir Barati Farimani",  # AI for engineering
        "Mark Bedillion",  # engineering design
        "Jack Lee Beuth",  # additive manufacturing
        "Ophelia Bolmin",  # soft robotics
        "Christopher McComb",  # design automation
        "Alan McGaughey",  # thermal science
        "Jeremy Michalek",  # engineering systems
        "Burak Ozdoganlar",  # manufacturing
        "Rahul Panat",  # additive manufacturing
        "Kate Whitefoot",  # design optimization
        "Kenji Shimada",  # geometric modeling
        "Philip LeDuc",  # mechanobiology
        "Metin Sitti",  # microrobots
        "Carmel Majidi",  # soft matter
        "Yong Ren",  # thermal systems
    ],

    "CMU Chemical Engineering": [
        "Ignacio Grossmann",  # process optimization
        "Carl Laird",  # optimization
        "Kathryn Whitehead",  # drug delivery
        "Evan Walter Clark Spotte-Smith",  # materials informatics
        "Aisulu Aitbekova",  # catalysis
        "Hamish Gordon",  # climate
        "Sneha Prabha Narra",  # sustainability
        "Ana Torres",  # energy systems
        "Lynn Walker",  # complex fluids
        "Robert Tilton",  # surface science
        "Andrew Gellman",  # surface chemistry
        "Neil Donahue",  # atmospheric chemistry
        "Krzysztof Matyjaszewski",  # polymer chemistry
    ],

    "CMU Civil & Environmental Engineering": [
        "Burcu Akinci",  # construction informatics
        "Pingbo Tang",  # sensing, robotics
        "David Rounce",  # glaciology
        "Damon Weiss",  # digital twins
        "Kaushik Sinha",  # systems engineering
        "Mario Berges",  # AI for infrastructure
        "Destenie Nock",  # energy systems
        "Jeanne VanBriesen",  # environmental engineering
        "Meagan Mauter",  # water treatment
        "Spiro Karigiannis",  # structural engineering
        "Jacobo Bielak",  # earthquake engineering
        "Irving Oppenheim",  # structural mechanics
    ],

    "CMU Materials Science & Engineering": [
        "Tony Rollett",  # additive manufacturing
        "Jay Whitacre",  # energy storage
        "Mohadeseh Taheri-Mousavi",  # computational materials
        "Chris Pistorius",  # metallurgy
        "Bryan Webler",  # steelmaking
        "Michael Bockstaller",  # polymer nanocomposites
        "Greg Rohrer",  # grain boundaries
        "Elizabeth Holm",  # computational materials
        "Markus Buehler",  # materials modeling
        "Noa Marom",  # computational chemistry
        "Paul Salvador",  # ceramics
        "Katayun Barmak",  # thin films
    ],

    "CMU Biomedical Engineering": [
        "Keith Cook",  # cardiovascular devices
        "Jana Kainerstorfer",  # biomedical optics
        "Adam Feinberg",  # tissue engineering
        "Phil Campbell",  # neural engineering
        "Bin He",  # biomedical imaging
        "James Antaki",  # cardiovascular devices
        "Ipsita Banerjee",  # stem cells
        "Tzahi Cohen-Karni",  # bioelectronics
        "Jonathan Yaffe",  # systems biology
        "Jessica Mennis",  # biomaterials
    ],

    # ==========================================================================
    # MELLON COLLEGE OF SCIENCE (~150 faculty)
    # ==========================================================================

    "CMU Mathematical Sciences": [
        "Alan Frieze",  # combinatorics
        "Tom Bohman",  # combinatorics
        "Boris Bukh",  # discrete math
        "Po-Shen Loh",  # combinatorics
        "Prasad Tetali",  # probability
        "Wesley Pegden",  # probability
        "Javier Peña",  # optimization
        "Theresa Anderson",  # harmonic analysis
        "Jeremy Avigad",  # logic
        "Steve Awodey",  # category theory
        "Nicholas Boffi",  # applied math
        "Clinton Conley",  # logic
        "James Cummings",  # set theory
        "Christopher Eur",  # combinatorics
        "Irene Fonseca",  # calculus of variations
        "Florian Frick",  # discrete geometry
        "Rami Grossberg",  # model theory
        "Gautam Iyer",  # PDEs
        "David Kinderlehrer",  # applied math
        "Dmitry Kramkov",  # mathematical finance
        "Martin Larsson",  # probability
        "Giovanni Leoni",  # analysis
        "Sergey Nadtochiy",  # stochastic control
        "Robin Neumayer",  # geometric analysis
        "Agoston Pisztora",  # probability
        "Matthew Rosenzweig",  # PDEs
        "Ernest Schimmerling",  # set theory
        "Mykhaylo Shkolnikov",  # probability
        "Dejan Slepčev",  # applied math
        "Richard Statman",  # logic
        "Ian Tice",  # PDEs
        "Konstantin Tikhomirov",  # probability
        "Tomasz Tkocz",  # convex geometry
        "Noel Walkington",  # numerical analysis
        "Michael Young",  # geometry
    ],

    "CMU Statistics & Data Science": [
        "Larry Wasserman",  # statistics
        "Kathryn Roeder",  # statistical genetics
        "Rob Kass",  # computational neuroscience
        "Chad Schafer",  # astrostatistics
        "Jiashun Jin",  # high-dimensional statistics
        "Rebecca Nugent",  # statistical methods
        "Cosma Shalizi",  # statistical theory
        "Ann Lee",  # cosmology statistics
        "Siva Balakrishnan",  # nonparametrics
        "Arun Kuchibhotla",  # statistical inference
        "Aaditya Ramdas",  # sequential testing
        "Edward Kennedy",  # causal inference
        "Eli Ben-Michael",  # causal inference
        "Zach Branson",  # causal inference
        "David Choi",  # network statistics
        "Bernie Devlin",  # statistical genetics
        "Peter Freeman",  # astrostatistics
        "Shannon Gallagher",  # Bayesian methods
        "Chris Genovese",  # neuroimaging
        "Joel Greenhouse",  # clinical trials
        "Amelia Haviland",  # causal inference
        "Spencer Koerner",  # statistics education
        "Mikael Kuusela",  # climate statistics
        "Jing Lei",  # high-dimensional statistics
        "Jamie McGovern",  # statistics education
        "Gonzalo Mena",  # optimal transport
        "Daniel Nagin",  # criminology statistics
        "Nynke Niezink",  # network statistics
        "Ankit Pensia",  # robust statistics
        "Alex Reinhart",  # statistics education
        "Teddy Seidenfeld",  # philosophy of statistics
        "Yandi Shen",  # causal inference
        "Weijing Tang",  # high-dimensional statistics
        "Will Townes",  # single-cell genomics
        "Valerie Ventura",  # neuroscience statistics
        "Isabella Verdinelli",  # Bayesian statistics
        "Gordon Weinberg",  # statistics
        "Ron Yurko",  # sports analytics
    ],

    "CMU Physics": [
        "Rachel Mandelbaum",  # cosmology
        "Gillian Lynn Ryan",  # physics education
        "John Alison",  # particle physics
        "David Anderson",  # particle physics
        "Shelley Anna",  # soft matter
        "Axel Brandenburg",  # astrophysics
        "Katelyn Breivik",  # gravitational waves
        "Roy Briere",  # particle physics
        "Shubhayu Chatterjee",  # condensed matter
        "Juan Chamorro",  # condensed matter
        "Hael Collins",  # cosmology
        "Matteo Cremonesi",  # particle physics
        "Rupert Croft",  # cosmology
        "Markus Deserno",  # biological physics
        "Tiziana Di Matteo",  # astrophysics
        "Scott Dodelson",  # cosmology
        "Valentina Dutta",  # astrophysics
        "Randall Feenstra",  # surface physics
        "Frank Heinrich",  # biophysics
        "Shirley Ho",  # cosmology, ML
        "Benjamin Hunt",  # condensed matter
        "Mohammad Islam",  # ultrafast optics
        "Tina Kahniashvili",  # cosmology
        "Jyoti Katoch",  # 2D materials
        "Vladyslav Kozii",  # condensed matter
        "Rachel Kurchin",  # materials physics
        "Sara Majetich",  # magnetism
        "Noa Marom",  # computational materials
        "Michael McHenry",  # magnetic materials
        "Curtis Meyer",  # nuclear physics
        "Colin Morningstar",  # lattice QCD
        "Brendan Mullan",  # astrophysics
        "Antonella Palmese",  # cosmology
        "Diana Parno",  # neutrino physics
        "Manfred Paulini",  # particle physics
        "Riccardo Penco",  # theoretical physics
        "Jeffrey Peterson",  # observational cosmology
        "Anthony Rollett",  # materials science
        "Rachel Rosen",  # theoretical physics
        "Ira Rothstein",  # theoretical physics
        "Sufei Shi",  # 2D materials
        "Fangwei Si",  # biological physics
        "Simranjeet Singh",  # cosmology
        "Marek Skowronski",  # materials physics
        "Grigory Tarnopolskiy",  # condensed matter
        "Hy Trac",  # cosmology
        "Diane Turnshek",  # astronomy
        "Matthew Walker",  # astrophysics
        "Michael Widom",  # computational physics
        "Huaiying Zhang",  # biophysics
        "Jiang-Gang Zhu",  # magnetic recording
    ],

    "CMU Chemistry": [
        "Bruce Armitage",  # nucleic acid chemistry
        "Annie Arnold",  # chemistry education
        "Stefan Bernhard",  # photochemistry
        "Mark Bier",  # biophysical chemistry
        "Emile Bominaar",  # inorganic chemistry
        "Niharika Krishna Botcha",  # chemistry
        "Terrence Collins",  # green chemistry
        "Subha Das",  # chemical biology
        "Neil Donahue",  # atmospheric chemistry
        "Simon Faulkner",  # inorganic chemistry
        "Isaac Garcia Bosch",  # bioinorganic chemistry
        "Roberto Gil",  # NMR spectroscopy
        "Gabriel Gomes",  # computational chemistry
        "Yisong Guo",  # bioinorganic chemistry
        "Michael Hendrich",  # EPR spectroscopy
        "Olexandr Isayev",  # AI for chemistry
        "Rongchao Jin",  # nanoclusters
        "Anna Kietrys",  # RNA chemistry
        "Hyung Kim",  # surface chemistry
        "Tomasz Kowalewski",  # polymer chemistry
        "Maria Kurnikova",  # computational chemistry
        "Danith Ly",  # nucleic acids
        "Krzysztof Matyjaszewski",  # polymer chemistry
        "Carrie McDonough",  # environmental chemistry
        "Nimer Murshid",  # chemistry education
        "Kevin Noonan",  # organic chemistry
        "Linda Peteanu",  # physical chemistry
        "Gizelle Sherwood",  # chemistry
        "Gloria Silva",  # chemistry education
        "Ryan Sullivan",  # atmospheric chemistry
        "Stefanie Sydlik",  # polymer chemistry
        "Leonard Vuocolo",  # chemistry
        "Newell Washburn",  # biomaterials
        "David Yaron",  # computational chemistry
    ],

    "CMU Biological Sciences": [
        "Catherine Armbruster",  # microbiology
        "Alison Barth",  # neuroscience
        "Drew Bridges",  # cell biology
        "En Cai",  # developmental biology
        "Dannie Durand",  # computational biology
        "Charles Ettensohn",  # developmental biology
        "Aryn Gittis",  # neuroscience
        "Jonathan Henninger",  # gene regulation
        "Luisa Hiller",  # microbiology
        "Kate Hong",  # developmental biology
        "Irene Kaplow",  # genomics
        "Zheng Kuang",  # RNA biology
        "Tina Lee",  # neuroscience
        "Adam Linstedt",  # cell biology
        "Brooke McCartney",  # development
        "Joel McManus",  # RNA biology
        "Jonathan Minden",  # genetics
        "Elizabeth Ransey",  # microbiology
        "Gordon Rule",  # structural biology
        "Russell Schwartz",  # computational biology
        "John Woolford",  # molecular biology
        "Eric Yttri",  # neuroscience
        "Huaiying Zhang",  # biophysics
        "Yongxin Zhao",  # cell biology
    ],

    # ==========================================================================
    # DIETRICH COLLEGE & SOCIAL SCIENCES (~80 faculty)
    # ==========================================================================

    "CMU Psychology": [
        "John Anderson",  # cognitive science
        "Jennifer Bruder",  # psychology
        "Jocelyn Bélanger",  # social psychology
        "Jessica Cantlon",  # cognitive development
        "Sharon Carver",  # learning sciences
        "Gretchen Chapman",  # judgment, decision making
        "Chante Cox-Boyd",  # psychology
        "David Creswell",  # health psychology
        "Kasey Creswell",  # clinical psychology
        "Crista Crittenden",  # psychology
        "Janine Dutcher",  # health psychology
        "Emilia Ezrina",  # psychology
        "Jenelle Feather",  # computational neuroscience
        "Brooke Feeney",  # social psychology
        "Susanne Ferber",  # cognitive neuroscience
        "Anna Fisher",  # cognitive development
        "Vicki Helgeson",  # health psychology
        "Laurie Heller",  # auditory perception
        "Maggie Henderson",  # psychology
        "Marcel Just",  # cognitive neuroscience
        "Roberta Klatzky",  # perception, cognition
        "Ken Koedinger",  # cognitive science
        "Phoebe Lam",  # social psychology
        "Marsha Lovett",  # learning sciences
        "Brian MacWhinney",  # language development
        "Brad Mahon",  # cognitive neuroscience
        "Kody Manke-Miller",  # psychology
        "Abigail Noyce",  # cognitive science
        "Daniel Oppenheimer",  # judgment, decision making
        "David Plaut",  # cognitive neuroscience
        "David Rakison",  # cognitive development
        "Barbara Shinn-Cunningham",  # auditory neuroscience
        "Michael Tarr",  # vision science
        "Erik Thiessen",  # language development
        "Michael Trujillo",  # psychology
        "Jonathan Tsay",  # motor learning
        "Timothy Verstynen",  # neuroscience
        "Leila Wehbe",  # computational neuroscience
    ],

    "CMU Economics": [
        "Karen Clay",  # economic history
        "Laurence Ales",  # macroeconomics
        "Lowell Taylor",  # labor economics
        "Andre Sztutman",  # economics
        "Tim Ederer",  # economics
        "Margarita Portnykh",  # economics
        "Martin Gaynor",  # health economics
        "Robert Miller",  # econometrics
        "Dennis Epple",  # public economics
        "R. Ravi",  # operations research
        "Alessandro Acquisti",  # privacy economics
        "Lee Branstetter",  # innovation economics
        "Marios Michaelides",  # labor economics
        "Ali Shourideh",  # macroeconomics
    ],

    "CMU Social & Decision Sciences": [
        "Julie Downs",  # decision making
        "Gretchen Chapman",  # medical decision making
        "Erin Carbone",  # behavioral economics
        "John Conlon",  # behavioral economics
        "Thomas Costello",  # political psychology
        "Simon DeDeo",  # collective behavior
        "Christina Fong",  # behavioral economics
        "Russell Golman",  # behavioral economics
        "George Loewenstein",  # behavioral economics
        "Linda Babcock",  # behavioral economics
    ],

    "CMU Philosophy": [
        "Jeremy Avigad",  # logic, mathematics
        "Steve Awodey",  # category theory
        "Dejan Makovec",  # philosophy
        "Harrison Payne",  # philosophy
        "Aydin Mohseni",  # epistemology
        "Kun Zhang",  # causal inference
        "Peter Spirtes",  # causality
        "David Danks",  # philosophy of science
        "Edouard Machery",  # experimental philosophy
        "Kevin Zollman",  # philosophy of science
    ],

    # ==========================================================================
    # HEINZ COLLEGE (~90 faculty)
    # ==========================================================================

    "CMU Heinz College": [
        "Rayid Ghani",  # machine learning, policy
        "Leman Akoglu",  # data mining
        "Alessandro Acquisti",  # privacy
        "Eli Ben-Michael",  # causal inference
        "Jonathan Caulkins",  # policy analysis
        "Anupam Datta",  # privacy, fairness
        "Kathleen Carley",  # social networks
        "Rema Padman",  # health analytics
        "Alfred Blumstein",  # criminology
        "Linda Babcock",  # negotiation
        "Martin Barrett",  # information systems
        "Scott Andes",  # innovation policy
        "Silvia Borzutzky",  # policy
        "Lee Branstetter",  # innovation economics
        "Ramayya Krishnan",  # information systems
        "Tridas Mukhopadhyay",  # information systems
        "Laurie Weingart",  # organizational behavior
        "Kiron Ravindran",  # operations
        "Granger Morgan",  # risk analysis
        "Alex Davis",  # public policy
        "Jay Apt",  # energy policy
        "Inês Azevedo",  # energy systems
    ],

    # ==========================================================================
    # TEPPER SCHOOL OF BUSINESS (~60 faculty)
    # ==========================================================================

    "CMU Tepper School": [
        "R. Ravi",  # operations research
        "Fatma Kılınç-Karzan",  # optimization
        "Javier Peña",  # optimization
        "Willem-Jan Van Hoeve",  # constraint programming
        "Michael Trick",  # operations research
        "Karan Singh",  # optimization
        "Andrew Li",  # operations management
        "Karen Clay",  # economic history
        "Laurence Ales",  # macroeconomics
        "Lowell Taylor",  # labor economics
        "Martin Gaynor",  # health economics
        "Robert Miller",  # econometrics
        "Dennis Epple",  # public economics
        "Olivier Hahl",  # organizational behavior
        "John Gasper",  # economics
        "Clara Burke",  # business communication
        "Rachitesh Kumar",  # operations management
        "Mohsen Foroughifar",  # business technologies
        "Nikhil Malik",  # marketing
        "Alessandro Acquisti",  # information systems
        "Rahul Telang",  # information systems
        "Kannan Srinivasan",  # marketing
        "Teck Ho",  # marketing
        "Erica Mina Okada",  # marketing
    ],
}


def get_faculty_by_department(department_name):
    """
    Retrieve faculty list for a specific department.

    Args:
        department_name (str): Name of the department

    Returns:
        list: List of faculty names, or None if department not found
    """
    return CMU_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(CMU_FACULTY.keys())


def search_faculty(name_query):
    """
    Search for faculty members across all departments.

    Args:
        name_query (str): Name or partial name to search for

    Returns:
        dict: Dictionary with department names as keys and matching faculty as values
    """
    results = {}
    query_lower = name_query.lower()

    for department, faculty_list in CMU_FACULTY.items():
        matches = [name for name in faculty_list if query_lower in name.lower()]
        if matches:
            results[department] = matches

    return results


def get_total_faculty_count():
    """
    Get total number of faculty members across all departments.

    Returns:
        int: Total faculty count
    """
    return sum(len(faculty_list) for faculty_list in CMU_FACULTY.values())


def get_faculty_by_school():
    """
    Group departments by school/college.

    Returns:
        dict: Faculty grouped by school
    """
    scs = [
        "CMU Computer Science", "CMU Machine Learning", "CMU Language Technologies",
        "CMU Robotics Institute", "CMU Human-Computer Interaction",
        "CMU Software Engineering", "CMU Computational Biology"
    ]
    engineering = [
        "CMU Electrical & Computer Engineering", "CMU Mechanical Engineering",
        "CMU Chemical Engineering", "CMU Civil & Environmental Engineering",
        "CMU Materials Science & Engineering", "CMU Biomedical Engineering"
    ]
    sciences = [
        "CMU Mathematical Sciences", "CMU Statistics & Data Science",
        "CMU Physics", "CMU Chemistry", "CMU Biological Sciences"
    ]
    dietrich = [
        "CMU Psychology", "CMU Economics", "CMU Social & Decision Sciences",
        "CMU Philosophy"
    ]
    heinz = ["CMU Heinz College"]
    tepper = ["CMU Tepper School"]

    return {
        "School of Computer Science": {dept: CMU_FACULTY[dept] for dept in scs if dept in CMU_FACULTY},
        "College of Engineering": {dept: CMU_FACULTY[dept] for dept in engineering if dept in CMU_FACULTY},
        "Mellon College of Science": {dept: CMU_FACULTY[dept] for dept in sciences if dept in CMU_FACULTY},
        "Dietrich College": {dept: CMU_FACULTY[dept] for dept in dietrich if dept in CMU_FACULTY},
        "Heinz College": {dept: CMU_FACULTY[dept] for dept in heinz if dept in CMU_FACULTY},
        "Tepper School of Business": {dept: CMU_FACULTY[dept] for dept in tepper if dept in CMU_FACULTY},
    }


if __name__ == "__main__":
    print("Carnegie Mellon University Faculty Database")
    print("=" * 70)
    print(f"Total Departments: {len(CMU_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by School/College:")
    schools = get_faculty_by_school()
    for school, depts in schools.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{school} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("CMU ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 70)
    print("\nExample search for 'Mitchell':")
    results = search_faculty("Mitchell")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
