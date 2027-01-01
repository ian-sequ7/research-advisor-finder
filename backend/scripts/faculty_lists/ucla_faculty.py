"""
UCLA Faculty Database
Comprehensive roster compiled from official UCLA department pages (2025-2026)

Coverage: ~1,500 faculty across Engineering, Sciences, Social Sciences, and Humanities

Sources:
- UCLA Engineering: https://www.seasoasa.ucla.edu/
- UCLA Physical Sciences: https://www.pa.ucla.edu/
- UCLA Life Sciences: https://www.lifesci.ucla.edu/
- UCLA Social Sciences: https://socialsciences.ucla.edu/
- UCLA Humanities: https://www.humanities.ucla.edu/

Compiled: January 2026
"""

UCLA_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~300 faculty)
    # ==========================================================================

    "UCLA Computer Science": [
        "Kai-Wei Chang",  # natural language processing, machine learning
        "Yuchen Cui",  # machine learning, robotics
        "Adnan Darwiche",  # probabilistic reasoning, knowledge representation
        "Saadia Gabriel",  # natural language processing, AI
        "Aditya Grover",  # machine learning, deep learning
        "Quanquan Gu",  # machine learning, optimization
        "Cho-Jui Hsieh",  # machine learning, optimization
        "Baharan Mirzasoleiman",  # machine learning
        "Guy Van den Broeck",  # probabilistic reasoning, machine learning
        "Omid Abari",  # wireless systems, IoT
        "Jason Cong",  # computer architecture, FPGAs, CAD
        "Tony Nowatzki",  # computer architecture
        "Miodrag Potkonjak",  # embedded systems, security
        "Glenn Reinman",  # computer architecture
        "Majid Sarrafzadeh",  # embedded systems, wearable computing
        "Mani Srivastava",  # embedded systems, IoT, mobile computing
        "Yuval Tamir",  # computer architecture
        "Blaise-Pascal Tine",  # computer architecture
        "George Varghese",  # networking
        "Lixia Zhang",  # networking
        "Xiang Anthony Chen",  # human-computer interaction
        "Eunice Jun",  # human-computer interaction, visualization
        "Achuta Kadambi",  # computational imaging, computer vision
        "Stefano Soatto",  # computer vision, machine learning
        "Demetri Terzopoulos",  # computer graphics, vision, AI
        "Bolei Zhou",  # computer vision, machine learning
        "Konstantinos Kallas",  # programming languages, distributed systems
        "Miryung Kim",  # software engineering
        "Sam Kumar",  # systems, distributed computing
        "Todd Millstein",  # programming languages
        "Jens Palsberg",  # programming languages, compilers
        "Yuan Tian",  # software security
        "Harry Xu",  # programming languages, systems
        "Raghu Meka",  # computational complexity, algorithms
        "Rafail Ostrovsky",  # cryptography, algorithms
        "Amit Sahai",  # cryptography, security
        "Alexander Sherstov",  # computational complexity
        "Jason Ernst",  # computational biology, genomics
        "Eleazar Eskin",  # computational biology, genetics
        "Sriram Sankararaman",  # computational biology, statistics
        "Yizhou Sun",  # data mining, graph mining
        "Remy Wang",  # databases
        "Wei Wang",  # data mining, bioinformatics
        "Stanley Osher",  # applied mathematics, imaging
        "Songwu Lu",  # wireless networks, mobile systems
        "Nanyun (Violet) Peng",  # natural language processing
        "Yangruibo (Robin) Ding",  # on the department page (Jan 2027)
        "J.D. Zamfirescu-Pereira",  # on the department page (Jan 2027)
    ],

    "UCLA Electrical & Computer Engineering": [
        "Asad A. Abidi",  # analog circuits, RF design
        "Aydin Babakhani",  # RF/mm-wave circuits
        "Robert N. Candler",  # MEMS, sensors
        "M.-C. Frank Chang",  # RF/microwave circuits
        "Subramanian S. Iyer",  # 3D integration, chip design
        "Dejan Markovic",  # digital circuits, low-power design
        "Sudhakar Pamarti",  # analog/mixed-signal circuits
        "Behzad Razavi",  # analog circuits, RF design
        "Henry Samueli",  # signal processing, communications
        "C.-K. Ken Yang",  # circuit design, chip interfaces
        "Abeer A.H. Alwan",  # speech processing
        "Danijela Cabric",  # wireless communications, cognitive radio
        "Suhas N. Diggavi",  # information theory, wireless
        "Lara Dolecek",  # coding theory, data storage
        "Christina P. Fragouli",  # network coding, information theory
        "Jia-Ming Liu",  # optical communications, photonics
        "Aydogan Ozcan",  # biomedical imaging, computational microscopy
        "Yahya Rahmat-Samii",  # antennas, electromagnetics
        "Vwani P. Roychowdhury",  # signal processing, machine learning
        "Richard D. Wesel",  # communication theory, coding
        "Katsushi Arisaka",  # particle physics detectors
        "Chandrashekhar J. Joshi",  # plasma physics, beam physics
        "Mona Jarrahi",  # terahertz devices, photonics
        "Benjamin S. Williams",  # terahertz devices, quantum cascade lasers
        "Chee Wei Wong",  # nanophotonics, quantum optics
        "Kang L. Wang",  # spintronics, nanoelectronics
        "Yuanxun Ethan Wang",  # electromagnetics, antennas
        "Corey W. Arnold",  # medical imaging, AI
        "Puneet Gupta",  # VLSI design, design automation
        "Wentai Liu",  # biomedical devices, neural interfaces
        "Jason L. Speyer",  # optimal control, estimation
        "Paulo Tabuada",  # cyber-physical systems, control
        "Panagiotis D. Christofides",  # process control
        "Ali Mosleh",  # risk assessment, reliability
        "Lieven Vandenberghe",  # optimization, convex optimization
        "John D. Villasenor",  # communications, public policy
        "Sam Emaminejad",  # wearable biosensors
        "Jonathan C. Kao",  # neural engineering
        "Ankur M. Mehta",  # robotics, manufacturing
        "Prineha Narang",  # quantum materials, photonics
        "Sergio Carbajo",  # ultrafast optics, quantum systems
        "Ian P. Roberts",  # wireless communications
        "Nader Sehatbakhsh",  # hardware security
        "Lin F. Yang",  # machine learning, optimization
        "Yang Zhang",  # security, privacy
        "Mani Srivastava",  # on the department page (Jan 2027)
        "Xiang Anthony Chen",  # on the department page (Jan 2027)
        "Jason Jangho Choi",  # on the department page (Jan 2027)
        "Rongming Chu",  # on the department page (Jan 2027)
        "Xiaofan Cui",  # on the department page (Jan 2027)
        "Liz Izhikevich",  # on the department page (Jan 2027)
        "Achuta Kadambi",  # on the department page (Jan 2027)
        "Yuan Tian",  # on the department page (Jan 2027)
        "Leo Zhou",  # on the department page (Jan 2027)
    ],

    "UCLA Mechanical & Aerospace Engineering": [
        "Andrea L. Bertozzi",  # applied mathematics, fluid dynamics
        "Jeffrey D. Eldredge",  # computational fluid dynamics, aerodynamics
        "Anya R. Jones",  # experimental aerodynamics
        "Ann R. Karagozian",  # combustion, fluid mechanics
        "H. Pirouz Kavehpour",  # interfacial phenomena, microfluidics
        "Mitchell Spearrin",  # combustion diagnostics, laser spectroscopy
        "Kunihiko Sam Taira",  # computational fluid dynamics, flow control
        "Xiaolin Zhong",  # hypersonic aerodynamics, CFD
        "Dennis W. Hong",  # robotics, vehicle design
        "Jonathan B. Hopkins",  # compliant mechanisms, precision engineering
        "Tetsuya Iwasaki",  # control theory, optimization
        "M. Khalid Jawed",  # soft robotics, computational mechanics
        "Jacob Rosen",  # medical robotics, haptics
        "Veronica J. Santos",  # biomechanics, haptics, robotics
        "Tsu-Chin Tsao",  # control systems, mechatronics
        "Gregory P. Carman",  # smart materials, composites
        "Yong Chen",  # advanced manufacturing, 3D printing
        "Vijay Gupta",  # mechanics of materials, thin films
        "Lihua Jin",  # mechanics of soft materials
        "Chang-Jin Kim",  # MEMS, microfluidics
        "Xiaochun Li",  # advanced manufacturing, materials processing
        "Timothy S. Fisher",  # thermal management, energy systems
        "Yongjie Hu",  # nanoscale heat transfer, energy
        "Y. Sungtaek Ju",  # micro/nanoscale heat transfer
        "Laurent G. Pilon",  # thermal radiation, energy storage
        "Pei-Yu Chiou",  # microfluidics, optofluidics
        "Dino Di Carlo",  # microfluidics, bioengineering
        "Elisa Franco",  # synthetic biology, molecular programming
        "Robert T. M'Closkey",  # control, MEMS gyroscopes
        "Rajit Gadh",  # smart grid, electric vehicles, IoT
        "Sriram Narasimhan",  # structural health monitoring
        "Artur R. Davoyan",  # photonics, metamaterials
        "Tyler R. Clites",  # biomechanics, prosthetics
        "Brett T. Lopez",  # autonomous systems
        "Anushri Dixit",  # on the department page (Jan 2027)
        "Vatsa Gandhi",  # on the department page (Jan 2027)
        "Neil Lin",  # on the department page (Jan 2027)
        "Yue Liu",  # on the department page (Jan 2027)
        "Shahriar Talebi",  # on the department page (Jan 2027)
        "Luca Vialetto",  # on the department page (Jan 2027)
        "Tiwei Wei",  # on the department page (Jan 2027)
        "Kyle Yoshida",  # on the department page (Jan 2027)
    ],

    "UCLA Chemical & Biomolecular Engineering": [
        "Jane P. Chang",  # materials synthesis, plasma processing
        "Philippe Sautet",  # computational catalysis, surface chemistry
        "Yi Tang",  # synthetic biology, natural products
        "Dante A. Simonetti",  # catalysis, renewable energy
        "Ah-Hyung Park",  # carbon capture, sustainability
        "Carissa N. Eisler",  # energy conversion, semiconductors
        "Yuzhang Li",  # batteries, energy storage
        "Carlos G. Morales-Guio",  # electrochemistry, renewable fuels
        "Irene A. Chen",  # origins of life, synthetic biology
        "Yvonne Y. Chen",  # immunotherapy, cell engineering
        "Harold G. Monbouquette",  # biosensors, bioprocessing
        "Nasim Annabi",  # biomaterials, tissue engineering
        "Junyoung O. Park",  # metabolic engineering, systems biology
        "Joseph D. Peterson",  # synthetic biology
        "Thaiesha A. Wright",  # biomolecular engineering
        "James F. Davis",  # process systems engineering
        "Vasilios I. Manousiouthakis",  # process synthesis, optimization
        "Samanvaya Srivastava",  # soft materials, polymers
        "Panagiotis Christofides",  # on the department page (Jan 2027)
        "Steven Anthony Chavez",  # on the department page (Jan 2027)
        "Pedro de Souza",  # on the department page (Jan 2027)
        "Allen Jiang",  # on the department page (Jan 2027)
        "Aditya Nandy",  # on the department page (Jan 2027)
        "Fang-Yi 'Ida' Su",  # on the department page (Jan 2027)
    ],

    "UCLA Civil & Environmental Engineering": [
        "Scott J. Brandenberg",  # geotechnical earthquake engineering
        "Henry V. Burton",  # structural engineering, earthquake resilience
        "Jonathan P. Stewart",  # geotechnical engineering, earthquakes
        "Ertugrul Taciroglu",  # computational mechanics, structural dynamics
        "John W. Wallace",  # reinforced concrete, seismic design
        "Yousef Bozorgnia",  # earthquake engineering, ground motion
        "Mekonnen Gebremichael",  # hydrology, remote sensing
        "Dennis P. Lettenmaier",  # hydrology, climate impacts
        "Steven A. Margulis",  # hydrology, snow hydrology, data assimilation
        "Timu W. Gallien",  # coastal engineering, flooding
        "Eric M.V. Hoek",  # water treatment, membranes
        "David Jassby",  # environmental nanotechnology, water treatment
        "Jennifer A. Jay",  # environmental microbiology, water quality
        "Shaily Mahendra",  # environmental biotechnology
        "Michael K. Stenstrom",  # wastewater treatment
        "Sanjay K. Mohanty",  # environmental engineering, water
        "Gaurav N. Sant",  # sustainable materials, concrete
        "Enrique A. Lopez-Droguett",  # risk analysis, reliability
        "Jiaqi Ma",  # transportation systems, connected vehicles
        "Sriram Narasimhan",  # on the department page (Jan 2027)
        "Jian Zhang",  # on the department page (Jan 2027)
        "Idil Akin",  # on the department page (Jan 2027)
        "Isabella Arzeno-Soltero",  # on the department page (Jan 2027)
        "Tierra Bills",  # on the department page (Jan 2027)
        "Alberto Casillas-Trasviña",  # on the department page (Jan 2027)
        "Youngseo Kim",  # on the department page (Jan 2027)
        "Regan Patterson",  # on the department page (Jan 2027)
        "Fabian Rosner",  # on the department page (Jan 2027)
        "Chen Tang",  # on the department page (Jan 2027)
    ],

    "UCLA Bioengineering": [
        "Denise R. Aberle",  # medical imaging, lung cancer screening
        "Mark S. Cohen",  # neuroimaging, MRI
        "Benjamin M. Ellingson",  # neuro-oncology imaging
        "William Hsu",  # medical imaging informatics
        "Debiao Li",  # cardiovascular MRI
        "Holden H. Wu",  # MRI, image reconstruction
        "Timothy J. Deming",  # biomaterials, polymers
        "Linda L. Demer",  # cardiovascular biology, calcification
        "Andrea M. Kasko",  # biomaterials, drug delivery
        "Song Li",  # vascular biology, mechanobiology
        "Michael A. Teitell",  # cell biophysics
        "Daniel T. Kamei",  # microfluidics, diagnostics
        "Liang Gao",  # ultrafast imaging
        "Shantanu H. Joshi",  # neuroimaging, machine learning
        "Gerard C.L. Wong",  # biophysics, antimicrobial peptides
        "Jacob J. Schmidt",  # neurotechnology
        "Aaron S. Meyer",  # systems biology, machine learning
        "Dan Ruan",  # medical physics, optimization
        "Mireille Kamariza",  # chemical biology, infectious disease
        "Jaimie M. Stewart",  # biomaterials
        "Jennifer L. Wilson",  # immunoengineering
        "Dino Di Carlo",  # on the department page (Jan 2027)
        "Mohamad Abedi",  # on the department page (Jan 2027)
        "Jun Chen",  # on the department page (Jan 2027)
        "Wentai Liu",  # on the department page (Jan 2027)
        "Yosuke Tanigawa",  # on the department page (Jan 2027)
        "Sean Yamada-Hunter",  # on the department page (Jan 2027)
        "Jason Zhang",  # on the department page (Jan 2027)
    ],

    "UCLA Materials Science & Engineering": [
        "Alexander A. Balandin",  # nanoelectronics, graphene, thermal
        "Mark S. Goorsky",  # semiconductor processing, X-ray diffraction
        "Yu Huang",  # nanomaterials, biosensors, nanodevices
        "Yinmin Morris Wang",  # nanostructured materials, mechanical behavior
        "Paul S. Weiss",  # nanoscience, scanning probe microscopy
        "Bruce S. Dunn",  # batteries, energy storage, electrochemistry
        "Aaswath P. Raman",  # photonics, radiative cooling, energy
        "Yang Yang",  # organic solar cells, flexible electronics
        "Anastassia N. Alexandrova",  # computational chemistry, catalysis
        "Richard B. Kaner",  # inorganic chemistry, conducting polymers
        "Sarah H. Tolbert",  # inorganic chemistry, nanomaterials
        "Jaime Marian",  # computational materials, nuclear materials
        "Jenn-Ming Yang",  # composites, aerospace materials
        "Ximin He",  # bioinspired materials, surfaces
        "Amartya S. Banerjee",  # computational materials
        "Piush Behera",  # on the department page (Jan 2027)
        "Md Shafayat Hossain",  # on the department page (Jan 2027)
        "Ali Mosleh",  # on the department page (Jan 2027)
        "Tara Peña",  # on the department page (Jan 2027)
        "Daniel Schwalbe-Koda",  # on the department page (Jan 2027)
        "Nathan Szymanski",  # on the department page (Jan 2027)
    ],

    # ==========================================================================
    # SCIENCES (~500 faculty)
    # ==========================================================================

    "UCLA Mathematics": [
        "Paul Balmer",  # algebraic geometry, K-theory
        "Jacob Bedrossian",  # analysis, PDEs
        "Anton Bernshteyn",  # combinatorics
        "Marek Biskup",  # probability theory
        "Don Blasius",  # number theory
        "Mario Bonk",  # complex analysis, geometry
        "Tom Chou",  # mathematical biology
        "Gurbir Dhillon",  # representation theory
        "Alyson Fletcher",  # statistical signal processing
        "Pavel Galashin",  # combinatorics, algebra
        "Wilfrid Gangbo",  # analysis, optimal transport
        "Ziyang Gao",  # number theory, algebraic geometry
        "Michael Hitrik",  # analysis, PDEs
        "Ko Honda",  # topology
        "Chenfanfu Jiang",  # computational mathematics
        "Chandrashekhar Khare",  # number theory
        "Inwon Kim",  # analysis, PDEs
        "Dominique Maldague",  # harmonic analysis
        "Georg Menz",  # probability
        "Alexander Merkurjev",  # algebra
        "Guido Montufar",  # machine learning, statistics
        "Joaquin Moraga",  # algebraic geometry
        "Deanna Needell",  # data science, applied mathematics
        "Itay Neeman",  # logic, set theory
        "Igor Pak",  # combinatorics
        "Sorin Popa",  # operator algebras
        "Mason Porter",  # applied mathematics, networks
        "Marcus Roper",  # mathematical biology
        "Raphael Rouquier",  # representation theory
        "Ernest Ryu",  # optimization
        "Sucharit Sarkar",  # topology
        "Hayden Schaeffer",  # applied mathematics
        "Romyar Sharifi",  # number theory
        "Dimitri Shlyakhtenko",  # operator algebras
        "Terence Tao",  # analysis, combinatorics
        "Burt Totaro",  # algebraic geometry
        "Luminita Vese",  # applied mathematics, imaging
        "Zhouli Xu",  # topology
        "Jun Yin",  # probability, random matrices
        "Andrea Bertozzi",  # on the department page (Jan 2027)
        "Yifan Chen",  # on the department page (Jan 2027)
        "Mihai Cucuringu",  # on the department page (Jan 2027)
        "Robert Greene",  # on the department page (Jan 2027)
    ],

    "UCLA Statistics & Data Science": [
        "Sudipto Banerjee",  # spatial statistics
        "Jennie Brand",  # social statistics
        "Guang Cheng",  # machine learning, statistics
        "Mark Handcock",  # network statistics
        "Chad Hazlett",  # causal inference
        "George Michailidis",  # high-dimensional statistics
        "Frederic Paik Schoenberg",  # point processes
        "Catherine Sugar",  # biostatistics
        "Yingnian Wu",  # machine learning, computer vision
        "Hongquan Xu",  # design of experiments
        "Qing Zhou",  # computational biology
        "Arash Amini",  # high-dimensional statistics
        "Tao Gao",  # computational perception
        "Karen McKinnon",  # climate statistics
        "Oscar Madrid Padilla",  # nonparametric statistics
        "Xiaowu Dai",  # on the department page (Jan 2027)
        "Ker-Chau Li",  # on the department page (Jan 2027)
        "Guido Montufar",  # on the department page (Jan 2027)
        "Drago Plecko",  # on the department page (Jan 2027)
        "Yuhua Zhu",  # on the department page (Jan 2027)
    ],

    "UCLA Physics & Astronomy": [
        "Zvi Bern",  # theoretical particle physics
        "Dolores Bozovic",  # biophysics
        "Stuart Brown",  # condensed matter physics
        "Wesley Campbell",  # atomic physics, quantum information
        "Michael Fitzgerald",  # infrared astronomy
        "Steven Furlanetto",  # theoretical astrophysics, cosmology
        "Graciela Gelmini",  # particle astrophysics
        "Andrea Ghez",  # galactic center, black holes
        "Michael Gutperle",  # string theory
        "Bradley Hansen",  # stellar astrophysics
        "Karoly Holczer",  # particle physics
        "Huan Huang",  # nuclear physics
        "Eric Hudson",  # atomic physics, quantum control
        "Hong-Wen Jiang",  # condensed matter physics
        "Per Kraus",  # string theory
        "Alexander Kusenko",  # particle astrophysics
        "James Larkin",  # infrared astronomy
        "Matthew Malkan",  # extragalactic astronomy
        "Jean-Luc Margot",  # planetary astronomy
        "Mayank Mehta",  # neuroscience, biophysics
        "Jianwei Miao",  # coherent imaging
        "Pietro Musumeci",  # accelerator physics
        "Smadar Naoz",  # theoretical astrophysics
        "Ni Ni",  # condensed matter physics
        "Christoph Niemann",  # plasma physics
        "Rene Ong",  # particle astrophysics
        "Seth Putterman",  # nonlinear physics
        "B.C. Regan",  # atomic physics
        "James Rosenzweig",  # accelerator physics
        "Rahul Roy",  # condensed matter physics
        "David Saltzberg",  # particle physics
        "Alice Shapley",  # galaxy formation
        "Tommaso Treu",  # cosmology, gravitational lensing
        "Yaroslav Tserkovnyak",  # condensed matter theory
        "Vladimir Vassiliev",  # gamma-ray astronomy
        "Giovanni Zocchi",  # biophysics
        "Tuan Do",  # galactic center
        "Thomas Dumitrescu",  # theoretical physics
        "Paul Hamilton",  # atomic physics
        "Zhongbo Kang",  # theoretical nuclear physics
        "Erik Petigura",  # exoplanets
        "Anshul Kogar",  # condensed matter physics
        "Paulo Alves",  # on the department page (Jan 2027)
        "Katsushi Arisaka",  # on the department page (Jan 2027)
        "Michalis Bachtis",  # on the department page (Jan 2027)
        "Richard Buttery",  # on the department page (Jan 2027)
        "Pradip Gatkine",  # on the department page (Jan 2027)
        "Christopher Gutiérrez",  # on the department page (Jan 2027)
        "Alvine Kamaha",  # on the department page (Jan 2027)
        "David Leibrandt",  # on the department page (Jan 2027)
        "Jason Petta",  # on the department page (Jan 2027)
        "Derek Schaeffer",  # on the department page (Jan 2027)
        "Qianhui Shi",  # on the department page (Jan 2027)
        "Mikhail Solon",  # on the department page (Jan 2027)
        "Ryan Thorngren",  # on the department page (Jan 2027)
        "Shenshen Wang",  # on the department page (Jan 2027)
        "Young Dae Yoon",  # on the department page (Jan 2027)
    ],

    "UCLA Chemistry & Biochemistry": [
        "Anne Andrews",  # neurochemistry
        "Keriann Backus",  # chemical biology
        "Guillaume Chanfreau",  # RNA biology
        "Catherine Clarke",  # biochemistry
        "Steven Clarke",  # protein chemistry
        "Robert Clubb",  # structural biology
        "Paula Diaconescu",  # organometallic chemistry
        "Abigail Doyle",  # organic chemistry
        "Xiangfeng Duan",  # nanomaterials
        "David Eisenberg",  # structural biology
        "Juli Feigon",  # structural biology
        "Miguel Garcia-Garibay",  # physical organic chemistry
        "Neil Garg",  # organic synthesis
        "William Gelbart",  # physical chemistry
        "Osvaldo Gutierrez",  # computational chemistry
        "Patrick Harran",  # organic synthesis
        "Michael Jung",  # organic chemistry
        "Abby Kavner",  # geochemistry
        "Carla Koehler",  # biochemistry
        "Ohyun Kwon",  # organic chemistry
        "Joseph Loo",  # mass spectrometry
        "Thomas Mason",  # soft matter
        "Heather Maynard",  # polymer chemistry
        "Daniel Neuhauser",  # computational chemistry
        "Margot Quinlan",  # biochemistry
        "Yves Rubin",  # organic chemistry
        "Benjamin Schwartz",  # physical chemistry
        "Hannah Shafaat",  # bioinorganic chemistry
        "Ellen Sletten",  # bioorganic chemistry
        "Alexander Spokoyny",  # inorganic chemistry
        "Jorge Torres",  # cell biology
        "Roy Wollman",  # systems biology
        "Z. Hong Zhou",  # structural biology
        "Louis Bouchard",  # physical chemistry, NMR
        "Justin Caram",  # physical chemistry
        "Jose Rodriguez",  # structural biology
        "Matthew Nava",  # inorganic chemistry
        "Anastassia N. Alexandrova",  # on the department page (Jan 2027)
        "Soumitra Athavale",  # on the department page (Jan 2027)
        "Victoria Barber",  # on the department page (Jan 2027)
        "David Bensimon",  # on the department page (Jan 2027)
        "Stuart J. Conway",  # on the department page (Jan 2027)
        "Thomas Fay",  # on the department page (Jan 2027)
        "Richard B. Kaner",  # on the department page (Jan 2027)
        "Kalli Kappel",  # on the department page (Jan 2027)
        "Michael Lawson",  # on the department page (Jan 2027)
        "Steffen Lindert",  # on the department page (Jan 2027)
        "Chong Liu",  # on the department page (Jan 2027)
        "Prineha Narang",  # on the department page (Jan 2027)
        "Stefan Petrovic",  # on the department page (Jan 2027)
        "Danielle L. Schmitt",  # on the department page (Jan 2027)
        "Paul S. Weiss",  # on the department page (Jan 2027)
    ],

    "UCLA Ecology & Evolutionary Biology": [
        "Michael Alfaro",  # evolutionary biology, biomechanics
        "Priyanga Amarasekare",  # theoretical ecology
        "Paul Barber",  # marine biology, conservation genetics
        "Daniel Blumstein",  # behavioral ecology
        "Peggy Fong",  # marine ecology
        "Gregory Grether",  # behavioral ecology, evolution
        "David Jacobs",  # evolutionary biology, paleontology
        "Nathan Kraft",  # plant ecology, biogeography
        "James Lloyd-Smith",  # disease ecology
        "Kirk Lohmueller",  # population genetics
        "Glen MacDonald",  # paleoecology, climate change
        "Peter Nonacs",  # behavioral ecology
        "Noa Pinter-Wollman",  # animal behavior, networks
        "Lawren Sack",  # plant physiology, ecology
        "Van Savage",  # theoretical ecology
        "Barnett Schlinger",  # behavioral neuroendocrinology
        "Karen Sears",  # developmental biology, evolution
        "H. Bradley Shaffer",  # conservation biology
        "Victoria Sork",  # plant evolutionary ecology
        "Morgan Tingley",  # ornithology, climate change
        "Tina Treude",  # marine microbiology
        "Nandita Garud",  # evolutionary genomics
        "Pamela Yeh",  # evolutionary biology, microbiology
        "Felipe Zapata",  # plant systematics, evolution
        "Stepfanie Aguillon",  # on the department page (Jan 2027)
        "Jessica Blois",  # on the department page (Jan 2027)
        "Nancy Chen",  # on the department page (Jan 2027)
        "Robert Eagle",  # on the department page (Jan 2027)
        "Mónica Medina",  # on the department page (Jan 2027)
        "Elsa Ordway",  # on the department page (Jan 2027)
        "Benjamin Peter",  # on the department page (Jan 2027)
        "Chuliang Song",  # on the department page (Jan 2027)
    ],

    "UCLA Molecular, Cell & Developmental Biology": [
        "Jau-Nian Chen",  # cardiovascular development
        "Amander Clark",  # stem cells, reproductive biology
        "Hilary Coller",  # cell cycle, quiescence
        "Arjun Deb",  # cardiac regeneration
        "Volker Hartenstein",  # developmental neurobiology
        "Steven Jacobsen",  # epigenetics, chromatin
        "Tracy Johnson",  # RNA splicing
        "Jeffrey Long",  # plant development
        "William Lowry",  # stem cells, skin biology
        "Hanna Mikkola",  # hematopoiesis, stem cells
        "Austin Nakano",  # cardiac development
        "Matteo Pellegrini",  # computational biology, epigenomics
        "Alvaro Sagasti",  # neural development
        "Siobhan Braybrook",  # plant cell biology
        "Andrew Goldstein",  # tissue engineering
        "Jaimie Van Norman",  # plant development
        "Jesse Zamudio",  # developmental biology
        "Amjad Askary",  # on the department page (Jan 2027)
        "D'Juan Farmer",  # on the department page (Jan 2027)
        "Chen Yuan Kam",  # on the department page (Jan 2027)
        "Thomas Rando",  # on the department page (Jan 2027)
        "Pavak Shah",  # on the department page (Jan 2027)
        "Rachel Shahan",  # on the department page (Jan 2027)
        "Daria Siekhaus",  # on the department page (Jan 2027)
    ],

    "UCLA Microbiology, Immunology & Molecular Genetics": [
        "Frank Alber",  # computational biology
        "Douglas Black",  # RNA biology
        "Mehdi Bouhaddou",  # systems biology
        "Peter Bradley",  # computational immunology
        "Anthony Covarrubias",  # immunometabolism
        "Gregory Donaldson",  # microbiome
        "Elissa Hallem",  # neurobiology, parasitology
        "Kent Hill",  # parasitology
        "Alexander Hoffmann",  # systems immunology
        "Donald Kohn",  # gene therapy
        "Beth Lazazzera",  # bacterial signaling
        "Melody Li",  # virology
        "Aldons Lusis",  # cardiovascular genetics
        "Carrie Miceli",  # T cell signaling
        "Jeffery Miller",  # bacterial pathogenesis
        "Timothy O'Sullivan",  # NK cell immunology
        "Lena Pernas",  # host-pathogen interactions
        "Cristina Puig Saus",  # cancer immunotherapy
        "April Pyle",  # stem cells, neuromuscular disease
        "Stephen Smale",  # transcriptional regulation
        "Maureen Su",  # T cell development
        "Owen Witte",  # stem cells, cancer
        "Lili Yang",  # cancer immunotherapy
        "Jerome Zack",  # HIV, immunology
        "Elaine Hsiao",  # microbiome, neuroscience
        "Robert Modlin",  # infectious diseases
        "Hung Ton-That",  # bacterial pathogenesis
        "Otto Yang",  # HIV immunology
        "Hector Aguilar-Carreno",  # on the department page (Jan 2027)
        "Yvonne Y. Chen",  # on the department page (Jan 2027)
        "Z. Hong Zhou",  # on the department page (Jan 2027)
    ],

    "UCLA Earth, Planetary & Space Sciences": [
        "Vassilis Angelopoulos",  # space physics
        "Jonathan Aurnou",  # geophysics, planetary interiors
        "Caroline Beghein",  # seismology
        "Elizabeth Bell",  # geochemistry, geochronology
        "Bjorn Benneke",  # exoplanets
        "Mackenzie Day",  # planetary geology
        "David Jewitt",  # comets, asteroids
        "Carolina Lithgow-Bertelloni",  # geodynamics
        "Amy Mainzer",  # planetary science, asteroids
        "Lingsen Meng",  # seismology
        "Jonathan Mitchell",  # planetary atmospheres
        "Seulgi Moon",  # geomorphology
        "David Paige",  # planetary climate
        "Edwin Schauble",  # isotope geochemistry
        "Hilke Schlichting",  # planetary formation
        "Lars Stixrude",  # mineral physics
        "Aradhna Tripati",  # paleoclimatology
        "Marco Velli",  # solar physics
        "Edward Young",  # cosmochemistry
        "Hao Cao",  # on the department page (Jan 2027)
        "John He",  # on the department page (Jan 2027)
        "Stacy Larochelle",  # on the department page (Jan 2027)
        "Jean-Luc Margot",  # on the department page (Jan 2027)
        "William Newman",  # on the department page (Jan 2027)
        "Peng Ni",  # on the department page (Jan 2027)
        "Tina Treude",  # on the department page (Jan 2027)
    ],

    "UCLA Atmospheric & Oceanic Sciences": [
        "Jacob Bortnik",  # space weather
        "Marcelo Chamecki",  # atmospheric turbulence
        "Gang Chen",  # climate dynamics
        "Rong Fu",  # land-atmosphere interactions
        "Alexander Hall",  # climate modeling
        "Jasper Kok",  # aerosols, dust
        "Qinbin Li",  # atmospheric chemistry
        "James McWilliams",  # ocean modeling
        "J. David Neelin",  # climate dynamics
        "Suzanne Paulson",  # atmospheric chemistry
        "Ulrike Seibt",  # biogeochemistry
        "Andrew Stewart",  # ocean dynamics
        "Jochen Stutz",  # atmospheric chemistry
        "Roger Wakimoto",  # mesoscale meteorology
        "A. Park Williams",  # climate, drought
        "Daniele Bianchi",  # marine biogeochemistry
        "Robert Eagle",  # paleoclimate
        "Yue Dong",  # on the department page (Jan 2027)
        "Karen McKinnon",  # on the department page (Jan 2027)
        "Jonathan Mitchell",  # on the department page (Jan 2027)
        "Pablo Saide",  # on the department page (Jan 2027)
        "Roger Varney",  # on the department page (Jan 2027)
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~450 faculty)
    # ==========================================================================

    "UCLA Economics": [
        "John Asker",  # economic theory, industrial organization
        "Andrew Atkeson",  # macroeconomics, monetary policy
        "Martha Bailey",  # economic history, labor economics
        "David Baqaee",  # macroeconomics, international trade
        "Natalie Bau",  # development economics
        "Saki Bigio",  # macroeconomics, finance
        "Simon Board",  # microeconomic theory, information economics
        "Ariel Burstein",  # international trade, macroeconomics
        "Denis Chetverikov",  # econometrics
        "Dora Costa",  # economic history, health economics
        "Pablo Fajgelbaum",  # international trade, development
        "Michela Giorcelli",  # economic history, development
        "Martin Hackmann",  # health economics, public economics
        "Jinyong Hahn",  # econometrics
        "Hugo Hopenhayn",  # macroeconomics, economic theory
        "Zhipeng Liao",  # econometrics
        "Adriana Lleras-Muney",  # health economics, economic history
        "Juliana Londono-Velez",  # public economics, development
        "Jay Lu",  # applied microeconomics
        "Rosa Matzkin",  # econometrics
        "Maurizio Mazzocco",  # labor economics, household economics
        "Kathleen McGarry",  # labor economics, health economics
        "Moritz Meyer-ter-Vehn",  # economic theory
        "Ichiro Obara",  # game theory
        "Lee Ohanian",  # macroeconomics, economic history
        "Michael Rubens",  # industrial organization
        "Tomasz Sadzik",  # economic theory
        "Andres Santos",  # econometrics
        "Yotam Shem-Tov",  # applied microeconomics, public economics
        "Bernardo Silveira",  # industrial organization
        "Aaron Tornell",  # international finance, development
        "Jonathan Vogel",  # international trade
        "Till Von Wachter",  # labor economics, public policy
        "Pierre-Olivier Weill",  # macroeconomics, finance
        "Alexander Bloedel",  # on the department page (Jan 2027)
        "Daniel Clark",  # on the department page (Jan 2027)
        "Levi Crews",  # on the department page (Jan 2027)
        "Felipe Goncalves",  # on the department page (Jan 2027)
        "Joao Guerreiro",  # on the department page (Jan 2027)
        "Daniel Haanwinckel",  # on the department page (Jan 2027)
        "Patrick Kennedy",  # on the department page (Jan 2027)
        "Filip Obradovic",  # on the department page (Jan 2027)
        "Will Rafey",  # on the department page (Jan 2027)
    ],

    "UCLA Political Science": [
        "Matt Barreto",  # race and ethnicity in American politics
        "Kathleen Bawn",  # party politics, democratic processes
        "Graeme Blair",  # development, governance, experimental methods
        "Darin Christensen",  # experimental methods, comparative politics
        "Michael Chwe",  # democratic theory, game theory
        "Lorrie Frasure",  # African American politics
        "Leslie Johns",  # international cooperation, international law
        "Jeffrey Lewis",  # congressional politics, legislative behavior
        "Michael Lofchie",  # African politics
        "Barry O'Neill",  # game theory, international relations
        "Karen Orren",  # American political development
        "Anthony Pagden",  # history of political thought
        "Davide Panagia",  # political aesthetics, political theory
        "Margaret Peters",  # international political economy, migration
        "Daniel Posner",  # comparative institutional analysis, African politics
        "Giulia Sissa",  # ancient political philosophy
        "Chris Tausanovitch",  # legislative behavior, public opinion
        "Michael Thies",  # Asian politics, Japanese politics
        "Daniel Treisman",  # Russian and post-Soviet politics
        "Lynn Vavreck",  # campaigns, public opinion, elections
        "Dov Waxman",  # Middle East politics
        "Chad Hazlett",  # on the department page (Jan 2027)
        "Jonathan Homola",  # on the department page (Jan 2027)
        "Connor Huff",  # on the department page (Jan 2027)
        "Scott C. James",  # on the department page (Jan 2027)
        "Susanne Lohmann",  # on the department page (Jan 2027)
        "Natalie Masuoka",  # on the department page (Jan 2027)
        "Eric Min",  # on the department page (Jan 2027)
        "Salma Mousa",  # on the department page (Jan 2027)
        "Tejas Parasher",  # on the department page (Jan 2027)
        "Julia Payson",  # on the department page (Jan 2027)
        "Efrén Pérez",  # on the department page (Jan 2027)
        "Natasha Piano",  # on the department page (Jan 2027)
        "Michael Ross",  # on the department page (Jan 2027)
        "Daniel Thompson",  # on the department page (Jan 2027)
        "Michelle Torres",  # on the department page (Jan 2027)
        "Cesar Vargas Nunez",  # on the department page (Jan 2027)
        "Luwei Ying",  # on the department page (Jan 2027)
    ],

    "UCLA Psychology": [
        "Avi Adhikari",  # systems neuroscience, anxiety
        "James Bisley",  # visual attention, decision-making
        "Tad Blair",  # learning and memory, fear conditioning
        "Aaron Blaisdell",  # animal learning, behavioral neuroscience
        "Erie Boorman",  # decision neuroscience, reinforcement learning
        "Dean Buonomano",  # timing and temporal processing, neural dynamics
        "Barbara Knowlton",  # learning and memory, basal ganglia
        "Stephanie Leal",  # memory, aging
        "Dario Ringach",  # visual neuroscience, computational neuroscience
        "Jesse Rissman",  # cognitive neuroscience, memory
        "Ladan Shams",  # multisensory perception
        "Kate Wassum",  # motivation, reward, addiction
        "Carrie Bearden",  # developmental psychopathology, psychosis
        "Julienne Bower",  # psychoneuroimmunology, cancer survivorship
        "Thomas Bradbury",  # marriage and family, close relationships
        "Michelle Craske",  # anxiety disorders, depression, fear
        "Anna Lau",  # child mental health, cultural diversity
        "Steve Lee",  # ADHD, developmental psychopathology
        "David Miklowitz",  # bipolar disorder, family interventions
        "Keith Nuechterlein",  # schizophrenia, psychosis
        "Lara Ray",  # alcohol use disorder, addiction
        "Alan Castel",  # memory, aging, metacognition
        "Patricia Cheng",  # causal reasoning, learning
        "Craig Fox",  # judgment and decision making
        "Keith Holyoak",  # reasoning, analogy, decision making
        "Phil Kellman",  # perceptual learning, vision
        "Hongjing Lu",  # vision, learning, computational modeling
        "Martin Monti",  # consciousness, reasoning, neuroimaging
        "Adriana Galvan",  # adolescent brain development
        "Jennifer Silvers",  # emotion regulation, adolescence
        "Catherine Sandhofer",  # cognitive development, language
        "Michael Irwin",  # psychoneuroimmunology, sleep
        "Janet Tomiyama",  # eating, weight stigma, stress
        "Li Cai",  # psychometrics, item response theory
        "Craig Enders",  # missing data, multilevel modeling
        "Andrew Fuligni",  # adolescent development, family
        "Matthew Lieberman",  # social cognitive neuroscience
        "Naomi Eisenberger",  # social pain, rejection
        "Noah Goldstein",  # social influence, persuasion
        "Martie Haselton",  # evolutionary psychology, mating
        "Hal Hershfield",  # future self, decision making
        "Kerri Johnson",  # social perception, body perception
        "Benjamin Karney",  # marriage, close relationships
        "Howard S. Adelman",  # on the department page (Jan 2027)
        "Amanda Kay Montoya",  # on the department page (Jan 2027)
        "Ajay Satpute",  # on the department page (Jan 2027)
        "Alicia Izquierdo",  # on the department page (Jan 2027)
        "Bridget Callaghan",  # on the department page (Jan 2027)
        "Denise A. Chavira",  # on the department page (Jan 2027)
        "Bruce Chorpita",  # on the department page (Jan 2027)
        "David Clewett",  # on the department page (Jan 2027)
        "Carolyn Parkinson",  # on the department page (Jan 2027)
        "Falk Lieder",  # on the department page (Jan 2027)
        "Han Du",  # on the department page (Jan 2027)
        "Yuen J. Huo",  # on the department page (Jan 2027)
        "Idan Blank",  # on the department page (Jan 2027)
        "Jaime Castrellon",  # on the department page (Jan 2027)
        "Jennifer Sumner",  # on the department page (Jan 2027)
        "Jaimie Arona Krems",  # on the department page (Jan 2027)
        "Jin Wang",  # on the department page (Jan 2027)
        "Katherine H. Karlsgodt",  # on the department page (Jan 2027)
        "Ian Krajbich",  # on the department page (Jan 2027)
        "Lauren C. Ng",  # on the department page (Jan 2027)
        "Vickie M. Mays",  # on the department page (Jan 2027)
        "Maureen Ritchey",  # on the department page (Jan 2027)
        "Theodore Robles",  # on the department page (Jan 2027)
        "Shulamite Green",  # on the department page (Jan 2027)
        "Patricia M. Greenfield",  # on the department page (Jan 2027)
        "Steve Stroessner",  # on the department page (Jan 2027)
        "Tiffany Ho",  # on the department page (Jan 2027)
        "Anne Warlaumont",  # on the department page (Jan 2027)
        "Andrew Wikenheiser",  # on the department page (Jan 2027)
        "Yi Feng",  # on the department page (Jan 2027)
        "Cindy Yee-Bradbury",  # on the department page (Jan 2027)
        "Zili Liu",  # on the department page (Jan 2027)
        "Patrick Wilson",  # on the department page (Jan 2027)
    ],

    "UCLA Sociology": [
        "Victor Agadjanian",  # social demography, migration, reproductive health
        "Jennie Brand",  # stratification/mobility, education
        "Rogers Brubaker",  # comparative/historical sociology, nationalism
        "Steven Clayman",  # conversation analysis, journalism
        "Rebecca Emigh",  # historical and comparative sociology
        "Jeffrey Guhin",  # religion, education, culture
        "Kevan Harris",  # historical sociology, welfare states
        "Ruben Hernandez-Leon",  # international migration, labor
        "Chris Herring",  # urban sociology, poverty, homelessness
        "Patrick Heuveline",  # demography, family
        "Darnell Hunt",  # race, media, cultural studies
        "Marcus Hunter",  # urban sociology, sexuality, race
        "Gail Kligman",  # comparative/historical sociology, gender
        "Hannah Landecker",  # science and technology studies
        "Ching Kwan Lee",  # labor, development, political sociology
        "Omar Lizardo",  # culture, networks, cognition
        "Aliza Luft",  # political violence, culture, cognition
        "Cecilia Menjivar",  # international migration, immigrant families
        "Vilma Ortiz",  # Latino sociology, race/ethnicity
        "Ann Owens",  # urban sociology, housing, education
        "Natasha Quadlin",  # social inequality, gender, education
        "Gabriel Rossman",  # economic sociology
        "Abigail Saguy",  # gender, culture, law, politics
        "Tanya Stivers",  # conversation analysis, medical sociology
        "Naomi Sugie",  # criminology, inequality
        "Megan Sweeney",  # family, demography, reproductive health
        "Stefan Timmermans",  # ethnography, health and illness
        "Roger Waldinger",  # international migration, race/ethnicity
        "Edward Walker",  # political sociology, social movements
        "Min Zhou",  # migration, race/ethnicity, Asian America
        "César J. Ayala",  # on the department page (Jan 2027)
        "Jessica L. Collett",  # on the department page (Jan 2027)
        "Faith M. Deckard",  # on the department page (Jan 2027)
        "Ian Lundberg",  # on the department page (Jan 2027)
        "Giovanni Rossi",  # on the department page (Jan 2027)
        "Andrés Villarreal",  # on the department page (Jan 2027)
        "Wei-hsin Yu",  # on the department page (Jan 2027)
    ],

    "UCLA Anthropology": [
        "Stephen Acabado",  # archaeology, landscape archaeology
        "Samy Alim",  # linguistic anthropology, Hip Hop studies
        "Hannah Appel",  # economic anthropology, capitalism
        "Clark Barrett",  # biological anthropology, evolutionary psychology
        "Abigail Bigham",  # biological anthropology, human genetics
        "Aomar Boum",  # sociocultural anthropology, Islam
        "Jeffrey Brantingham",  # archaeology, paleoanthropology
        "Jessica Cattelino",  # sociocultural anthropology, indigenous studies
        "Jason De Leon",  # archaeology, migration, violence
        "Erin Debenport",  # linguistic anthropology, indigenous languages
        "Daniel Fessler",  # biological anthropology, evolutionary psychology
        "Alan Fiske",  # psychological anthropology, social relationships
        "Molly Fox",  # biological anthropology, reproductive health
        "Akhil Gupta",  # sociocultural anthropology, development
        "Douglas Hollan",  # psychological anthropology, ethnopsychology
        "Paul Kroskrity",  # linguistic anthropology, language and culture
        "Richard Lesure",  # archaeology, Mesoamerica
        "Nancy Levine",  # sociocultural anthropology, family
        "Purnima Mankekar",  # sociocultural anthropology, digital media
        "Norma Mendoza-Denton",  # linguistic anthropology, sociophonetics
        "Li Min",  # archaeology, East Asian archaeology
        "Kyeyoung Park",  # sociocultural anthropology, Korean-American studies
        "Susan Perry",  # biological anthropology, primatology
        "Brooke Scelza",  # biological anthropology, behavioral ecology
        "Gregson Schachner",  # archaeology, North American Southwest
        "Monica Smith",  # archaeology, urbanism
        "Shannon Speed",  # sociocultural anthropology, indigenous rights
        "Jason Throop",  # psychological anthropology, phenomenology
        "Brian Wood",  # biological anthropology, hunter-gatherers
        "Yunxiang Yan",  # sociocultural anthropology, social change
        "Philippe Bourgois",  # medical anthropology, violence
        "Christopher Kelty",  # science and technology studies
        "S. Can Açıksöz",  # on the department page (Jan 2027)
        "Justin P. Dunnavant",  # on the department page (Jan 2027)
        "Laurie Kain Hart",  # on the department page (Jan 2027)
        "Koji Lau-Ozawa",  # on the department page (Jan 2027)
        "Zion Ariana Mengesha",  # on the department page (Jan 2027)
        "Caitlin R. O'Grady",  # on the department page (Jan 2027)
        "Sean Prall",  # on the department page (Jan 2027)
        "Karl Swinehart",  # on the department page (Jan 2027)
    ],

    "UCLA Geography": [
        "Kyle Cavanaugh",  # coastal ecology, remote sensing
        "Cindy Fan",  # migration, urbanization, China
        "Thomas Gillespie",  # biogeography, GIS, conservation
        "Susanna Hecht",  # political ecology, Latin America
        "Gregory Okin",  # environmental geography, biogeochemistry
        "Marilyn Raphael",  # climatology
        "Ananya Roy",  # urban geography, inequality
        "Yongwei Sheng",  # remote sensing, water resources
        "Michael Shin",  # historical geography, Korea
        "Michael Storper",  # economic geography, cities
        "Kelly Turner",  # urban geography, sustainability
        "Gawain Antell",  # on the department page (Jan 2027)
        "Stephen Bell",  # on the department page (Jan 2027)
        "Lieba Faier",  # on the department page (Jan 2027)
        "Jamie Goodwin-White",  # on the department page (Jan 2027)
        "Kaily Heitz",  # on the department page (Jan 2027)
        "Juan Herrera",  # on the department page (Jan 2027)
        "Kelly Kay",  # on the department page (Jan 2027)
        "Yue Li",  # on the department page (Jan 2027)
        "Yanlan Liu",  # on the department page (Jan 2027)
        "Glen MacDonald",  # on the department page (Jan 2027)
        "Adam Moore",  # on the department page (Jan 2027)
        "Shaina Potts",  # on the department page (Jan 2027)
        "Park Williams",  # on the department page (Jan 2027)
    ],

    "UCLA Linguistics": [
        "Dylan Bumford",  # semantics, pragmatics, logic
        "David Goldstein",  # historical linguistics, syntax
        "Jesse Harris",  # language processing, psycholinguistics
        "Tim Hunter",  # computational linguistics, syntax
        "Sun-Ah Jun",  # phonetics, intonation, prosody
        "Jonah Katz",  # phonology, phonetics, music cognition
        "Stefan Keine",  # syntax, morphosyntax
        "Anoop Mahajan",  # syntactic theory, South Asian languages
        "Claire Moore-Cantwell",  # phonology, psycholinguistics
        "Laurel Perkins",  # computational linguistics, language acquisition
        "Ethan Poole",  # syntactic theory, semantics
        "Jessica Rett",  # semantics, pragmatics
        "Yael Sharvit",  # semantics, pragmatics
        "Megha Sundara",  # phonetics, speech perception, infants
        "Harold Torrence",  # syntax, African and Native American languages
        "Michelle Yuan",  # syntax, morphosyntax
        "Kie Zuraw",  # phonology, Austronesian languages
        "Jack Duff",  # on the department page (Jan 2027)
        "Benjamin Eischens",  # on the department page (Jan 2027)
    ],

    "UCLA Communication": [
        "Gregory Bryant",  # vocal communication, evolution
        "Tim Groeling",  # political communication
        "Stuart Soroka",  # political communication
        "PJ Lamberson",  # social networks, mathematical modeling
        "Homa Hosseinmardi",  # computational communication, social media
        "Rick Dale",  # on the department page (Jan 2027)
        "Rachit Dubey",  # on the department page (Jan 2027)
        "Tao Gao",  # on the department page (Jan 2027)
        "Martie Haselton",  # on the department page (Jan 2027)
        "Kerri Johnson",  # on the department page (Jan 2027)
        "Georgia Kernell",  # on the department page (Jan 2027)
        "Elisa Kreiss",  # on the department page (Jan 2027)
        "Steve Stroessner",  # on the department page (Jan 2027)
        "Anne Warlaumont",  # on the department page (Jan 2027)
    ],

    # ==========================================================================
    # HUMANITIES (~257 faculty)
    # ==========================================================================

    "UCLA Philosophy": [
        "Josh Armstrong",  # Language, Mind, Cognitive Science
        "Tyler Burge",  # Language and Logic, Mind, Epistemology
        "Adam Crager",  # Ancient Greek Philosophy, Metaphysics
        "Sam Cumming",  # Philosophy of Language, Semantics
        "Gabriel Greenberg",  # Language, Mind, Depiction
        "Mark Greenberg",  # Mind, Language, Law, Meta-Ethics
        "Barbara Herman",  # Moral Philosophy, Kant's Ethics
        "Pamela Hieronymi",  # Ethics, Moral Responsibility
        "Karolina Hubner",  # Early modern philosophy
        "A.J. Julius",  # Moral, Political, and Economic Theory
        "Kareem Khalifa",  # Philosophy of Science
        "Gavin Lawrence",  # Ethics, Ancient Philosophy
        "Calvin Normore",  # Medieval and Early Modern Philosophy
        "Michael Rescorla",  # Philosophy of Mind, Logic
        "Sherrilyn Roush",  # Philosophy of Science, Epistemology
        "Seana Shiffrin",  # Moral, Political, Law
        "Sean Walsh",  # Philosophy of logic, Mathematics
        "Vida Yao",  # Ethics and moral psychology
        "David Blank",  # on the department page (Jan 2027)
        "Paul Taylor",  # on the department page (Jan 2027)
    ],

    "UCLA History": [
        "Andrew Apter",  # African, World history
        "Sebouh Aslanian",  # Early modern world and Armenian history
        "Eric Avila",  # 20th century U.S. urban, cultural, race
        "Soraya de Chadarevian",  # Science history
        "Robin Derby",  # Modern Latin America & Caribbean
        "Caroline Ford",  # European history
        "James Gelvin",  # Middle East history
        "Jessica Goldberg",  # Medieval and Jewish history
        "Andrea S. Goldman",  # Chinese history, cultural history
        "Nile Green",  # World, South Asian, Islamic history
        "Toby Higbie",  # U.S. social history, labor history
        "Katsuya Hirano",  # Early modern and modern Japan
        "Robin D. G. Kelley",  # U.S., African-American Diaspora
        "Jamie Kreiner",  # Late Antiquity and medieval history
        "Vinay Lal",  # South and Southeast Asian, world history
        "Ghislaine Lydon",  # African history, economies
        "Kelly Lytle Hernandez",  # U.S. history
        "Benjamin Madley",  # Native America, U.S. West
        "Katherine Marino",  # U.S. and Latin American history
        "Jared McBride",  # Russia, Ukraine, Eastern Europe
        "David Myers",  # Jewish, European history
        "Carla Pestana",  # U.S. history, Atlantic World
        "Sarah Abrevaya Stein",  # Jewish and Sephardic studies
        "Brenda Stevenson",  # U.S., African American history
        "Sanjay Subrahmanyam",  # South Asian, European, world history
        "Kevin Terraciano",  # Colonial Latin America, Mesoamerica
        "Stella Ghervas",  # on the department page (Jan 2027)
        "William Marotti",  # on the department page (Jan 2027)
        "Valerie J. Matsumoto",  # on the department page (Jan 2027)
        "Kyle T. Mays",  # on the department page (Jan 2027)
        "H. Glenn Penny",  # on the department page (Jan 2027)
        "David D. Phillips",  # on the department page (Jan 2027)
        "Alexandra Minna Stern",  # on the department page (Jan 2027)
        "William R. Summerhill",  # on the department page (Jan 2027)
        "Stefania Tutino",  # on the department page (Jan 2027)
        "Scot D. Brown",  # on the department page (Jan 2027)
        "Peter J. Hudson",  # on the department page (Jan 2027)
        "Choon Hwee Koh",  # on the department page (Jan 2027)
        "Muriel C. McClendon",  # on the department page (Jan 2027)
        "Minayo A. Nasiali",  # on the department page (Jan 2027)
        "Elizabeth O'Brien",  # on the department page (Jan 2027)
        "Fernando Pérez-Montesinos",  # on the department page (Jan 2027)
        "Peter J. Stacey",  # on the department page (Jan 2027)
        "Sharon J. Traweek",  # on the department page (Jan 2027)
        "Bharat J. Venkat",  # on the department page (Jan 2027)
        "Craig B. Yirush",  # on the department page (Jan 2027)
        "Meng Zhang",  # on the department page (Jan 2027)
        "Miloš Jovanović",  # on the department page (Jan 2027)
        "Kevin Y. Kim",  # on the department page (Jan 2027)
        "Vivien Tejada",  # on the department page (Jan 2027)
        "Hollian Wint",  # on the department page (Jan 2027)
    ],

    "UCLA English": [
        "Ali Behdad",  # Postcolonial Studies, Travel Literature
        "Adam Bradley",  # African American Literature
        "Joseph Bristow",  # Victorian Literature
        "Christine Chism",  # Medieval Studies
        "Elizabeth DeLoughrey",  # Postcolonial and environmental studies
        "Helen E. Deutsch",  # Eighteenth-century literature
        "Fred D'Aguiar",  # Poetry, Creative Writing
        "Matthew Fisher",  # Medieval Literature
        "Barbara Fuchs",  # Early Modern Literature
        "Yogita Goyal",  # African Literature, Postcolonial Studies
        "Jonathan H. Grossman",  # Victorian Literature
        "Ursula K. Heise",  # Environmental humanities
        "Mitchum Huehls",  # Contemporary Literature
        "Eric Jager",  # Medieval Literature
        "Eleanor Kaufman",  # Critical Theory
        "Rachel C. Lee",  # Asian American Literature
        "Christopher Looby",  # American Literature
        "Saree Makdisi",  # Romantic Literature, Postcolonial Studies
        "Claire McEachern",  # Renaissance Literature
        "Harryette R. Mullen",  # Poetry, African American Literature
        "Anahid Nersessian",  # Romantic Literature
        "Rafael Perez-Torres",  # Chicano Literature
        "Michael Rothberg",  # Holocaust Studies, Memory Studies
        "Mona Simpson",  # Creative Writing, Fiction
        "Justin Torres",  # Creative Writing, Fiction
        "Robert N. Watson",  # Shakespeare, Renaissance Literature
        "Blake Allmendinger",  # on the department page (Jan 2027)
        "Michael J. Colacurcio",  # on the department page (Jan 2027)
        "Arthur L. Little, Jr.",  # on the department page (Jan 2027)
        "Marissa K. López",  # on the department page (Jan 2027)
        "Uri G. McMillan",  # on the department page (Jan 2027)
        "Brian K. Stefans",  # on the department page (Jan 2027)
        "Alexandra Minna Stern",  # on the department page (Jan 2027)
        "Michael C. Cohen",  # on the department page (Jan 2027)
        "Louise E. Hornby",  # on the department page (Jan 2027)
        "Carrie L. Hyde",  # on the department page (Jan 2027)
        "Sarah T. Kareem",  # on the department page (Jan 2027)
        "David J. Russell",  # on the department page (Jan 2027)
        "Cristobal S. Silva",  # on the department page (Jan 2027)
        "Daniel S. Snelson",  # on the department page (Jan 2027)
        "Caroline A. Streeter",  # on the department page (Jan 2027)
        "Arvind Thomas",  # on the department page (Jan 2027)
        "Erica M. Weaver",  # on the department page (Jan 2027)
        "Aditya M. Bahl",  # on the department page (Jan 2027)
        "Rebecca E. Foote",  # on the department page (Jan 2027)
        "Summer Kim Lee",  # on the department page (Jan 2027)
        "Alexander M. Mazzaferro",  # on the department page (Jan 2027)
        "Ho'esta Mo'e'hahne",  # on the department page (Jan 2027)
        "Aliya Ram",  # on the department page (Jan 2027)
        "Cass Turner",  # on the department page (Jan 2027)
        "Xuan Juliana Wang",  # on the department page (Jan 2027)
    ],

    "UCLA Comparative Literature": [
        "Nouri Gana",  # Comparative Literature
        "David W. MacFadyen",  # Comparative Literature, Slavic Studies
        "Anjali Prabhu",  # Comparative Literature, French
        "Todd S. Presner",  # Yiddish Studies, Digital Humanities
        "David C. Schaberg",  # Chinese Literature
        "Shu-mei Shih",  # Comparative Literature, Asian Studies
        "Zrinka Stahuljak",  # Medieval Literature, French
        "Whitney Arnold",  # on the department page (Jan 2027)
        "Ali Behdad",  # on the department page (Jan 2027)
        "Stephanie Bosch Santana",  # on the department page (Jan 2027)
        "Lilya Kaganovsky",  # on the department page (Jan 2027)
        "Allison Kanner-Botan",  # on the department page (Jan 2027)
        "Eleanor Kaufman",  # on the department page (Jan 2027)
        "Kathleen L. Komar",  # on the department page (Jan 2027)
        "Tamara Levitz",  # on the department page (Jan 2027)
        "Saree Makdisi",  # on the department page (Jan 2027)
        "Nancy Alicia Martinez",  # on the department page (Jan 2027)
        "Michael Rothberg",  # on the department page (Jan 2027)
        "Ana Ugarte Fernández",  # on the department page (Jan 2027)
        "Yasemin Yildiz",  # on the department page (Jan 2027)
    ],

    "UCLA Art History": [
        "George Baker",  # Modern and Contemporary Art
        "Lamia Balafrej",  # Arts of Middle East and North Africa
        "Tiffany E. Barber",  # African American Art
        "Meredith Cohen",  # Medieval Art and Architecture
        "Sharon Gerstel",  # Byzantine Art and Archaeology
        "Kristopher W. Kersey",  # Arts of Japan
        "Hui-shu Lee",  # Chinese Art
        "Saloni Mathur",  # Modern and Contemporary South Asian Art
        "Stella Nair",  # Indigenous Arts of the Americas
        "Lothar von Falkenhausen",  # Chinese Art and Archaeology
        "Bronwen Wilson",  # Renaissance and Early Modern Art
        "Kency Cornejo",  # on the department page (Jan 2027)
        "Zirwat Chowdhury",  # on the department page (Jan 2027)
        "Seunghye Lee",  # on the department page (Jan 2027)
        "Thiago Sevilhano Puglieri",  # on the department page (Jan 2027)
        "David H. Schneller",  # on the department page (Jan 2027)
        "Glenn Wharton",  # on the department page (Jan 2027)
    ],

    "UCLA Musicology": [
        "Joy H. Calico",  # Musicology
        "Nina S. Eidsheim",  # Musicology, Voice Studies
        "Robert W. Fink",  # Musicology, Popular Music
        "Mark L. Kligman",  # Jewish Music
        "Raymond L. Knapp",  # Musicology, American Musical Theater
        "Tamara J.M. Levitz",  # Musicology, 20th-century Music
        "Timothy D. Taylor",  # Ethnomusicology, Popular Music
        "Michael B. Beckerman",  # on the department page (Jan 2027)
        "Cesar Favila",  # on the department page (Jan 2027)
        "Thomas Hodgson",  # on the department page (Jan 2027)
        "Jenny Olivia Johnson",  # on the department page (Jan 2027)
        "David MacFadyen",  # on the department page (Jan 2027)
        "Catherine Provenzano",  # on the department page (Jan 2027)
        "Jessica Schwartz",  # on the department page (Jan 2027)
        "Elizabeth Randell Upton",  # on the department page (Jan 2027)
    ],

    "UCLA Information Studies": [
        "Michelle L. Caswell",  # Archival Studies, Social Justice
        "Jonathan Furner",  # Information Theory
        "Anne J. Gilliland",  # Archival Studies, Digital Humanities
        "Christopher M. Kelty",  # Anthropology of Information
        "Safiya U. Noble",  # Digital Media, Technology and Race
        "Sarah T. Roberts",  # Content Moderation, Digital Labor
        "Ramesh Srinivasan",  # Digital Cultures, Indigenous Knowledge
        "Miriam Posner",  # Digital Humanities
        "Louis M. Gomez",  # on the department page (Jan 2027)
        "Gregory H. Leazer",  # on the department page (Jan 2027)
        "Robert D. Montoya",  # on the department page (Jan 2027)
        "Tonia N. Sutherland",  # on the department page (Jan 2027)
        "Shawn G. VanCour",  # on the department page (Jan 2027)
        "Melissa Villa Nicholas",  # on the department page (Jan 2027)
        "Cindy Anh Nguyen",  # on the department page (Jan 2027)
        "Noopur A. Raval",  # on the department page (Jan 2027)
        "Thuy Vo Dang",  # on the department page (Jan 2027)
    ],

    "UCLA Public Policy (Luskin)": [
        "Randall Akee",  # Economic development, American Indian Studies
        "Daniel J. Benjamin",  # Behavioral Decision Making
        "Darin Christensen",  # Political Science
        "Robert Fairlie",  # Entrepreneurship, Economic development
        "Martin Gilens",  # Political Science, Social Welfare
        "Neal Halfon",  # Pediatrics, Community Health
        "Jody Heymann",  # Health Policy
        "Jill R. Horwitz",  # Law and Policy
        "Felicia Knaul",  # Medicine and Public Policy
        "Michael Lens",  # Urban Planning and Policy
        "Susanne Lohmann",  # Political Science, Mathematics
        "Paavo Monkkonen",  # Urban Planning and Policy
        "Megan Mullin",  # Innovation and Sustainability
        "Aaron Panofsky",  # Sociology, Society and Genetics
        "Edward A. Parson",  # Environmental Law
        "Mark A. Peterson",  # Political Science, Health Policy
        "Ninez A. Ponce",  # Health Policy
        "Gary M. Segura",  # Political Science, Chicano Studies
        "Michael A. Stoll",  # Urban Planning
        "Brian D. Taylor",  # Urban Planning, Transportation Studies
        "Arturo Vargas Bustamante",  # Health Policy and Management
        "Wesley Yin",  # Management
        "Jasmine D. Hill",  # on the department page (Jan 2027)
        "Carlo Medici",  # on the department page (Jan 2027)
        "Isaac M. Opper",  # on the department page (Jan 2027)
        "Emily K. Weisburst",  # on the department page (Jan 2027)
        "Zachary C. Steinert-Threlkeld",  # on the department page (Jan 2027)
        "J. Christopher Zepeda-Millán",  # on the department page (Jan 2027)
        "Meredith Phillips",  # on the department page (Jan 2027)
    ],

    # =============================================================================
    # MORE DEPARTMENTS (Jan 2027, from department pages and the UC catalogs)
    # =============================================================================

    "UCLA African American Studies": [
        "Shamara Alhassan",
        "Walter Allen",
        "Bryonn Bain",
        "Adam Bradley",
        "Scot Brown",
        "Justin Dunnavant",
        "Ugo Edu",
        "Lorrie Frasure",
        "Yogita Goyal",
        "Cheryl I. Harris",
        "Kelly Lytle Hernández",
        "Tyrone C. Howard",
        "Darnell Hunt",
        "Marcus Anthony Hunter",
        "Ralina Joseph",
        "Terence Keel",
        "Cheryl L. Keyes",
        "Kyle T. Mays",
        "Uri McMillan",
        "Alesia Montgomery",
        "Safiya Umoja Noble",
        "Sobukwe Odinga",
        "Keston Perry",
        "Brenda E. Stevenson",
        "Caroline Streeter",
        "Dominic Taylor",
        "Sherod Thaxton",
        "Courtney Thomas Tobin",
    ],

    "UCLA American Indian Studies": [
        "Theresa Ambo",
        "Nikki Barry",
        "Tria Blu Wakpa",
        "Jessica Cattelino",
        "Erin Debenport",
        "Vicente Diaz",
        "Ray Huaute",
        "Paul Kroskrity",
        "Benjamin Madley",
        "Ananda Marin",
        "Teresa McCarty",
        "Nancy Marie Mithlo",
        "Angela R. Riley",
        "Desi Small-Rodriguez",
        "Shannon Speed",
        "Christine Taitano Delisle",
        "Lauren Van Schilfgaarde",
    ],

    "UCLA Anderson School of Management": [
        "Reza H. Ahmadi",
        "John W. Asker",
        "Corinne B. Bendersky",
        "Daniel J. Benjamin",
        "Antonio E. Bernardo",
        "Felipe Caro",
        "Eugene M. Caruso",
        "M. Keith Chen",
        "Mikhail Chernov",
        "Charles J. Corbett",
        "Dana Cuff",
        "Magali A. Delmas",
        "Sanford E. DeVoe",
        "Aimee L. Drolet Rossi",
        "Sebastian Edwards",
        "Andrea L. Eisfeldt",
        "Craig R. Fox",
        "Henry L. Friedman",
        "Stuart A. Gabriel",
        "Mark J. Garmaise",
        "Paola Giuliano",
        "Noah J. Goldstein",
        "Carla Hayn",
        "Hal E. Hershfield",
        "Catherine M. Holmes",
        "Gareth James",
        "Lars A. Lochstoer",
        "Elisa F. Long",
        "Francis A. Longstaff",
        "Tyler S. Muir",
        "Stavros Panageas",
        "Ricardo N. Perez Truglia",
        "Kumar Rajaram",
        "Mariko Sakakibara",
        "Rakesh K. Sarin",
        "Margaret J. Shih",
        "Sanjay Sood",
        "Olav J. Sorenson",
        "Stephen A. Spiller",
        "Avanidhar Subrahmanyam",
        "Siew Hong Teoh",
        "Miguel M. Unzueta",
        "John D. Villasenor",
        "Nico Voigtländer",
        "Romain T. Wacziarg",
        "Ivo I. Welch",
        "Wesley E. Yin",
        "Robert Zeithammer",
        "Anand V. Bodapati",
        "Fernanda Bravo",
        "Hengchen Dai",
        "Jana Gallus",
        "Valentin P. Haddad",
        "Kareem F. Haggag",
        "Barney P. Hartman-Glaser",
        "Bernard Herskovic",
        "Brett W. Hollenbeck",
        "Elisabeth Honka",
        "Ian I. Larkin",
        "Beatrice Michaeli",
        "Velibor V. Mišic",
        "Auyon A. Siddiq",
        "Melanie S. Wasserman",
        "Jennifer A. Whitson",
        "Shi Zhang",
        "Francisco J. Castro",
        "Hanne K. Collins",
        "Johannes Eichstaedt",
        "Ashvin D. Gandhi",
        "Joyce C. He",
        "Erica Xuewei Jiang",
        "Harriet Jeon",
        "Jennifer L. Kao",
        "Mark P. Kim",
        "Shohini Kundu",
        "H. Tai Lam",
        "Alicea Lieberman",
        "M. Kathleen Ngangoué",
        "Christopher W. Poliquin",
        "Scott R. Rodilitz",
        "Gregor Schubert",
        "Franklin P. Shaddy",
        "Terrence Shi",
        "Clémence Tricaud",
        "Brian N. Wheaton",
        "Jane Y. Wu",
        "Sherry Jueyu Wu",
        "Yihao Yuan",
        "Jinyuan Zhang",
    ],

    "UCLA Architecture and Urban Design": [
        "Hitoshi Abe",
        "Dana Cuff",
        "Neil M. Denari",
        "Georgina Huljich",
        "Greg S. Lynn",
        "Heather L. Roberge",
        "A. Kutan Ayata",
        "Salmaan Craig",
        "Mariana Ibañez",
        "Ayala Levin",
        "Michael Osman",
        "Jason K. Payne",
        "Cristóbal Amunátegui",
        "Miroslava Brooks",
        "Samaa Elimam",
    ],

    "UCLA Art": [
        "Andrea Fraser",
        "Rodney T. McMillian",
        "Rebecca J. Morris",
        "Hirsch Perlman",
        "Anna M. Sew Hoy",
        "Cauleen Smith",
        "Vishal Jugdeo",
        "Tarrah Krajnak",
        "Candice C. Lin",
        "Rodrigo A. Valenzuela",
        "Cosmo D. Whyte",
        "Molly Zuckerman-Hartung",
        "Gelare Khoshgozaran",
        "Troy Michie",
    ],

    "UCLA Asian American Studies": [
        "Victor Bascara",
        "Lucy Mae San Pablo Burns",
        "Keith L. Camacho",
        "Jolie Chea",
        "Jennifer Chun",
        "Evyn Lê Espiritu Gandhi",
        "Grace Kyungwon Hong",
        "Nour Joudah",
        "Purnima Mankekar",
        "Natalie Masuoka",
        "Valerie Matsumoto",
        "Sean Metzger",
        "Kyeyoung Park",
        "Loubna Qutami",
        "Cindy Sangalang",
        "Renee Tajima-Peña",
        "Karen Umemoto",
        "Lisa Uperesa",
        "Lee Ann S. Wang",
        "David K. Yoo",
        "Min Zhou",
    ],

    "UCLA Asian Languages & Cultures": [
        "Michael S. Berry",
        "Torquil Duthie",
        "George E. Dutton",
        "Michael D. Emmerich",
        "Christopher P. Hanscom",
        "Stephanie W. Jamison",
        "Suk-Young Kim",
        "Namhee Lee",
        "Seiji M. Lippit",
        "David C. Schaberg",
        "Shu-mei Shih",
        "Hongyin Tao",
        "Stephanie Balkwill",
        "Michiko Kaneyasu",
        "Min Li",
        "Sung-Deuk Oak",
        "Oona Paredes",
        "Satoko Shimazaki",
        "Sixiang Wang",
        "Yinghui Wu",
        "Huijun Mai",
        "Thu-Huong Nguyen-Vo",
    ],

    "UCLA Chicana/o and Central American Studies": [
        "Leisy J. Abrego",
        "Karina Alma",
        "Eric Avila",
        "Matt A. Barreto",
        "Maylei Blackwell",
        "Floridalma Boj Lopez",
        "Héctor Calderón",
        "Genevieve Carpio",
        "Laura Chávez-Moreno",
        "Kency Cornejo",
        "Jason De León",
        "Yessica Garcia Hernandez",
        "Alicia Gaspar de Alba",
        "Raúl Hinojosa-Ojeda",
        "Robert Chao Romero",
        "Veronica Terriquez",
        "Abel Valenzuela Jr.",
        "Chris Zepeda-Millán",
    ],

    "UCLA Classics": [
        "David L. Blank",
        "Francesca K. Martelli",
        "Kathryn A. Morgan",
        "John K. Papadopoulos",
        "Alex C. Purves",
        "Giulia Sissa",
        "Hannah Čulík-Baird",
        "Dieter Gunkel",
        "Chris J. Johanson",
        "N. Bryant Kirkland",
        "Sarah E. Beckmann",
        "Ella H. Haselswerdt",
        "Kelly Nguyen",
        "Lydia M. Spielberg",
        "Adriana M. Vazquez",
    ],

    "UCLA Community Health Sciences": [
        "Hiram Beltrán-Sánchez",
        "Kayla De La Haye",
        "Gilbert C. Gee",
        "Jessica D. Gipson",
        "Alma D. Guerrero",
        "Randall S. Kuhn",
        "James A. Macinko",
        "May Sudhinaraset",
        "Ondine S. von Ehrenstein",
        "Lindsay F. Wiley",
        "Dana R. Garfin",
        "Bo-Kyung E. Kim",
        "Philip M. Massey",
        "Whitney N. Pirtle",
        "Courtney S. Thomas Tobin",
        "Jennifer A. Wagman",
    ],

    "UCLA Design Media Arts": [
        "Steven F. Anderson",
        "Erkki I. Huhtamo",
        "Peter B. Lunenfeld",
        "Lauren L. McCarthy",
        "Rebeca Méndez",
        "Casey E.B. Reas",
        "Ramesh Srinivasan",
        "Eddo I. Stern",
        "Victoria Vesna",
        "Chandler B. McWilliams",
        "Mindy Seu",
        "Jenna B. Caravello",
        "Romi Morrison",
        "Daniel S. Snelson",
    ],

    "UCLA Education": [
        "H. Samy Alim",
        "Walter R. Allen",
        "Ron Avi Astor",
        "Alison L. Bailey",
        "Li Cai",
        "Mitchell J. Chang",
        "Christina A. Christie",
        "Eddie R. Cole",
        "Robert Cooper",
        "Richard Desjardins",
        "Nicole Else-Quest",
        "Megan L. Franke",
        "Inmaculada M. García-Sánchez",
        "Louis M. Gomez",
        "Tyrone C. Howard",
        "Sylvia Hurtado",
        "Minjeong Jeon",
        "Connie L. Kasari",
        "José-Felipe Martinez",
        "Teresa L. McCarty",
        "Rashmita S. Mistry",
        "Safiya U. Noble",
        "Edith S. Mukudi Omwami",
        "Lori D. Patton Davis",
        "Cecilia Rios-Aguilar",
        "John S. Rogers",
        "Lucrecia Santibañez",
        "Linda J. Sax",
        "Daniel G. Solórzano Jr.",
        "Ramesh Srinivasan",
        "Robert T. Teranishi",
        "Carlos A. Torres",
        "Jeffrey J. Wood",
        "Laura Wray-Lake",
        "Theresa J. Ambo",
        "M. Kevin Eagan Jr.",
        "David G. García",
        "Jennie K. Grammer",
        "Jessica C. Harris",
        "Ozan Jaquette",
        "Ananda M. Marin",
        "Anna J. Markowitz",
        "Nicole Mirra",
        "Mike Hoa Nguyen",
        "Erin Sanders O’Leary",
        "Federica Raia",
        "Cinthya Salazar",
        "Nicole B. Barry",
        "Susan Bush-Mecenas",
        "Laura C. Chávez-Moreno",
        "Christopher C. Jadallah",
        "Julissa O. Muñiz",
        "Jordan Rickles",
        "Jin Wang",
    ],

    "UCLA Environmental Health Sciences": [
        "Patrick Allard",
        "Jesus A. Araujo",
        "Alan I. Barreca",
        "Michael L. Jerrett",
        "Rachael M. Jones",
        "Jian Li",
        "Timothy Malloy",
        "Shane S. Que Hee",
        "Beate R. Ritz",
        "Wendie A. Robbins",
        "Irwin H. Suffet",
        "Yifang Zhu",
        "Lara J. Cushing",
        "Miriam E. Marlier",
        "Kirsten Schwarz",
        "Candace Su-Jung Tsai",
        "Feng Gao",
        "Yoshira O. Van Horne",
    ],

    "UCLA Epidemiology": [
        "Onyebuchi A. Arah",
        "Timothy F. Brewer",
        "Liwei Chen",
        "Susan D. Cochran",
        "Anne L. Coleman",
        "Pamina M. Gorbach",
        "Nina T. Harawa",
        "Mia Hashibe",
        "S. Jody Heymann",
        "Jian Li",
        "Matthew J. Mimiaga",
        "Jian Yu Rao",
        "Anne W. Rimoin",
        "Beate R. Ritz",
        "Teresa E. Seeman",
        "Ondine S. von Ehrenstein",
        "Zuo-Feng Zhang",
        "Alison Gemmill",
        "Su Yon Jung",
        "Elizabeth Rose Mayeda",
        "Roch A. Nianogo",
        "Akihiro Nishi",
        "Marissa J. Seamans",
    ],

    "UCLA Ethnomusicology": [
        "Cheryl L. Keyes",
        "Mark L. Kligman",
        "Steven J. Loza",
        "Anna F. Morcom",
        "Helen M. Rees",
        "Timothy D. Taylor",
        "Münir Beken",
        "Dexter Story",
    ],

    "UCLA European Languages & Transcultural Studies": [
        "Lia N. Brozgal",
        "Maria T. de Zubiaurre",
        "Thomas J. Harrison",
        "Eleanor K. Kaufman",
        "David D. Kim",
        "Alain M. Mabanckou",
        "Roberta Morosini",
        "Laure Murat",
        "Todd S. Presner",
        "Robert A. Rushing",
        "Zrinka Stahuljak",
        "Dominic R. Thomas",
        "Vetri Nathan",
        "Yasemin Yildiz",
        "Raphaëlle J. Burns",
        "Kalani B. Michell",
    ],

    "UCLA Film, Television and Digital Media": [
        "Steven F. Anderson",
        "Michael S. Berry",
        "Juan Pablo González",
        "Kristy M. Guevara-Flanagan",
        "Lianne Halfon",
        "George J. Huang",
        "Erkki I. Huhtamo",
        "Lilya Kaganovsky",
        "Gina Kim",
        "Deborah Nadoolman Landis",
        "Purnima Mankekar",
        "Denise R. Mann",
        "William C. McDonald",
        "Sean A. Metzger",
        "Phyllis A. Nagy",
        "Chon A. Noriega",
        "Kriss S. Ravetto-Biagioli",
        "Robert A. Rushing",
        "Teri E. Schwartz",
        "Charles E. Sheetz",
        "Celine P. Shimizu",
        "Amy Villarejo",
        "C. Fabian Wagmister",
        "Shelleen M. Greene",
        "Rory M. Kelly",
        "Ellen C. Scott",
        "Jasmine N. Trice",
        "Shawn G. VanCour",
    ],

    "UCLA Gender Studies": [
        "Juliann Anesi",
        "Heather Berg",
        "Alisa Bierria",
        "Dan Bustillo",
        "Giancarlo Cornejo",
        "Joshua Javier Guzmán",
        "Mashinka Firunts Hakopian",
        "Ju Hui Judy Han",
        "Grace Hong",
        "Zeynep K. Korkman",
        "Rachel C. Lee",
        "Uri McMillan",
        "Nancy Marie Mithlo",
        "Safiya Umoja Noble",
        "Sherene H. Razack",
        "Sarah T. Roberts",
        "Shannon Speed",
        "Christine Taitano Delisle",
        "Sharon Traweek",
        "Juliet A. Williams",
    ],

    "UCLA Health Policy and Management": [
        "Roshan Bastani",
        "Arturo Vargas Bustamante",
        "Daniel Eisenberg",
        "Joann G. Elmore",
        "Jose J. Escarce",
        "Susan L. Ettner",
        "Julio Frenk",
        "Patricia A. Ganz",
        "Lillian Gelberg",
        "Jessica D. Gipson",
        "Beth A. Glenn",
        "David E. Hayes-Bautista",
        "S. Jody Heymann",
        "Felicia S. Hodge",
        "Moira Inkelas",
        "Clifford Y. Ko",
        "Mark S. Litwin",
        "James A. Macinko Jr.",
        "Carol M. Mangione",
        "Vickie M. Mays",
        "Mark A. Peterson",
        "Ninez A. Ponce",
        "Ya-Chen Tina Shih",
        "Karen Woo",
        "Elizabeth M. Yano",
        "Xi Zhu",
        "Frederick J. Zimmerman",
        "Kristen R. Choi",
        "Jennifer A. Wagman",
        "Erika L. Crable",
        "Vilsa E. Curto",
        "Olivia S. Jung",
        "Kathryn M. Leifheit",
        "Kekoa Taparra",
        "Naomi B. Zewde",
    ],

    "UCLA Institute of the Environment and Sustainability": [
        "Alan Barreca",
        "William Boyd",
        "Magali (Maggie) Delmas",
        "Elizabeth DeLoughrey",
        "Robert Eagle",
        "Alex Hall",
        "Ursula K. Heise",
        "Liz Koslov",
        "Karen Aline McKinnon",
        "Alesia Montgomery",
        "Deepak Rajagopal",
        "Marilyn Raphael",
        "Pablo Saide",
        "H. Bradley Shaffer",
        "Monica L. Smith",
        "Aradhna Tripati",
    ],

    "UCLA Integrative Biology & Physiology": [
        "Gene D. Block",
        "Stephanie M. Correa",
        "Rachelle H. Crosbie",
        "Eric J. Deeds",
        "Mark A. Frye",
        "David L. Glanzman",
        "Elaine Y. Hsiao",
        "Ketema N. Paul",
        "Patricia E. Phelps",
        "Gina R. Poe",
        "Amy C. Rowat",
        "Barnett A. Schlinger",
        "Claudio J. Villanueva",
        "David W. Walker",
        "Stephanie A. White",
        "Roy Wollman",
        "Xinshu Grace Xiao",
        "Xia Yang",
        "Beau Alward",
        "Kacie D. Deters",
        "Stephanie Leal",
        "Duncan B. Leitch",
        "Pearl J. Quijada",
        "Valerie Tornini",
    ],

    "UCLA Labor Studies": [
        "Heather Berg",
        "Jennifer Jihye Chun",
        "Tobias Higbie",
        "Noah D. Zatz",
        "Chris Zepeda-Millan",
    ],

    "UCLA Law": [
        "Bryonn R. Bain",
        "Stephen M. Bainbridge",
        "LaToya J. Baldwin Clark",
        "Steven A. Bank",
        "Stuart A. Banner",
        "William C. Boyd",
        "Taimie L. Bryant",
        "Daniel J. Bussel",
        "Alejandro E. Camacho",
        "Ann E. Carlson",
        "Kimberly A. Clausing",
        "Beth A. Colgan",
        "Kimberle W. Crenshaw",
        "Scott L. Cummings",
        "Sharon Dolovich",
        "Ingrid V. Eagly",
        "Blake E.B. Emerson",
        "Joseph R. Fishkin",
        "Cary C. Franklin",
        "Stephen A. Gardbaum",
        "Mark D. Greenberg",
        "Ariela J. Gross",
        "Cheryl I. Harris",
        "Richard L. Hasen",
        "Barbara Herman",
        "Jerry Kang",
        "Sung Hui Kim",
        "Russell Korobkin",
        "Máximo Langer",
        "Douglas G. Lichtman",
        "David W. Marcus",
        "Mark P. McKenna",
        "Jon D. Michaels",
        "Jamelia Morgan",
        "Hiroshi Motomura",
        "Neil W. Netanel",
        "Jason S. Oh",
        "James J. Park",
        "K-Sue Park",
        "Edward A. Parson",
        "Sunita Patel",
        "Laura G. Pedraza Fariña",
        "Mark A. Peterson",
        "Kal Raustiala",
        "Fernán Restrepo",
        "Angela R. Riley",
        "Richard H. Sander",
        "Joanna C. Schwartz",
        "Andrew D. Selbst",
        "Seana Shiffrin",
        "Anna K. Spain Bradley",
        "Kirk J. Stark",
        "Richard H. Steinberg",
        "Rebecca Stone",
        "Xiyin Tang",
        "Sherod Thaxton",
        "Andrew Verstein",
        "John D. Villasenor",
        "Alex L. Wang",
        "Michael E. Waterstone",
        "Lindsay F. Wiley",
        "Adam D. Winkler",
        "Jonathan M. Zasloff",
        "Noah D. Zatz",
        "Yutian An",
        "Alexander L. Arnold",
        "Shirin S. Bakhshay",
        "Fanna Gamal",
        "Brian D. Highsmith",
        "Leslie N. Johns",
        "Aaron M. Littman",
        "Lauren V. van Schilfgaarde",
    ],

    "UCLA Music": [
        "James K. Bass",
        "Jan N. Berry Baker",
        "Regina D. Carter-Garnett",
        "Che-Yen B. Chen",
        "Lily Chen-Hafteck",
        "Vladimir Chernov",
        "Travis J. Cross",
        "Richard D. Danielpour",
        "James E. Darrah",
        "Michael E. Dean",
        "Inna Faliks",
        "Juliana K. Gondek",
        "Ben Hong",
        "William A. Kinderman",
        "Ian Krouse",
        "David S. Lefkowitz",
        "Jens H. Lindemann",
        "Neal H. Stulberg",
        "Michael Salim Washington",
        "David J. Kaplan",
        "Kay K. Rhie",
        "Melissa Bilal",
        "Johanna S. Gamboa-Kroesen",
        "Mike C. Lee",
        "Justin C. McManus",
    ],

    "UCLA Near Eastern Languages & Cultures": [
        "Khaled M. Abou El Fadl",
        "Carol A. Bakhos",
        "Aaron A. Burke",
        "Kathlyn Kara M. Cooney",
        "Michael D. Cooperson",
        "S. Peter Cowe",
        "Nouri Gana",
        "William M. Schniedewind",
        "M. Rahim Shayegan",
        "Susan E. Slyomovics",
        "Domenico Ingenito",
        "Gina V. Konstantopoulos",
        "Asma Sayeed",
        "Luke B. Yarbrough",
        "Solange Ashby",
        "Catherine E. Bonesho",
        "Lara L. Fabian",
        "Anthony D. Yates",
        "Aomar Boum",
        "Nile Green",
    ],

    "UCLA Slavic, East European & Eurasian Languages & Cultures": [
        "Lilya Kaganovsky",
        "Roman Koropeckyj",
        "Gail D. Lenhoff",
        "Igor Pilshchikov",
        "Ronald W. Vroon",
        "Tanya Ivanova-Sullivan",
        "Vadim Shneyder",
    ],

    "UCLA Social Welfare": [
        "Ron Avi Astor",
        "David Cohen",
        "Ian W. Holloway",
        "Poco D. Kernsmith",
        "Ananya Roy",
        "Laura Wray-Lake",
        "Leyla Karimli",
        "Lené F. Levy-Storms",
        "Amy E. Ritterbusch",
        "Carlos E. Santos",
        "Latoya A. Small",
        "Bianca D.M. Wilson",
        "Tatiana Londoño",
        "Judith L. Perrigo",
        "Cindy C. Sangalang",
        "Sicong Summer Sun",
        "David C. Turner III",
    ],

    "UCLA Society and Genetics": [
        "Patrick Allard",
        "Danielle Carr",
        "Soraya de Chadarevian",
        "Nanibaa’ Garrison",
        "Wayne Grody",
        "Terence Keel",
        "Christopher Kelty",
        "Hannah Landecker",
        "Jenny Chen Lu",
        "Jessica Lynch",
        "Megan McEvoy",
        "Aaron Panofsky",
        "Nicholas Shapiro",
        "Valerie Tornini",
        "Bharat Venkat",
    ],

    "UCLA Spanish & Portuguese": [
        "Adriana J. Bergero",
        "Verónica Cortínez",
        "John C. Dagenais",
        "Maria Maite T. de Zubiaurre",
        "Barbara Fuchs",
        "José Luiz Passos",
        "Maarten H. van Delden",
        "Patricia Arroyo Calderón",
        "Ji Young Kim",
        "Patrícia S. Lino",
        "Jorge Marturano",
        "Victoria E. Mateu",
        "Javier Patiño Loira",
        "Nohora A. Arrieta Fernández",
        "Alejandro Castro",
        "Rodrigo Ranero",
    ],

    "UCLA Theater": [
        "J. Ed Araiza",
        "Bryonn R. Bain",
        "Jeffrey A. Burke",
        "Jennifer M. Chang",
        "Myung Hee A. Cho",
        "Lap Chi Chu",
        "Chrisi Karvonides-Dushenko",
        "Suk-Young Kim",
        "Brian E. Kite",
        "Deborah Nadoolman Landis",
        "Sean A. Metzger",
        "Judith E. Moreland",
        "Sylvan M. Oswald",
        "Marike A. Splint",
        "Dominic A. Taylor",
        "Michelle Liu Carriger",
        "Adam Rigg",
        "Felipe Cervera",
        "Malika O. Oyetimein",
        "Angela L. Robinson",
    ],

    "UCLA Urban Planning": [
        "Eric R. Avila",
        "Evelyn A. Blumenberg",
        "Dana Cuff",
        "Susanna B. Hecht",
        "Michael C. Lens",
        "Anastasia Loukaitou-Sideris",
        "Michael K. Manville",
        "Adam S. Millard-Ball",
        "Paavo Monkkonen",
        "Vinit Mukhija",
        "Deepak Rajagopal",
        "Ananya Roy",
        "Michael A. Stoll",
        "Michael C. Storper",
        "Veronica Terriquez",
        "V. Kelly Turner",
        "Karen N. Umemoto",
        "Abel Valenzuela Jr.",
        "Amada Armenta",
        "Kian Goh",
        "Veronica Herrera",
        "José C. Loya",
        "Kirsten Schwarz",
        "Minjee Kim",
        "Elizabeth C. Koslov",
        "Marques A. Vestal",
    ],

    "UCLA World Arts and Cultures/Dance": [
        "Bryonn R. Bain",
        "David H. Gere",
        "Rebekah J. Kowal",
        "Victoria E. Marks",
        "Janet M. O’Shea",
        "Lionel A. Popkin",
        "Peter M. Sellars",
        "Aparna Sharma",
        "David Delgado Shorter",
        "Anurima Banerji",
        "Alexander J. Flynn",
        "Miguel Gutierrez",
        "Will J. Rawls",
        "Tria Blu Wakpa",
        "Ayasha C. Guerin",
        "Kate Ladenheim",
        "Wendy Sung",
    ],
}


def get_total_faculty_count():
    """Return total number of faculty in the database."""
    return sum(len(faculty_list) for faculty_list in UCLA_FACULTY.values())


def get_faculty_by_department(department_name):
    """Return faculty list for a specific department."""
    return UCLA_FACULTY.get(department_name, [])


def search_faculty(query):
    """Search for faculty by name across all departments."""
    query_lower = query.lower()
    results = []
    for dept, faculty_list in UCLA_FACULTY.items():
        for faculty in faculty_list:
            if query_lower in faculty.lower():
                results.append((dept, faculty))
    return results


def get_departments():
    """Return list of all departments."""
    return list(UCLA_FACULTY.keys())


if __name__ == "__main__":
    total = get_total_faculty_count()
    print(f"Total UCLA Faculty: {total}")
    print(f"\nDepartments: {len(get_departments())}")
    print("\nFaculty count by department:")
    for dept in sorted(UCLA_FACULTY.keys()):
        print(f"  {dept}: {len(UCLA_FACULTY[dept])}")
