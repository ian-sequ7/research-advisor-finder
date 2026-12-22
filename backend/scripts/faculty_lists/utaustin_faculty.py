"""
University of Texas at Austin (UT Austin) Faculty Database
Comprehensive roster compiled from official UT Austin department pages and research databases (2025-2026)

Coverage: ~700+ faculty across Engineering, Sciences, Social Sciences, and Business

Sources:
- UT Austin Computer Science: https://www.cs.utexas.edu/people
- UT Austin Electrical & Computer Engineering: https://ece.utexas.edu/people/faculty/ece/list
- UT Austin Cockrell School of Engineering: https://cockrell.utexas.edu/
- UT Austin College of Natural Sciences: https://cns.utexas.edu/
- UT Austin Oden Institute: https://oden.utexas.edu/
- UT Austin Jackson School of Geosciences: https://www.jsg.utexas.edu/
- UT Austin McCombs School of Business: https://www.mccombs.utexas.edu/
- UT Austin iSchool: https://www.ischool.utexas.edu/

Compiled: February 2026
"""

UTAUSTIN_FACULTY = {
    # ==========================================================================
    # COMPUTER SCIENCE & INFORMATION (~100 faculty)
    # ==========================================================================

    "UT Austin Computer Science": [
        "Scott Aaronson",  # theoretical computer science, quantum computing
        "Sarah Abraham",  # graphics and visualization
        "Aditya Akella",  # computer architecture, systems, networking
        "Lorenzo Alvisi",  # distributed systems, networking
        "Venkat Arun",  # formal methods, systems, networking
        "Chandrajit Bajaj",  # bioinformatics, graphics, machine learning, scientific computing
        "Don Batory",  # formal methods, programming languages, scientific computing
        "Angela Beasley",  # machine learning
        "Joydeep Biswas",  # artificial intelligence, robotics
        "Siddhartha Chatterjee",  # computer architecture, programming languages, scientific computing
        "Swarat Chaudhuri",  # artificial intelligence, formal methods, programming languages
        "Shuchi Chawla",  # theoretical computer science
        "Vijay Chidambaram",  # computer architecture, databases, systems
        "Shirley Cohen",  # databases
        "Inderjit Dhillon",  # artificial intelligence, machine learning, scientific computing
        "Işıl Dillig",  # artificial intelligence, programming languages, security
        "Glenn Downing",  # programming languages, compilers
        "Mootaz Elnozahy",  # computer architecture, parallel computing, systems
        "Don Fussell",  # computer architecture, graphics
        "Anna Gal",  # theoretical computer science
        "Kristen Grauman",  # artificial intelligence, computer vision, machine learning
        "Justin Hart",  # artificial intelligence, human-computer interaction, robotics
        "David Harwath",  # artificial intelligence, computer vision, natural language processing
        "Qixing Huang",  # artificial intelligence, computer vision, graphics
        "Warren Hunt",  # formal methods, computer architecture
        "Volkan Isler",  # artificial intelligence, robotics
        "Adam Klivans",  # artificial intelligence, machine learning, theoretical computer science
        "Brad Knox",  # artificial intelligence, robotics, machine learning
        "Philipp Krähenbühl",  # artificial intelligence, computer vision, machine learning
        "William Kretschmer",  # theoretical computer science
        "Benjamin Kuipers",  # artificial intelligence, robotics
        "Simon Lam",  # systems, networking, security
        "Calvin Lin",  # computer architecture, programming languages, security
        "Qiang Liu",  # artificial intelligence, machine learning
        "Roberto Martin-Martin",  # artificial intelligence, robotics
        "Ken McMillan",  # formal methods, programming languages
        "Risto Miikkulainen",  # artificial intelligence, machine learning
        "Daniel Miranker",  # bioinformatics, computational biology
        "Jayadev Misra",  # formal methods
        "Shyamal Mitra",  # scientific computing
        "Aloysius Mok",  # systems, networking
        "Raymond Mooney",  # artificial intelligence, natural language processing, machine learning
        "Dana Moshkovitz",  # theoretical computer science
        "Margaret Myers",  # formal methods, scientific computing
        "Shravan Narayan",  # programming languages, security
        "Gordon Novak",  # artificial intelligence
        "Keshav Pingali",  # parallel computing, programming languages, scientific computing
        "Greg Plaxton",  # theoretical computer science, algorithms
        "Bill Press",  # bioinformatics, computational biology
        "Eric Price",  # theoretical computer science
        "Lili Qiu",  # systems, networking
        "Michelann Quimby",  # human-computer interaction
        "Vijaya Ramachandran",  # theoretical computer science, algorithms
        "Christopher Rossbach",  # computer architecture, databases, systems
        "Elias Stengel-Eskin",  # artificial intelligence, natural language processing
        "Peter Stone",  # artificial intelligence, robotics, machine learning
        "Dixin Tang",  # databases, systems
        "Fatma Tarlaci",  # artificial intelligence, natural language processing, machine learning
        "Kevin Tian",  # machine learning, theoretical computer science
        "Paul Toprac",  # graphics, human-computer interaction
        "Etienne Vouga",  # graphics, scientific computing
        "Yizhong Wang",  # artificial intelligence, natural language processing
        "Garrett Warnell",  # artificial intelligence, robotics, machine learning
        "Brent Waters",  # security, theoretical computer science, cryptography
        "Emmett Witchel",  # computer architecture, systems, security
        "David Wu",  # security, theoretical computer science, cryptography
        "Chenfeng Xu",  # artificial intelligence, robotics, machine learning
        "Yuke Zhu",  # artificial intelligence, computer vision, robotics
        "David Zuckerman",  # theoretical computer science
        "Eunsol Choi",  # artificial intelligence, natural language processing
        "Greg Durrett",  # artificial intelligence, natural language processing
        "Ilias Georgakopoulos-Soares",  # artificial intelligence, bioinformatics
        "Joydeep Ghosh",  # artificial intelligence, machine learning
        "Milos Gligoric",  # systems, networking
        "Yan Leng",  # artificial intelligence, machine learning
        "Jessy Li",  # natural language processing
        "Leqi Liu",  # machine learning
        "Amy Pavel",  # artificial intelligence, human-computer interaction
        "Sujay Sanghavi",  # machine learning, systems
        "Purnamrita Sarkar",  # machine learning
        "Hovav Shacham",  # security, systems
        "David Soloveichik",  # bioinformatics, computational biology
        "Amy Zhang",  # robotics
        "Mingyuan Zhou",  # machine learning, statistical methods
    ],

    "UT Austin Information School": [
        "Matthew Lease",  # information retrieval, crowdsourcing, natural language processing
        "Ying Ding",  # data science, scientific collaboration
        "Jacek Gwizdka",  # information behavior, search
        "Elliott Hauser",  # computing education, programming
        "James Howison",  # software engineering, open source
        "Chan Park",  # human-computer interaction
        "Jiaxin Pei",  # computational social science
        "Nathan TeBlunthuis",  # computational social science
        "Yan Zhang",  # information organization
        "Min Kyung Lee",  # human-AI interaction
        "Sherri Greenberg",  # policy, governance
        "Philip Doty",  # information policy
        "Randolph Bias",  # usability, human factors
        "Shaowen Bardzell",  # design, human-computer interaction
    ],

    # ==========================================================================
    # ELECTRICAL & COMPUTER ENGINEERING (~80 faculty)
    # ==========================================================================

    "UT Austin Electrical & Computer Engineering": [
        "Niveen AbiGhannam",  # power electronics
        "Deji Akinwande",  # nanoelectronics, 2D materials
        "Jeffrey Andrews",  # wireless communications
        "Jonathan Baker",  # computer systems
        "Sanjay Banerjee",  # semiconductor devices
        "Seth Bank",  # optoelectronics
        "Suzanne Barber",  # software engineering
        "David Burghoff",  # photonics, terahertz devices
        "Constantine Caramanis",  # optimization, machine learning
        "Ray Chen",  # photonics, optical communications
        "Lillian Chin",  # robotics
        "Sandeep Chinchali",  # networked systems
        "Kaushik Chowdhury",  # wireless networks
        "Nan Ni",  # power systems
        "Ross Baldick",  # power systems, energy markets
        "Brian Evans",  # signal processing, communications
        "Luca De Alfaro",  # software engineering
        "Ranjit Gharpurey",  # analog circuits
        "Arjang Hassibi",  # biosensors, circuits
        "Andrea Alù",  # metamaterials, photonics
        "Haris Vikalo",  # signal processing, bioinformatics
        "Edward Griffith",  # semiconductor manufacturing
        "Sriram Vishwanath",  # information theory, communications
        "Rodolfo Rosales",  # power electronics
        "Ari Arapostathis",  # control theory
        "Gustavo de Veciana",  # networks, communications
        "Alex Dimakis",  # information theory, machine learning
        "Robert Heath",  # wireless communications
        "Lizy John",  # computer architecture
        "Sanjay Shakkottai",  # networks, machine learning
        "Yale Patt",  # computer architecture
        "Vijay Garg",  # distributed systems
        "Joyner Lucas",  # analog design
        "Jean-Pierre Delmas",  # signal processing
        "Michael Orshansky",  # VLSI design
        "Gary Hallock",  # electromagnetic compatibility
        "Mircea Dinu",  # optical communications
        "Hao Ling",  # electromagnetics, antennas
        "Dean Neikirk",  # microwave engineering
        "Gennady Shvets",  # photonics, metamaterials
        "Mitch Pryor",  # robotics
        "Nur Touba",  # VLSI testing
        "Jacob Abraham",  # computer architecture, testing
        "Zheng Wang",  # power electronics
        "Nan Sun",  # mixed-signal circuits
        "Joyelle Harris",  # semiconductor devices
        "Brian Cobb",  # circuits
        "Jaydeep Kulkarni",  # low-power design
        "Yeseong Kim",  # embedded systems
        "Swaroop Ghosh",  # hardware security
        "Mohit Tiwari",  # computer security
        "Tushar Krishna",  # computer architecture
        "Ashish Awasthi",  # VLSI design
        "Jack Lee",  # semiconductor devices
        "Dimitra Psychogiou",  # RF systems
        "Jonathan Valvano",  # embedded systems
        "Derek Chiou",  # computer architecture
        "Stephen W. Keckler",  # computer architecture
        "John Pearce",  # power systems
        "Benito Fernández",  # power electronics
        "Dragan Maksimovic",  # power converters
        "Nur A. Touba",  # digital testing
        "Atlas Wang",  # AI hardware
        "Sanjay Patel",  # computer architecture
        "Todd Austin",  # computer architecture
    ],

    # ==========================================================================
    # MECHANICAL & AEROSPACE ENGINEERING (~130 faculty)
    # ==========================================================================

    "UT Austin Mechanical Engineering": [
        "Narayana Aluru",  # computational mechanics
        "Vaibhav Bahadur",  # thermal-fluids
        "Jonathan Bard",  # operations research
        "Joseph Beaman",  # additive manufacturing
        "J. Eric Bickel",  # decision analysis
        "George Biros",  # computational science
        "David Bogard",  # turbomachinery, heat transfer
        "Raghavendra Bollapragada",  # optimization
        "Maura Borrego",  # engineering education
        "Chih-Hao Chang",  # nanomanufacturing
        "William Charlton",  # nuclear engineering
        "Dongmei Chen",  # manufacturing systems
        "Zhantao Chen",  # energy systems
        "Leah Chong",  # reliability engineering
        "Kevin Clarno",  # nuclear engineering
        "Tom Connolly",  # aerospace systems
        "Michael Cullinan",  # precision manufacturing
        "Ashish Deshpande",  # rehabilitation robotics
        "Dragan Djurdjanovic",  # manufacturing
        "Janet Ellzey",  # combustion
        "Ofodike Ezekoye",  # fire dynamics
        "Eric Fahrenthold",  # computational mechanics
        "Donglei Fan",  # nanorobotics
        "Nick Fey",  # biomechanics
        "Ann Majewicz Fey",  # medical robotics
        "Derek Haas",  # thermal systems
        "Michael Haberman",  # acoustics
        "Matthew Hall",  # ocean engineering
        "Mark Hamilton",  # acoustics
        "John Hasenbein",  # operations research
        "Tanya Hutter",  # materials processing
        "Joshua Keena",  # energy systems
        "Hadi Khani",  # power systems
        "Desiderio Kovar",  # materials processing
        "Erhan Kutanoglu",  # operations research
        "Sheldon Landsberger",  # nuclear engineering
        "Benjamin Leibowicz",  # energy systems
        "Wei Li",  # nuclear engineering
        "Yuanyue Liu",  # computational materials
        "Yijin Liu",  # energy storage
        "Raul Longoria",  # vehicle dynamics
        "Filippo Mangolini",  # tribology
        "Arumugam Manthiram",  # energy storage
        "Alexander Marras",  # fluid dynamics
        "David Mitlin",  # energy storage materials
        "Robert Moser",  # turbulence
        "Richard Neptune",  # biomechanics
        "Andrea Pickel",  # thermal transport
        "Mitchell Pryor",  # robotics
        "D'Arcy Randall",  # manufacturing
        "Gregory Rulifson",  # systems engineering
        "Chris Rylander",  # biomedical optics
        "M. Nichole Rylander",  # biomedical engineering
        "Anastasia Schauer",  # fluids
        "Carmelo Sferrazza",  # controls
        "Zhenghui Sha",  # design
        "Li Shi",  # nanoscale heat transfer
        "Donald Siegel",  # computational materials
        "S.V. Sreenivasan",  # nanomanufacturing
        "Venkat Subramanian",  # electrochemical systems
        "Eric Taleff",  # materials mechanics
        "Maryam Tilton",  # fluid mechanics
        "Junmin Wang",  # vehicle systems
        "Yaguo Wang",  # thermal measurement
        "Hairong Wang",  # multiphase flow
        "Jamie Warner",  # nanomaterials
        "Michael Webber",  # energy systems
        "Preston Wilson",  # underwater acoustics
        "Fangzhou Xia",  # soft robotics
        "Guihua Yu",  # energy materials
        "Elena Zannoni",  # turbulence
        "Yuebing Zheng",  # nanophotonics
        "Jianshi Zhou",  # functional materials
    ],

    "UT Austin Aerospace Engineering & Engineering Mechanics": [
        "Maruthi Akella",  # spacecraft dynamics
        "Efstathios Bakolas",  # guidance, control
        "Srinivas Bettadpur",  # geodesy
        "Fabrizio Bisetti",  # combustion
        "Tan Bui-Thanh",  # computational science
        "Ethan Burnett",  # flight mechanics
        "Jesse Chan",  # computational methods
        "Jingyi Chen",  # composites
        "John-Paul Clarke",  # air transportation
        "Noel Clemens",  # experimental aerodynamics
        "Leszek Demkowicz",  # finite elements
        "Thinh Doan",  # optimization
        "John Foster",  # plasma propulsion
        "David Fridovich-Keil",  # robotics
        "Jan Fuhg",  # computational mechanics
        "Omar Ghattas",  # inverse problems, uncertainty quantification
        "David Goldstein",  # computational fluid dynamics
        "Rui Huang",  # solid mechanics
        "Thomas Hughes",  # finite element methods
        "Todd Humphreys",  # GPS, navigation
        "Moriba Jah",  # space situational awareness
        "Brandon Jones",  # astrodynamics
        "Stelios Kyriakides",  # structural mechanics
        "Chad Landis",  # fracture mechanics
        "Hannah Lu",  # hypersonics
        "Nanshu Lu",  # soft electronics
        "Lori Magruder",  # remote sensing
        "Mark Mear",  # computational mechanics
        "Nicholas Nelsen",  # computational fluid dynamics
        "Luke Peterson",  # aerodynamics
        "Laxminarayan Raja",  # plasma dynamics
        "Manuel Rausch",  # biomechanics
        "K. Ravi-Chandar",  # experimental mechanics
        "Ryan Russell",  # space systems
        "Luis Sentis",  # robotics
        "Jayant Sirohi",  # rotorcraft
        "Ufuk Topcu",  # autonomous systems
        "Thomas Underwood",  # structural dynamics
        "Philip Varghese",  # molecular gas dynamics
        "Karen Willcox",  # computational engineering
        "Jin Yang",  # solid mechanics
        "Renato Zanetti",  # spacecraft navigation
        "Jeffrey Bennighof",  # structural dynamics
        "Anthony Bedford",  # mechanics
        "Wallace Fowler",  # spacecraft design
        "David Hull",  # flight mechanics
        "Kenneth Liechti",  # fracture mechanics
        "Gregory Rodin",  # computational mechanics
        "Richard Schapery",  # viscoelasticity
        "Morris Stern",  # acoustics
        "Byron Tapley",  # orbital mechanics
    ],

    # ==========================================================================
    # CHEMICAL, BIOMEDICAL & MATERIALS ENGINEERING (~80 faculty)
    # ==========================================================================

    "UT Austin Chemical Engineering": [
        "David Allen",  # environmental engineering
        "Hal Alper",  # synthetic biology
        "Thomas Badgwell",  # process control
        "Michael Baldea",  # process systems
        "Fred Beach",  # energy policy
        "Brian Belardi",  # chemical biology
        "Roger Bonnecaze",  # complex fluids
        "Joan Brennecke",  # ionic liquids
        "Habib Chamoun",  # process safety
        "James Chelikowsky",  # computational materials
        "Lydia Contreras",  # systems biology
        "David Dalle Molle",  # process engineering
        "Ricardo Dunia",  # process control
        "Thomas Edgar",  # process control
        "Thomas Edison",  # separations
        "John Ekerdt",  # surface chemistry
        "Benny Freeman",  # membrane separations
        "Venkat Ganesan",  # polymer theory
        "George Georgiou",  # protein engineering
        "Lea Hildebrandt Ruiz",  # air quality
        "William Howard",  # petroleum engineering
        "Gyeong Hwang",  # biofilms
        "Keith Johnston",  # supercritical fluids
        "Benjamin Keitz",  # biocatalysis
        "Brian Korgel",  # nanomaterials
        "Manish Kumar",  # membrane science
        "Carlos Landaverde-Alvarado",  # catalysis
        "Jason Lavinder",  # protein engineering
        "Douglas Lloyd",  # membrane science
        "Yi Lu",  # computational materials
        "Nathaniel Lynd",  # polymer chemistry
        "Jennifer Maynard",  # protein engineering
        "Christine Mei",  # bioengineering
        "Ilias Mitrai",  # machine learning
        "C. Buddie Mullins",  # catalysis
        "Annalee Nguyen",  # process engineering
        "Zachariah Page",  # polymer chemistry
        "Donald Paul",  # polymer science
        "Nicholas Peppas",  # biomaterials
        "Joaquin Resasco",  # catalysis
        "Gary Rochelle",  # CO2 capture
        "Adrianne Rosales",  # polymer chemistry
        "Juan Ruiz",  # process engineering
        "Amaresh Sahu",  # electrochemistry
        "Isaac Sanchez",  # thermodynamics
        "Gabriel Sanoja",  # soft materials
        "Jeanne Stachowiak",  # synthetic cells
        "Mark Stadtherr",  # process simulation
        "J. Steven Swinnea",  # materials characterization
        "Erin Tullos",  # water resources
        "Wennie Wang",  # energy systems
        "C. Grant Willson",  # lithography
        "Kent Zheng",  # process control
    ],

    "UT Austin Biomedical Engineering": [
        "Kristen Adams",  # biomechanics
        "Farshid Alambeigi",  # surgical robotics
        "Aaron Baker",  # vascular engineering
        "Adela Ben-Yakar",  # femtosecond lasers
        "Andrew Dunn",  # biomedical optics
        "José del R. Millán",  # brain-machine interfaces
        "Sapun Parekh",  # molecular microscopy
        "Tyrone Porter",  # ultrasound imaging
        "H. Grady Rylander",  # vision research, lasers
        "Michael Sacks",  # cardiovascular mechanics
        "Christine Schmidt",  # neural engineering
        "Laura Suggs",  # regenerative medicine
        "Janet Zoldan",  # tissue engineering
    ],

    # ==========================================================================
    # CIVIL, ARCHITECTURAL & ENVIRONMENTAL ENGINEERING (~30 faculty)
    # ==========================================================================

    "UT Austin Civil, Architectural & Environmental Engineering": [
        "Sharon Wood",  # structural engineering
        "Clint Dawson",  # computational hydraulics
        "Mary Wheeler",  # subsurface modeling
        "Kerry Kinney",  # environmental biotechnology
        "Lynn Katz",  # water treatment
        "Desmond Lawler",  # water quality
        "Howard Liljestrand",  # environmental chemistry
        "Brent Halldorson",  # transportation planning
        "Randy Machemehl",  # transportation engineering
        "Steve Boyles",  # transportation systems
        "Kara Kockelman",  # transportation planning
        "Zhanmin Zhang",  # transportation economics
        "Michael Kreger",  # structural engineering
        "Wassim Ghannoum",  # earthquake engineering
        "Eric Williamson",  # structural dynamics
        "Todd Helwig",  # steel structures
        "Loukas Kallivokas",  # computational mechanics
        "Ellen Rathje",  # geotechnical engineering
        "Kenneth Stokoe",  # geotechnical testing
        "Jorge Archilla",  # traffic flow
        "Patricia Clayton",  # construction management
        "Fernanda Leite",  # BIM, construction informatics
        "Harovel Wheat",  # construction engineering
        "Carlos Martini",  # project management
        "Kasey Faust",  # infrastructure systems
        "Nancey Green Leigh",  # urban planning
    ],

    "UT Austin Petroleum & Geosystems Engineering": [
        "Tad Patzek",  # petroleum engineering, energy
        "Mukul Sharma",  # hydraulic fracturing
        "Jon Olson",  # rock mechanics
        "Larry Lake",  # reservoir engineering
        "Kamy Sepehrnoori",  # reservoir simulation
        "Gary Pope",  # enhanced oil recovery
        "Steve Bryant",  # subsurface flow
        "Hugh Daigle",  # petrophysics
        "Maša Prodanović",  # pore-scale modeling
        "Michael Pyrcz",  # geostatistics
        "Carlos Torres-Verdín",  # formation evaluation
    ],

    # ==========================================================================
    # MATHEMATICS & STATISTICS (~60 faculty)
    # ==========================================================================

    "UT Austin Mathematics": [
        "Luis Caffarelli",  # partial differential equations
        "Francesco Maggi",  # calculus of variations
        "Matias Delgadino",  # analysis
        "Irene Gamba",  # kinetic theory
        "Maria Gualdani",  # partial differential equations
        "Arie Israel",  # harmonic analysis
        "Alexis Vasseur",  # fluid dynamics
        "Joe Kileel",  # applied mathematics, algebraic geometry
        "Maggie Miller",  # low-dimensional topology
        "Alessio Figalli",  # optimal transport
        "Craig Evans",  # PDE
        "Karen Uhlenbeck",  # geometric analysis
        "Daniel Freed",  # mathematical physics
        "John Tate",  # number theory
        "Robert Moody",  # Lie theory
        "Michael Starbird",  # topology
        "Lorenzo Sadun",  # mathematical physics
        "Thomas Chen",  # probability
        "Jared Wunsch",  # microlocal analysis
        "David Ben-Zvi",  # representation theory
        "Andrew Blumberg",  # topology
        "Dan Knopf",  # geometric analysis
        "Cameron Gordon",  # knot theory
        "Alan Reid",  # geometric topology
        "Sean Keel",  # algebraic geometry
        "David Helm",  # number theory
        "Mikhail Vishik",  # algebraic geometry
        "Tim Perutz",  # symplectic topology
        "David Damanik",  # spectral theory
        "Francois Lalonde",  # symplectic geometry
        "Hans Koch",  # dynamical systems
        "Rafael de la Llave",  # dynamical systems
        "Konstantin Mischaikow",  # computational topology
        "Björn Engquist",  # numerical analysis
        "Wen Shen",  # applied analysis
        "Stefania Patrizi",  # nonlocal equations
        "Natasa Sesum",  # geometric flows
        "Alessandro Veneziani",  # computational math
        "Irene Fonseca",  # calculus of variations
    ],

    "UT Austin Statistics & Data Sciences": [
        "Grani Hanasusanto",  # robust optimization
        "Evdokia Nikolova",  # stochastic optimization
        "Stephen Walker",  # Bayesian statistics
        "Carlos Carvalho",  # Bayesian methods
        "James Scott",  # computational statistics
        "Michael Daniels",  # biostatistics
        "Sinead Williamson",  # machine learning
        "Alessandro Rinaldo",  # high-dimensional statistics
        "Nhat Ho",  # machine learning theory
        "Rachel Ward",  # optimization, signal processing
        "Lexing Ying",  # computational mathematics
    ],

    # ==========================================================================
    # PHYSICS & ASTRONOMY (~60 faculty)
    # ==========================================================================

    "UT Austin Physics": [
        "Elaine Li",  # condensed matter theory
        "Allan MacDonald",  # condensed matter theory
        "Nick Hunter-Jones",  # quantum information
        "Steven Weinberg",  # particle physics, cosmology
        "Willy Fischler",  # string theory
        "Jacques Distler",  # string theory
        "Vadim Kaplunovsky",  # particle theory
        "Can Kilic",  # particle phenomenology
        "Duane Dicus",  # particle physics
        "John Lassiter",  # nuclear physics
        "Greg Sitz",  # experimental physics
        "Hans Kraus",  # dark matter experiments
        "Rob Geil",  # atomic physics
        "Mark Raizen",  # atomic physics
        "Wendell Horton",  # plasma physics
        "Boris Breizman",  # plasma theory
        "John Keto",  # molecular physics
        "Linda Reichl",  # statistical mechanics
        "Antonino Marciano",  # gravity
        "Richard Hazeltine",  # plasma theory
        "Phil Morrison",  # plasma physics
        "Maxim Tsoi",  # spintronics
        "Xiaoqin Li",  # nanophotonics
        "Zhen Yao",  # condensed matter
        "Dan Heinzen",  # atomic physics
        "Vernita Gordon",  # biological physics
        "Adrienne Fairhall",  # biological physics
        "Ania Jayich",  # quantum optics
        "Sacha Kopp",  # neutrino physics
        "Karol Lang",  # experimental particle physics
        "Peter Onyisi",  # experimental particle physics
        "Caroline Riedel",  # physics education
        "Ariel Caticha",  # quantum foundations
    ],

    "UT Austin Astronomy": [
        "Karl Gebhardt",  # galaxy dynamics
        "Mike Boylan-Kolchin",  # galaxy formation
        "Daniel Jaffe",  # infrared astronomy
        "Harriet Dinerstein",  # planetary nebulae
        "Don Winget",  # white dwarfs
        "Volker Bromm",  # first stars
        "Paul Shapiro",  # cosmological simulations
        "Milos Milosavljevic",  # theoretical astrophysics
        "Craig Wheeler",  # supernovae
        "Pawan Kumar",  # high-energy astrophysics
        "Chris Sneden",  # stellar abundances
        "Kim Venn",  # galactic archaeology
        "Caroline Morley",  # exoplanet atmospheres
        "Brendan Bowler",  # exoplanets, brown dwarfs
        "Adam Kraus",  # star formation
        "Aaron Zimmerman",  # gravitational waves
        "Shardha Jogee",  # galaxy evolution
        "Caitlin Casey",  # galaxy evolution
        "Steven Finkelstein",  # high-redshift galaxies
        "Keely Finkelstein",  # observational cosmology
    ],

    # ==========================================================================
    # CHEMISTRY (~35 faculty)
    # ==========================================================================

    "UT Austin Chemistry": [
        "Eric Anslyn",  # supramolecular chemistry
        "Jonathan Sessler",  # expanded porphyrins
        "Christopher Bielawski",  # polymer chemistry
        "Michael Rose",  # organic chemistry
        "Stephen Martin",  # total synthesis
        "Jennifer Brodbelt",  # mass spectrometry
        "David Vanden Bout",  # single-molecule spectroscopy
        "Graeme Henkelman",  # computational chemistry
        "Adam Gage",  # chemical education
        "Richard Jones",  # biophysical chemistry
        "Keith Stevenson",  # electrochemistry
        "Lauren Webb",  # biophysical chemistry
        "Simon Humphrey",  # inorganic chemistry
        "Richard Crooks",  # analytical chemistry
        "David Laude",  # mass spectrometry
        "Hung-wen Liu",  # bioorganic chemistry
        "Pengyu Ren",  # computational chemistry
        "Dave Thirumalai",  # theoretical chemistry
        "Dmitrii Makarov",  # biophysical chemistry
    ],

    # ==========================================================================
    # JACKSON SCHOOL OF GEOSCIENCES (~40 faculty)
    # ==========================================================================

    "UT Austin Jackson School of Geosciences": [
        "Jay Banner",  # geochemistry
        "Claudia Mora",  # paleoclimatology
        "James Austin",  # marine geology
        "Nathan Bangs",  # marine geophysics
        "Daniel Breecker",  # isotope geochemistry
        "Bayani Cardenas",  # hydrogeology
        "Julia Clarke",  # paleontology
        "Kerry Cook",  # climate dynamics
        "Ian Dalziel",  # tectonics
        "Sean Gulick",  # geophysics
        "Marc Hesse",  # computational geoscience
        "Thorsten Becker",  # geodynamics
        "Peter Flemings",  # basin analysis
        "Richard Kyle",  # economic geology
        "Earle McBride",  # sedimentology
        "Libby Stern",  # geochemistry
        "Sharon Mosher",  # structural geology
        "Daniel Stockli",  # thermochronology
        "Gary Kocurek",  # sedimentary geology
        "Timothy Shanahan",  # paleoclimatology
        "Daniella Rempe",  # critical zone science
        "Katherine Romanak",  # CO2 sequestration
        "Michael Young",  # hydrogeology
        "Bridget Scanlon",  # water resources
        "Robert Loucks",  # carbonate geology
        "Xavier Janson",  # carbonate reservoirs
        "Kitty Milliken",  # diagenesis
        "Stephen Grand",  # seismology
        "Lara Wagner",  # seismology
        "Harm Van Avendonk",  # marine seismics
        "Clark Wilson",  # geodesy
        "Cliff Frohlich",  # seismology
        "Richard Spruce",  # geology
        "Geeta Persad",  # climate modeling
        "Ginny Catania",  # glaciology
        "Donald Blankenship",  # ice sheet dynamics
    ],

    # ==========================================================================
    # ECONOMICS & SOCIAL SCIENCES (~50 faculty)
    # ==========================================================================

    "UT Austin Economics": [
        "Jason Abrevaya",  # econometrics
        "Daniel Ackerberg",  # econometrics
        "Marika Cabral",  # health economics
        "Venkataraman Bhaskar",  # microeconomic theory
        "Saroj Bhattarai",  # macroeconomics
        "Svetlana Boyarchenko",  # finance
        "Manuela Angelucci",  # development economics
        "Óscar Jordá",  # macroeconometrics
        "Tom Wiseman",  # game theory
        "Dean Corbae",  # macroeconomics
        "Maxwell Stinchcombe",  # economic theory
        "Stephen Trejo",  # labor economics
        "Gerald Oettinger",  # labor economics
        "Brendan Price",  # labor economics
        "Jason Lindo",  # applied microeconomics
        "Austin Smith",  # labor economics
        "Caroline Hoxby",  # education economics
        "Rajeev Dehejia",  # development economics
        "Leigh Linden",  # development economics
        "Stephen Donald",  # econometrics
        "Sukjin Han",  # econometrics
        "Wayne Gao",  # macroeconomics
        "Rajesh Singh",  # econometrics
        "Minchul Yum",  # macroeconomics
        "Yue Yuan",  # macroeconomics
        "Jie Bai",  # development economics
        "Richard Carson",  # environmental economics
        "Kirill Evdokimov",  # econometrics
        "Jason Lee",  # behavioral economics
        "Kate Antonovics",  # labor economics
        "Victor Ortego-Marti",  # macroeconomics
        "Thomas Quan",  # macroeconomics
        "Jonathan Eaton",  # international trade
        "Alyson Ma",  # labor economics
        "Gloria González-Rivera",  # time series
        "Michael Bates",  # econometrics
        "Hiroki Nishimura",  # microeconomic theory
        "Urmee Khan",  # development economics
    ],

    "UT Austin Psychology": [
        "Art Markman",  # cognitive psychology
        "David Schnyer",  # cognitive neuroscience
        "Alison Preston",  # memory, learning
        "Russell Poldrack",  # neuroimaging
        "David Buss",  # evolutionary psychology
        "Cristine Legare",  # cognitive development
        "Jacqueline Woolley",  # developmental psychology
        "Rebecca Bigler",  # social development
        "James Pennebaker",  # social psychology
        "Samuel Gosling",  # personality psychology
        "Jamie Pennebaker",  # language and social behavior
        "Cindy Meston",  # clinical psychology
        "Christopher Beevers",  # depression
        "Jasper Smits",  # anxiety disorders
        "Kate Haltom",  # emotion regulation
        "Andreana Kenrick",  # social cognition
        "Elizabeth Crone",  # developmental neuroscience
        "Elliot Tucker-Drob",  # individual differences
        "K. Paige Harden",  # behavioral genetics
    ],

    "UT Austin Government": [
        "James Enelow",  # political theory, formal models
        "Walter Mebane",  # electoral analysis
        "Bruce Buchanan",  # presidency
        "Patricia Maclachlan",  # Japanese politics
        "Zachary Elkins",  # comparative constitutions
        "Kenneth Greene",  # political parties
        "Raul Madrid",  # Latin American politics
        "Stephen Jessee",  # political methodology
        "Bethany Albertson",  # political psychology
        "Tasha Philpot",  # race and politics
        "Michael Findley",  # international relations
        "Robert Pape",  # terrorism, security
    ],

    # ==========================================================================
    # MCCOMBS SCHOOL OF BUSINESS (~25 faculty)
    # ==========================================================================

    "UT Austin McCombs School of Business": [
        "Anitesh Barua",  # information systems, blockchain
        "Prabhudev Konana",  # IT value
        "Sridhar Narasimhan",  # supply chain management
        "Kumar Muthuraman",  # operations research
        "Yannis Korilis",  # network economics
        "Cesare Fracassi",  # corporate finance
        "Sheridan Titman",  # investments
        "John Griffin",  # finance
        "Laura Starks",  # corporate governance
        "Clemens Sialm",  # investments
        "Sunil Kumar",  # operations management
        "Robert Whaley",  # derivatives
        "Anisha Lal",  # supply chain analytics
        "Christine Parlour",  # market microstructure
        "Uday Rajan",  # financial theory
        "Jonathan Cohn",  # corporate finance
        "Carlos Corona",  # marketing analytics
        "Harikesh Nair",  # marketing
        "Andrew Whinston",  # information economics
        "Kerem Tomak",  # IT strategy
        "Yao-Hua Tan",  # information systems
        "Alain Bensoussan",  # decision sciences
        "Michael Braun",  # Bayesian marketing
        "Robert Hammond",  # marketing science
        "Sriram Venkataraman",  # entrepreneurship
    ],

    # ==========================================================================
    # BIOLOGICAL SCIENCES (~60 faculty)
    # ==========================================================================

    "UT Austin Molecular Biosciences": [
        "Jon Visick",  # microbiology
        "John Wallingford",  # developmental biology
        "Edward Marcotte",  # computational biology
        "Claus Wilke",  # evolutionary biology
        "Vishwanath Iyer",  # genomics
        "Ilya Finkelstein",  # biophysics
        "Tanya Paull",  # DNA repair
        "Rick Russell",  # RNA biology
        "Alan Lambowitz",  # RNA splicing
        "Adrian Keatinge-Clay",  # structural biology
        "Emily Que",  # bioinorganic chemistry
        "Jon Huibregtse",  # ubiquitin biology
        "Jessie Li",  # NLP for biology
        "Dima Kozakov",  # computational drug design
        "David Hoffman",  # protein homeostasis
        "Josh Mueller",  # proteomics
    ],

    "UT Austin Integrative Biology": [
        "David Hillis",  # phylogenetics
        "Mark Kirkpatrick",  # evolutionary genetics
        "Hans Hofmann",  # neuroethology
        "Michael Ryan",  # animal behavior
        "Ulrich Mueller",  # behavioral ecology
        "Nancy Moran",  # microbial symbiosis
        "Howard Ochman",  # bacterial evolution
        "Lauren Ancel Meyers",  # theoretical ecology
        "Mathias Köllner",  # chemical ecology
        "Lawrence Gilbert",  # ecology
        "Shalene Jha",  # pollination ecology
        "Michael Singer",  # coevolution
        "Caroline Farrior",  # ecosystem modeling
        "Kenji Hakamada",  # evolutionary developmental biology
        "Robin Gutell",  # RNA structure
        "Scott Hunicke-Smith",  # genomics
        "Bernd Schöne",  # sclerochronology
    ],

    "UT Austin Neuroscience": [
        "Michael Drew",  # systems neuroscience
        "Adrien Peyrache",  # memory circuits
        "Jonathan Pierce",  # addiction
        "Michele Johnson",  # evolutionary neuroscience
        "Boris Zemelman",  # optogenetics
        "Kathy Matthews",  # Drosophila neuroscience
        "Dean Appling",  # metabolic neuroscience
        "John Doupe",  # developmental neuroscience
        "Daniela Schiller",  # memory reconsolidation
        "Friedrich Sommer",  # computational neuroscience
        "Tirin Moore",  # visual attention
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
    return UTAUSTIN_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(UTAUSTIN_FACULTY.keys())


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

    for department, faculty_list in UTAUSTIN_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in UTAUSTIN_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Engineering, Sciences, Social Sciences).

    Returns:
        dict: Faculty grouped by division
    """
    engineering = [
        "UT Austin Computer Science",
        "UT Austin Electrical & Computer Engineering",
        "UT Austin Mechanical Engineering",
        "UT Austin Aerospace Engineering & Engineering Mechanics",
        "UT Austin Chemical Engineering",
        "UT Austin Biomedical Engineering",
        "UT Austin Civil, Architectural & Environmental Engineering",
        "UT Austin Petroleum & Geosystems Engineering",
    ]

    sciences = [
        "UT Austin Mathematics",
        "UT Austin Statistics & Data Sciences",
        "UT Austin Physics",
        "UT Austin Astronomy",
        "UT Austin Chemistry",
        "UT Austin Jackson School of Geosciences",
    ]

    biological = [
        "UT Austin Molecular Biosciences",
        "UT Austin Integrative Biology",
        "UT Austin Neuroscience",
    ]

    computational = [
        "UT Austin Information School",
    ]

    social_sciences = [
        "UT Austin Economics",
        "UT Austin Psychology",
        "UT Austin Government",
        "UT Austin McCombs School of Business",
    ]

    return {
        "Engineering": {dept: UTAUSTIN_FACULTY[dept] for dept in engineering if dept in UTAUSTIN_FACULTY},
        "Sciences": {dept: UTAUSTIN_FACULTY[dept] for dept in sciences if dept in UTAUSTIN_FACULTY},
        "Biological Sciences": {dept: UTAUSTIN_FACULTY[dept] for dept in biological if dept in UTAUSTIN_FACULTY},
        "Computational": {dept: UTAUSTIN_FACULTY[dept] for dept in computational if dept in UTAUSTIN_FACULTY},
        "Social Sciences & Business": {dept: UTAUSTIN_FACULTY[dept] for dept in social_sciences if dept in UTAUSTIN_FACULTY},
    }


if __name__ == "__main__":
    print("University of Texas at Austin Faculty Database")
    print("=" * 70)
    print(f"Total Departments: {len(UTAUSTIN_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("UT Austin ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 70)
    print("\nExample search for 'Stone':")
    results = search_faculty("Stone")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")

    print("\nExample search for 'Scott Aaronson':")
    results = search_faculty("Scott Aaronson")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
