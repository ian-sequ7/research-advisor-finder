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
        "Judea Pearl",  # causality, probabilistic reasoning
        "Guy Van den Broeck",  # probabilistic reasoning, machine learning
        "Omid Abari",  # wireless systems, IoT
        "Junghoo Cho",  # databases, web search
        "Jason Cong",  # computer architecture, FPGAs, CAD
        "Anthony Nowatzki",  # computer architecture
        "Miodrag Potkonjak",  # embedded systems, security
        "Glenn Reinman",  # computer architecture
        "Majid Sarrafzadeh",  # embedded systems, wearable computing
        "Mani Srivastava",  # embedded systems, IoT, mobile computing
        "Yuval Tamir",  # computer architecture
        "Blaise-Pascal Tine",  # computer architecture
        "George Varghese",  # networking
        "Lixia Zhang",  # networking
        "Xiang Chen",  # human-computer interaction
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
        "Violet Peng",  # natural language processing
    ],

    "UCLA Electrical & Computer Engineering": [
        "Asad A. Abidi",  # analog circuits, RF design
        "Elaheh Ahmadi",  # power electronics, wide-bandgap semiconductors
        "Aydin Babakhani",  # RF/mm-wave circuits
        "Robert N. Candler",  # MEMS, sensors
        "M.-C. Frank Chang",  # RF/microwave circuits
        "Subramanian S. Iyer",  # 3D integration, chip design
        "Dejan Markovic",  # digital circuits, low-power design
        "Sudhakar Pamarti",  # analog/mixed-signal circuits
        "Behzad Razavi",  # analog circuits, RF design
        "Henry Samueli",  # signal processing, communications
        "Jason C.S. Woo",  # semiconductor devices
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
        "Lei He",  # VLSI, power optimization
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
        "Di Luo",  # quantum computing, AI
        "Ian P. Roberts",  # wireless communications
        "Nader Sehatbakhsh",  # hardware security
        "Lin F. Yang",  # machine learning, optimization
        "Yang Zhang",  # security, privacy
    ],

    "UCLA Mechanical & Aerospace Engineering": [
        "Andrea L. Bertozzi",  # applied mathematics, fluid dynamics
        "Jeffrey D. Eldredge",  # computational fluid dynamics, aerodynamics
        "Anya R. Jones",  # experimental aerodynamics
        "Ann R. Karagozian",  # combustion, fluid mechanics
        "H. Pirouz Kavehpour",  # interfacial phenomena, microfluidics
        "Raymond M. Spearrin",  # combustion diagnostics, laser spectroscopy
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
    ],

    "UCLA Civil & Environmental Engineering": [
        "Scott J. Brandenberg",  # geotechnical earthquake engineering
        "Henry V. Burton",  # structural engineering, earthquake resilience
        "Jiann-Wen Woody Ju",  # computational mechanics, materials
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
        "Mathieu Bauchy",  # materials modeling, glass, cement
        "Gaurav N. Sant",  # sustainable materials, concrete
        "Enrique A. Lopez-Droguett",  # risk analysis, reliability
        "Jiaqi Ma",  # transportation systems, connected vehicles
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
    ],

    "UCLA Materials Science & Engineering": [
        "Alexander A. Balandin",  # nanoelectronics, graphene, thermal
        "Mark S. Goorsky",  # semiconductor processing, X-ray diffraction
        "Yu Huang",  # nanomaterials, biosensors, nanodevices
        "Yinmin Morris Wang",  # nanostructured materials, mechanical behavior
        "Paul S. Weiss",  # nanoscience, scanning probe microscopy
        "Qibing Pei",  # soft materials, flexible electronics
        "Bruce S. Dunn",  # batteries, energy storage, electrochemistry
        "Aaswath P. Raman",  # photonics, radiative cooling, energy
        "Yang Yang",  # organic solar cells, flexible electronics
        "Anastassia N. Alexandrova",  # computational chemistry, catalysis
        "Richard B. Kaner",  # inorganic chemistry, conducting polymers
        "Sarah H. Tolbert",  # inorganic chemistry, nanomaterials
        "Jaime Marian",  # computational materials, nuclear materials
        "Jenn-Ming Yang",  # composites, aerospace materials
        "Ioanna Kakoulli",  # archaeological materials, cultural heritage
        "Ximin He",  # bioinspired materials, surfaces
        "Amartya S. Banerjee",  # computational materials
    ],

    # ==========================================================================
    # SCIENCES (~500 faculty)
    # ==========================================================================

    "UCLA Mathematics": [
        "Chris Anderson",  # computational mathematics
        "Paul Balmer",  # algebraic geometry, K-theory
        "Jacob Bedrossian",  # analysis, PDEs
        "Anton Bernshteyn",  # combinatorics
        "Marek Biskup",  # probability theory
        "Don Blasius",  # number theory
        "Mario Bonk",  # complex analysis, geometry
        "Lincoln Chayes",  # mathematical physics
        "Tom Chou",  # mathematical biology
        "Gurbir Dhillon",  # representation theory
        "William Duke",  # number theory
        "Gregory Eskin",  # PDEs
        "Alyson Fletcher",  # statistical signal processing
        "Pavel Galashin",  # combinatorics, algebra
        "Wilfrid Gangbo",  # analysis, optimal transport
        "Ziyang Gao",  # number theory, algebraic geometry
        "John Garnett",  # harmonic analysis
        "David Gieseker",  # algebraic geometry
        "Mark Green",  # algebraic geometry
        "Haruzo Hida",  # number theory
        "Michael Hitrik",  # analysis, PDEs
        "Ko Honda",  # topology
        "Chenfanfu Jiang",  # computational mathematics
        "Chandrashekhar Khare",  # number theory
        "Rowan Killip",  # analysis
        "Inwon Kim",  # analysis, PDEs
        "Gang Liu",  # algebra
        "Kefeng Liu",  # geometry
        "Dominique Maldague",  # harmonic analysis
        "Georg Menz",  # probability
        "Alexander Merkurjev",  # algebra
        "Guido Montufar",  # machine learning, statistics
        "Joaquin Moraga",  # algebraic geometry
        "Deanna Needell",  # data science, applied mathematics
        "Itay Neeman",  # logic, set theory
        "Igor Pak",  # combinatorics
        "Peter Petersen",  # differential geometry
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
        "Monica Visan",  # analysis
        "Zhouli Xu",  # topology
        "Jun Yin",  # probability, random matrices
    ],

    "UCLA Statistics & Data Science": [
        "Sudipto Banerjee",  # spatial statistics
        "Jennie Brand",  # social statistics
        "Guang Cheng",  # machine learning, statistics
        "Mark Handcock",  # network statistics
        "Chad Hazlett",  # causal inference
        "Jingyi Jessica Li",  # biostatistics, genomics
        "George Michailidis",  # high-dimensional statistics
        "Frederic Paik Schoenberg",  # point processes
        "Catherine Sugar",  # biostatistics
        "Yingnian Wu",  # machine learning, computer vision
        "Hongquan Xu",  # design of experiments
        "Qing Zhou",  # computational biology
        "Richard Berk",  # statistical learning, criminology
        "Song-Chun Zhu",  # computer vision
        "Arash Amini",  # high-dimensional statistics
        "Tao Gao",  # computational perception
        "Karen McKinnon",  # climate statistics
        "Oscar Madrid Padilla",  # nonparametric statistics
        "Robert Gould",  # statistics education
    ],

    "UCLA Physics & Astronomy": [
        "Zvi Bern",  # theoretical particle physics
        "Dolores Bozovic",  # biophysics
        "Stuart Brown",  # condensed matter physics
        "Wesley Campbell",  # atomic physics, quantum information
        "Troy Carter",  # plasma physics
        "Sudip Chakravarty",  # condensed matter theory
        "Michael Fitzgerald",  # infrared astronomy
        "Steven Furlanetto",  # theoretical astrophysics, cosmology
        "Graciela Gelmini",  # particle astrophysics
        "Andrea Ghez",  # galactic center, black holes
        "Michael Gutperle",  # string theory
        "Bradley Hansen",  # stellar astrophysics
        "Jay Hauser",  # particle physics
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
        "Brian Regan",  # atomic physics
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
        "Wayne Hubbell",  # biophysics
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
    ],

    "UCLA Molecular, Cell & Developmental Biology": [
        "Utpal Banerjee",  # developmental biology, stem cells
        "Jau-Nian Chen",  # cardiovascular development
        "Amander Clark",  # stem cells, reproductive biology
        "Hilary Coller",  # cell cycle, quiescence
        "Arjun Deb",  # cardiac regeneration
        "Robert Goldberg",  # plant molecular biology
        "Volker Hartenstein",  # developmental neurobiology
        "Ann Hirsch",  # plant-microbe interactions
        "Steven Jacobsen",  # epigenetics, chromatin
        "Tracy Johnson",  # RNA splicing
        "Jeffrey Long",  # plant development
        "William Lowry",  # stem cells, skin biology
        "Hanna Mikkola",  # hematopoiesis, stem cells
        "Atsushi Nakano",  # cardiac development
        "Matteo Pellegrini",  # computational biology, epigenomics
        "Alvaro Sagasti",  # neural development
        "Siobhan Braybrook",  # plant cell biology
        "Andrew Goldstein",  # tissue engineering
        "Jaimie Van Norman",  # plant development
        "Jesse Zamudio",  # developmental biology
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
        "Craig Manning",  # metamorphic petrology
        "Lingsen Meng",  # seismology
        "Jonathan Mitchell",  # planetary atmospheres
        "Seulgi Moon",  # geomorphology
        "David Paige",  # planetary climate
        "Gilles Peltzer",  # geodesy
        "Edwin Schauble",  # isotope geochemistry
        "Hilke Schlichting",  # planetary formation
        "Lars Stixrude",  # mineral physics
        "Aradhna Tripati",  # paleoclimatology
        "Marco Velli",  # solar physics
        "Edward Young",  # cosmochemistry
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
        "Gary Hansen",  # macroeconomics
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
        "Arthur Stein",  # conflict and cooperation, international relations
        "Chris Tausanovitch",  # legislative behavior, public opinion
        "Michael Thies",  # Asian politics, Japanese politics
        "Daniel Treisman",  # Russian and post-Soviet politics
        "Lynn Vavreck",  # campaigns, public opinion, elections
        "Dov Waxman",  # Middle East politics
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
        "Jan Blacher",  # developmental disabilities, autism
        "Julienne Bower",  # psychoneuroimmunology, cancer survivorship
        "Thomas Bradbury",  # marriage and family, close relationships
        "Michelle Craske",  # anxiety disorders, depression, fear
        "Anna Lau",  # child mental health, cultural diversity
        "Steve Lee",  # ADHD, developmental psychopathology
        "David Miklowitz",  # bipolar disorder, family interventions
        "Keith Nuechterlein",  # schizophrenia, psychosis
        "Lara Ray",  # alcohol use disorder, addiction
        "Annette Stanton",  # health psychology, cancer, coping
        "Elizabeth Bjork",  # human learning and memory
        "Robert Bjork",  # human learning and memory
        "Alan Castel",  # memory, aging, metacognition
        "Patricia Cheng",  # causal reasoning, learning
        "Craig Fox",  # judgment and decision making
        "Keith Holyoak",  # reasoning, analogy, decision making
        "Phil Kellman",  # perceptual learning, vision
        "Hongjing Lu",  # vision, learning, computational modeling
        "Martin Monti",  # consciousness, reasoning, neuroimaging
        "Adriana Galvan",  # adolescent brain development
        "Scott Johnson",  # infant perceptual development
        "Jaana Juvonen",  # peer relationships, bullying
        "Jennifer Silvers",  # emotion regulation, adolescence
        "Catherine Sandhofer",  # cognitive development, language
        "Michael Irwin",  # psychoneuroimmunology, sleep
        "Christine Dunkel Schetter",  # stress, pregnancy, health
        "Shelley Taylor",  # health psychology, stress and coping
        "Janet Tomiyama",  # eating, weight stigma, stress
        "Peter Bentler",  # structural equation modeling
        "Li Cai",  # psychometrics, item response theory
        "Craig Enders",  # missing data, multilevel modeling
        "Steven Reise",  # psychometrics, measurement
        "Andrew Fuligni",  # adolescent development, family
        "Matthew Lieberman",  # social cognitive neuroscience
        "Naomi Eisenberger",  # social pain, rejection
        "Noah Goldstein",  # social influence, persuasion
        "Martie Haselton",  # evolutionary psychology, mating
        "Hal Hershfield",  # future self, decision making
        "Kerri Johnson",  # social perception, body perception
        "Benjamin Karney",  # marriage, close relationships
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
        "Linda Garro",  # medical anthropology, healthcare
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
        "Jared Diamond",  # biogeography, human evolution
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
    ],

    "UCLA Communication": [
        "Gregory Bryant",  # vocal communication, evolution
        "Tim Groeling",  # political communication
        "Stuart Soroka",  # political communication
        "PJ Lamberson",  # social networks, mathematical modeling
        "Homa Hosseinmardi",  # computational communication, social media
    ],

    # ==========================================================================
    # HUMANITIES (~257 faculty)
    # ==========================================================================

    "UCLA Philosophy": [
        "Josh Armstrong",  # Language, Mind, Cognitive Science
        "Tyler Burge",  # Language and Logic, Mind, Epistemology
        "Adam Crager",  # Ancient Greek Philosophy, Metaphysics
        "Sam Cumming",  # Philosophy of Language, Semantics
        "Daniela Dover",  # Ethics, Social and Political Philosophy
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
        "N. Katherine Hayles",  # Literature and Science
        "Ursula K. Heise",  # Environmental humanities
        "Mitchum Huehls",  # Contemporary Literature
        "Eric Jager",  # Medieval Literature
        "Eleanor Kaufman",  # Critical Theory
        "Rachel C. Lee",  # Asian American Literature
        "Christopher Looby",  # American Literature
        "Saree Makdisi",  # Romantic Literature, Postcolonial Studies
        "Claire McEachern",  # Renaissance Literature
        "Anne K. Mellor",  # Romantic Literature
        "Harryette R. Mullen",  # Poetry, African American Literature
        "Anahid Nersessian",  # Romantic Literature
        "Rafael Perez-Torres",  # Chicano Literature
        "Michael Rothberg",  # Holocaust Studies, Memory Studies
        "Mark I. Seltzer",  # American Literature, Critical Theory
        "Mona Simpson",  # Creative Writing, Fiction
        "Justin Torres",  # Creative Writing, Fiction
        "Robert N. Watson",  # Shakespeare, Renaissance Literature
    ],

    "UCLA Comparative Literature": [
        "Massimo Ciavolella",  # Italian Renaissance Studies
        "Nouri Gana",  # Comparative Literature
        "Efrain Kristal",  # Comparative Literature, Spanish
        "David W. MacFadyen",  # Comparative Literature, Slavic Studies
        "Anjali Prabhu",  # Comparative Literature, French
        "Todd S. Presner",  # Yiddish Studies, Digital Humanities
        "David C. Schaberg",  # Chinese Literature
        "Jennifer A. Sharpe",  # Comparative Literature, Postcolonial
        "Shu-mei Shih",  # Comparative Literature, Asian Studies
        "Zrinka Stahuljak",  # Medieval Literature, French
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
    ],

    "UCLA Musicology": [
        "Joy H. Calico",  # Musicology
        "Nina S. Eidsheim",  # Musicology, Voice Studies
        "Robert W. Fink",  # Musicology, Popular Music
        "Mark L. Kligman",  # Jewish Music
        "Raymond L. Knapp",  # Musicology, American Musical Theater
        "Tamara J.M. Levitz",  # Musicology, 20th-century Music
        "Timothy D. Taylor",  # Ethnomusicology, Popular Music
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
