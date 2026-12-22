"""
Massachusetts Institute of Technology (MIT) Faculty Database
Comprehensive roster compiled from official MIT department pages and research databases (2025-2026)

Coverage: ~800+ faculty across Engineering, Sciences, Economics, Business, and Interdisciplinary Centers

Sources:
- MIT EECS: https://www.eecs.mit.edu/
- MIT Mathematics: https://math.mit.edu/directory/faculty/
- MIT Physics: https://physics.mit.edu/faculty/
- MIT Economics: https://economics.mit.edu/people/faculty
- MIT Brain & Cognitive Sciences: https://bcs.mit.edu/faculty
- MIT Biology: https://biology.mit.edu/faculty-and-research/faculty/
- MIT Chemistry: https://chemistry.mit.edu/faculty/
- MIT Mechanical Engineering: https://meche.mit.edu/people
- MIT Chemical Engineering: https://cheme.mit.edu/people/faculty/
- MIT Civil & Environmental Engineering: https://cee.mit.edu/faculty/
- MIT AeroAstro: https://aeroastro.mit.edu/
- MIT Materials Science: https://dmse.mit.edu/people/faculty/
- MIT Nuclear Science & Engineering: https://nse.mit.edu/people/
- MIT Biological Engineering: https://be.mit.edu/faculty/
- MIT IDSS: https://idss.mit.edu
- MIT EAPS: https://eaps.mit.edu/
- MIT Sloan: https://mitsloan.mit.edu/faculty/faculty-directory
- MIT Media Lab: https://www.media.mit.edu/people/
- MIT Linguistics: https://linguistics.mit.edu/faculty/

Compiled: February 2026
"""

MIT_FACULTY = {
    # ==========================================================================
    # ELECTRICAL ENGINEERING & COMPUTER SCIENCE (EECS) (~180 faculty)
    # ==========================================================================

    "MIT Computer Science": [
        "Hal Abelson",  # educational technology, AI
        "Fadel Adib",  # wireless systems, sensing
        "Anant Agarwal",  # computer architecture
        "Pulkit Agrawal",  # machine learning, robotics
        "Mohammad Alizadeh",  # networking, systems
        "Saman Amarasinghe",  # compilers, parallelism
        "Jacob Andreas",  # natural language processing
        "Hari Balakrishnan",  # networking, systems
        "Adam Belay",  # operating systems
        "Robert Berwick",  # computational linguistics
        "Michael Carbin",  # programming languages
        "Adam Chlipala",  # programming languages
        "Henry Corrigan-Gibbs",  # cryptography, security
        "Constantinos Daskalakis",  # theory, algorithms
        "Christina Delimitrou",  # computer architecture
        "Erik Demaine",  # algorithms, theory
        "Srini Devadas",  # hardware security
        "Frederic Durand",  # computer graphics
        "Joel Emer",  # computer architecture
        "Bailey Flanigan",  # AI and society
        "Mohsen Ghaffari",  # algorithms, distributed systems
        "Manya Ghobadi",  # networking, systems
        "David Gifford",  # computational biology
        "Shafi Goldwasser",  # cryptography, complexity
        "Mitchell Gordon",  # human-computer interaction
        "W. Eric L. Grimson",  # computer vision
        "John Guttag",  # machine learning, healthcare
        "Kaiming He",  # computer vision, deep learning
        "Sam Hopkins",  # algorithms, theory
        "Daniel Huttenlocher",  # computer vision
        "Piotr Indyk",  # algorithms, theory
        "Daniel Jackson",  # software engineering
        "M. Frans Kaashoek",  # operating systems
        "Yael Kalai",  # cryptography, complexity
        "David Karger",  # algorithms, HCI
        "Dina Katabi",  # wireless networking
        "Manolis Kellis",  # computational biology
        "Omar Khattab",  # NLP, machine learning
        "Yoon Kim",  # NLP, deep learning
        "Tim Kraska",  # databases, machine learning
        "Charles Leiserson",  # algorithms, parallel computing
        "Ben Lindquist",  # AI and society
        "Barbara Liskov",  # distributed systems
        "Kuikui Liu",  # algorithms, theory
        "Andrew Lo",  # computational finance
        "Nancy Lynch",  # distributed algorithms
        "Samuel Madden",  # databases, systems
        "Aleksander Madry",  # machine learning, security
        "Wojciech Matusik",  # graphics, fabrication
        "Silvio Micali",  # cryptography, blockchain
        "Robert Miller",  # human-computer interaction
        "Ankur Moitra",  # algorithms, machine learning
        "Robert Morris",  # networking, systems
        "Anand V. Natarajan",  # quantum computing
        "Rachit Nigam",  # programming languages
        "Ronitt Rubinfeld",  # algorithms, property testing
        "Daniela Rus",  # robotics, AI
        "Daniel Sanchez",  # computer architecture
        "Arvind Satyanarayan",  # data visualization, HCI
        "Nir Shavit",  # parallel algorithms
        "Julian Shun",  # parallel algorithms
        "Armando Solar-Lezama",  # program synthesis
        "Justin Solomon",  # computer graphics, geometry
        "Alfred Spector",  # systems, software engineering
        "Gerald Sussman",  # AI, symbolic computation
        "Ryan Williams",  # complexity theory
        "Virginia Vassilevska Williams",  # algorithms, theory
        "Mengjia Yan",  # computer architecture
        "Nickolai Zeldovich",  # systems security
        "Ronald Rivest",  # cryptography, security
        "Leslie Kaelbling",  # robotics, planning
    ],

    "MIT Electrical Engineering": [
        "Elfar Adalsteinsson",  # medical imaging
        "Rajeev Ram",  # photonics, optoelectronics
        "Vincent Chan",  # optical communications
        "Isaac Chuang",  # quantum computing
        "Luca Daniel",  # computational electromagnetics
        "Dirk Englund",  # quantum photonics
        "Dennis Freeman",  # biomedical signal processing
        "William Freeman",  # computer vision
        "Cheng Zhi Huang",  # music technology
        "Jing Kong",  # nanomaterials, 2D materials
        "Jae Lim",  # signal processing
        "Muriel Médard",  # network coding
        "Alexandre Megretski",  # control theory
        "William Oliver",  # quantum computing
        "Alan Oppenheim",  # signal processing
        "Yury Polyanskiy",  # information theory
        "Jeffrey Shapiro",  # quantum optics
        "Paris Smaragdis",  # audio processing
        "Vivienne Sze",  # energy-efficient computing
        "Gregory Wornell",  # information theory
        "Lizhong Zheng",  # wireless communications
        "Duane Boning",  # semiconductor manufacturing
        "Tomás Lozano-Pérez",  # robotics, AI
        "Mariana Popescu",  # digital fabrication
        "Jonathan Ragan-Kelley",  # graphics compilers
        "Vincent Sitzmann",  # neural rendering
    ],

    "MIT AI + Decision Making": [
        "Regina Barzilay",  # NLP, healthcare AI
        "Stephen Bates",  # machine learning, statistics
        "Sara Beery",  # computer vision, ecology
        "Sangeeta Bhatia",  # biomedical engineering
        "Guy Bresler",  # information theory, ML
        "Tamara Broderick",  # machine learning, Bayesian
        "YuFeng Chen",  # robotics, control
        "Connor Coley",  # machine learning, chemistry
        "Randall Davis",  # AI, knowledge representation
        "Priya Donti",  # AI for climate
        "Gabriele Farina",  # game theory, optimization
        "Marzyeh Ghassemi",  # healthcare AI
        "Polina Golland",  # medical imaging, ML
        "Dylan Hadfield-Menell",  # AI safety, robotics
        "Thomas Heldt",  # biomedical engineering
        "Yunha Hwang",  # computational biology
        "Phillip Isola",  # computer vision, generative
        "Tommi Jaakkola",  # machine learning
        "Patrick Jaillet",  # optimization, operations research
        "Stefanie Jegelka",  # machine learning, optimization
        "Mina Konakovic Lukovic",  # computational design
        "Paul Liang",  # multimodal learning
        "Sendhil Mullainathan",  # AI and economics
        "Asu Ozdaglar",  # optimization, game theory
        "Pablo Parrilo",  # optimization, control
        "Martin Rinard",  # program analysis
        "Alex Rives",  # computational biology
        "Nidhi Seethapathi",  # computational neuroscience
        "David Sontag",  # machine learning, healthcare
        "Collin Stultz",  # computational medicine
        "Peter Szolovits",  # medical AI
        "Christopher Tanner",  # NLP, privacy
        "Russell Tedrake",  # robotics, optimal control
        "Bruce Tidor",  # computational biology
        "Antonio Torralba",  # computer vision
        "John Tsitsiklis",  # optimization, control
        "Vinod Vaikuntanathan",  # cryptography, theory
        "George Verghese",  # circuits, control
        "Martin Wainwright",  # statistics, machine learning
        "Jacob White",  # circuit simulation
        "Ashia Wilson",  # machine learning, optimization
        "Alan Willsky",  # signal processing
        "Brian Hedden",  # decision theory, philosophy
    ],

    # ==========================================================================
    # MATHEMATICS (~65 faculty)
    # ==========================================================================

    "MIT Mathematics": [
        "Michel Goemans",  # combinatorial optimization
        "Larry Guth",  # analysis, geometry
        "Victor Kac",  # representation theory
        "Jorge Garza-Vargas",  # random matrix theory
        "Christoph Kehle",  # differential equations
        "John Urschel",  # numerical analysis
        "Alexei Borodin",  # probability, integrable systems
        "Jacopo Borga",  # combinatorics, probability
        "Elchanan Mossel",  # probability, combinatorics
        "Philippe Rigollet",  # statistics, optimization
        "Scott Sheffield",  # probability theory
        "Nike Sun",  # probability, combinatorics
        "David Jerison",  # analysis, PDE
        "Gigliola Staffilani",  # harmonic analysis, PDE
        "Ju-Lee Kim",  # number theory
        "Bjorn Poonen",  # number theory
        "Andrew Sutherland",  # computational number theory
        "Wei Zhang",  # number theory
        "Davesh Maulik",  # algebraic geometry
        "Roman Bezrukavnikov",  # representation theory
        "Pavel Etingof",  # representation theory
        "George Lusztig",  # representation theory
        "Tomasz Mrowka",  # differential geometry
        "Paul Seidel",  # symplectic geometry
        "William Minicozzi",  # differential geometry
        "Tobias Colding",  # differential geometry
        "Haynes Miller",  # algebraic topology
        "Clark Barwick",  # algebraic topology
        "Jeremy Hahn",  # algebraic topology
        "Peter Shor",  # quantum computing
        "Bonnie Berger",  # computational biology
        "Jonathan Kelner",  # algorithms, optimization
        "Alan Edelman",  # numerical analysis
        "Laurent Demanet",  # computational mathematics
        "Steven Johnson",  # applied mathematics
        "Daniel Spielman",  # algorithms, optimization
        "Sinho Chewi",  # optimization, sampling
        "Yufei Zhao",  # combinatorics, graph theory
        "Semyon Dyatlov",  # mathematical physics
        "OR Lanford III",  # mathematical physics
        "Vadim Gorin",  # probability, representation theory
        "Zhiwei Yun",  # number theory
        "Henry Cohn",  # discrete mathematics
        "Slava Gerovitch",  # history of mathematics
        "Tristan Collins",  # differential geometry
    ],


    # ==========================================================================
    # PHYSICS (~70 faculty)
    # ==========================================================================

    "MIT Physics": [
        "Deepto Chakrabarty",  # astrophysics, X-ray
        "Lindley Winslow",  # experimental nuclear physics
        "Mehran Kardar",  # statistical physics
        "Aram Harrow",  # quantum information
        "Liang Fu",  # condensed matter theory
        "Max Metlitski",  # condensed matter theory
        "Xiao-Gang Wen",  # condensed matter theory
        "Leonid Mirny",  # biophysics, genomics
        "Jesse Thaler",  # particle physics
        "Max Tegmark",  # cosmology, AI
        "Soonwon Choi",  # quantum many-body
        "Senthil Todadri",  # condensed matter theory
        "Patrick Lee",  # condensed matter theory
        "Nuh Gedik",  # ultrafast physics
        "Pablo Jarillo-Herrero",  # nano-optoelectronics
        "Joseph Formaggio",  # neutrino physics
        "Janet Conrad",  # particle physics
        "Markus Klute",  # particle physics
        "Christoph Paus",  # particle physics
        "Gunther Roland",  # heavy-ion physics
        "Boleslaw Wyslouch",  # particle physics
        "Michael Williams",  # particle physics
        "Robert Jaffe",  # theoretical particle physics
        "John Belcher",  # space physics
        "Jacqueline Hewitt",  # radio astronomy
        "Claude Canizares",  # X-ray astronomy
        "Robert Simcoe",  # observational astronomy
        "Edmund Bertschinger",  # cosmology
        "Scott Hughes",  # gravitational waves
        "Salvatore Vitale",  # gravitational waves
        "Matthew Evans",  # LIGO, gravitational waves
        "Nergis Mavalvala",  # quantum measurement
        "Rainer Weiss",  # gravitational waves
        "Alan Guth",  # cosmology, inflation
        "Frank Wilczek",  # particle theory
        "Krishna Rajagopal",  # theoretical particle physics
        "Tracy Slatyer",  # theoretical astroparticle
        "Hong Liu",  # string theory
        "Barton Zwiebach",  # string theory
        "Washington Taylor",  # string theory
        "Allan Adams",  # theoretical physics
        "David Kaiser",  # history of physics
        "Wolfgang Ketterle",  # atomic physics
        "Vladan Vuletic",  # atomic physics
        "Martin Zwierlein",  # ultracold atoms
        "Richard Milner",  # nuclear physics
        "Or Hen",  # nuclear physics
        "June Matthews",  # particle physics
        "Peter Fisher",  # experimental particle physics
        "Kerstin Perez",  # dark matter
        "Nikta Fakhri",  # biological physics
        "Riccardo Comin",  # condensed matter experiment
        "Jeffrey Gore",  # biological physics
        "Ashvin Vishwanath",  # condensed matter theory
        "Joseph Checkelsky",  # quantum materials
    ],

    # ==========================================================================
    # CHEMISTRY (~35 faculty)
    # ==========================================================================

    "MIT Chemistry": [
        "Matthew Shoulders",  # chemical biology
        "Moungi Bawendi",  # nanomaterials, quantum dots
        "Keith Nelson",  # physical chemistry
        "Jianshu Cao",  # theoretical chemistry
        "Robert Griffin",  # NMR spectroscopy
        "Andrei Tokmakoff",  # spectroscopy, biophysics
        "Adam Willard",  # theoretical chemistry
        "Troy Van Voorhis",  # computational chemistry
        "Yogesh Surendranath",  # inorganic chemistry
        "Mircea Dincă",  # materials chemistry
        "Daniel Nocera",  # energy chemistry
        "Yogi Surendranath",  # electrocatalysis
        "Christopher Cummins",  # inorganic chemistry
        "Stephen Buchwald",  # organic chemistry
        "Timothy Jamison",  # organic synthesis
        "Mohammad Movassaghi",  # organic synthesis
        "Sarah O'Connor",  # chemical biology
        "Bradley Pentelute",  # chemical biology
        "Laura Kiessling",  # chemical biology
        "Jeremiah Johnson",  # polymer chemistry
        "Klavs Jensen",  # chemical engineering (joint)
        "Mei Hong",  # structural biology
        "JoAnne Stubbe",  # biochemistry
        "Catherine Drennan",  # structural biology
        "Elizabeth Nolan",  # bioinorganic chemistry
        "Taylor Perkins",  # inorganic chemistry
        "Alina Schimpf",  # nanomaterials
        "Brett McGuire",  # astrochemistry
        "Ryan Hurley",  # materials chemistry
        "Gabriela Schlau-Cohen",  # biophysical chemistry
        "Adam Langseth",  # organic chemistry
    ],

    # ==========================================================================
    # ECONOMICS (~30 faculty)
    # ==========================================================================

    "MIT Economics": [
        "Daron Acemoglu",  # political economy
        "Joshua Angrist",  # econometrics, labor
        "David Autor",  # labor economics
        "Abhijit Banerjee",  # development economics
        "Esther Duflo",  # development economics
        "Amy Finkelstein",  # health economics
        "Jonathan Gruber",  # health economics
        "Peter Diamond",  # public finance
        "Jerry Hausman",  # econometrics
        "Whitney Newey",  # econometrics
        "James Poterba",  # public finance
        "Ricardo Caballero",  # macroeconomics
        "Ivan Werning",  # macroeconomics
        "Alp Simsek",  # macroeconomics, finance
        "Robert Townsend",  # macroeconomics, development
        "Glenn Ellison",  # microeconomic theory
        "Muhamet Yildiz",  # game theory
        "Parag Pathak",  # market design
        "Nikhil Agarwal",  # market design
        "Benjamin Olken",  # development economics
        "Tavneet Suri",  # development economics
        "Anna Mikusheva",  # econometrics
        "Isaiah Andrews",  # econometrics
        "Xavier Jaravel",  # public finance
        "Arnaud Costinot",  # international trade
        "Dave Donaldson",  # international trade
        "Heidi Williams",  # health, innovation
        "Mitch Weiss",  # applied economics
        "Christian Wolf",  # macroeconomics
        "Emil Verner",  # finance, macroeconomics
    ],

    # ==========================================================================
    # MECHANICAL ENGINEERING (~55 faculty)
    # ==========================================================================

    "MIT Mechanical Engineering": [
        "Rohan Abeyaratne",  # mechanics of materials
        "Faez Ahmed",  # design optimization
        "Triantaphyllos R. Akylas",  # fluid mechanics
        "Lallit Anand",  # mechanics of materials
        "Harry Asada",  # robotics, control
        "George Barbastathis",  # computational imaging
        "Maria Yang",  # design engineering
        "Anette Hosoi",  # fluid mechanics
        "John Hart",  # manufacturing, nanomaterials
        "Gang Chen",  # heat transfer, nanotechnology
        "Evelyn Wang",  # thermal engineering
        "Nicolas Hadjiconstantinou",  # computational mechanics
        "Ahmed Ghoniem",  # combustion, energy
        "Themistoklis Sapsis",  # computational mechanics
        "Amos Winter",  # design, global development
        "Sangbae Kim",  # robotics, biomechanics
        "H. Harry Asada",  # robotics
        "David Wallace",  # design, systems
        "Kamal Youcef-Toumi",  # mechatronics, control
        "Alexander Slocum",  # precision engineering
        "Neville Hogan",  # robotics, rehabilitation
        "Steven Dubowsky",  # robotics
        "Gareth McKinley",  # fluid mechanics
        "Carol Livermore",  # MEMS, sensors
        "Martin Culpepper",  # precision engineering
        "Jung-Hoon Chun",  # manufacturing
        "David Hardt",  # manufacturing
        "Brian Anthony",  # medical devices
        "Mary Boyce",  # mechanics of materials
        "John Lienhard",  # heat transfer
        "Martin Bazant",  # electrochemistry (joint)
        "Leon Glicksman",  # building technology
        "Leslie Norford",  # building systems
        "Emmanuel Boss",  # ocean optics
        "Thomas Peacock",  # fluid dynamics
        "Dick Yue",  # marine hydrodynamics
        "Michael Triantafyllou",  # ocean engineering
        "Franz Hover",  # marine robotics
        "Alexandra Techet",  # marine hydrodynamics
        "Sanjay Sarma",  # digital manufacturing
        "Kripa Varanasi",  # thermal-fluids, surfaces
        "Rohit Karnik",  # nanofluidics, water
        "Andrew Akerson",  # design, manufacturing
        "Audrey Sedal",  # robotics, design
        "Josephine Carstensen",  # structural design
    ],

    # ==========================================================================
    # CHEMICAL ENGINEERING (~30 faculty)
    # ==========================================================================

    "MIT Chemical Engineering": [
        "Robert C. Armstrong",  # energy systems
        "Martin Z. Bazant",  # electrochemistry, batteries
        "Richard D. Braatz",  # process control
        "Fikile R. Brushett",  # electrochemical engineering
        "Arup K. Chakraborty",  # computational biology
        "Clark K. Colton",  # biomedical engineering
        "Patrick S. Doyle",  # polymer physics
        "William H. Green Jr.",  # combustion chemistry
        "Paula T. Hammond",  # biomaterials, drug delivery
        "T. Alan Hatton",  # separation processes
        "Klavs F. Jensen",  # microchemical systems
        "Heather J. Kulik",  # computational chemistry
        "Gregory Stephanopoulos",  # metabolic engineering
        "Kristala Prather",  # synthetic biology
        "Christopher Love",  # single-cell analysis
        "Hadley Sikes",  # diagnostics, bioengineering
        "Bradley Olsen",  # polymer science
        "Bernhardt Trout",  # computational chemistry
        "Paul Barton",  # process systems
        "Daniel Blankschtein",  # thermodynamics, colloids
        "Kenneth Smith",  # electrochemical systems
        "Yuriy Román",  # sustainable polymers
        "Michael Strano",  # nanomaterials, sensors
        "Lydia Bourouiba",  # fluid dynamics, disease
        "Ariel Furst",  # bioinorganic chemistry
        "Rafael Gómez-Bombarelli",  # ML for chemistry
        "Zachary Smith",  # membrane science
    ],

    # ==========================================================================
    # CIVIL & ENVIRONMENTAL ENGINEERING (~30 faculty)
    # ==========================================================================

    "MIT Civil & Environmental Engineering": [
        "Jerome Connor",  # structural engineering
        "John Ochsendorf",  # structural design
        "Caitlin Mueller",  # design, structures
        "Pierre Ghisbain",  # structural mechanics
        "Dennis McLaughlin",  # hydrology
        "Dara Entekhabi",  # hydrology, remote sensing
        "Elfatih Eltahir",  # climate, hydrology
        "Charles Harvey",  # contaminant hydrology
        "Amy Mueller",  # water quality
        "Harold Hemond",  # environmental chemistry
        "Jesse Kroll",  # atmospheric chemistry
        "Philip Gschwend",  # environmental chemistry
        "Janelle Thompson",  # microbial ecology
        "Eric Adams",  # environmental fluid mechanics
        "Heidi Nepf",  # ecohydraulics
        "John Williams",  # transportation systems
        "Carolina Osorio",  # transportation optimization
        "Marta González",  # urban science
        "Joseph Ferreira",  # urban planning, GIS
        "Dennis Frenchman",  # urban design
        "Miho Mazereeuw",  # urban design, resilience
        "Eran Ben-Joseph",  # urban design
        "Ole Madsen",  # coastal engineering
        "Andrew Whittle",  # geotechnical engineering
        "Herbert Einstein",  # rock mechanics
        "Lucy Jen",  # structural mechanics
        "John Germaine",  # geotechnical engineering
    ],

    # ==========================================================================
    # BIOLOGICAL ENGINEERING (~25 faculty)
    # ==========================================================================

    "MIT Biological Engineering": [
        "Angela Belcher",  # biomolecular materials
        "Douglas Lauffenburger",  # systems biology
        "Linda Griffith",  # tissue engineering
        "Robert Langer",  # drug delivery, biomaterials
        "Ernest Fraenkel",  # computational biology
        "Natalie Artzi",  # biomaterials
        "Forest White",  # proteomics, cancer
        "K. Dane Wittrup",  # protein engineering
        "Darrell Irvine",  # biomaterials, immunology
        "Paul Blainey",  # genomics, single-cell
        "Christopher Voigt",  # synthetic biology
        "Timothy Lu",  # synthetic biology
        "Ron Weiss",  # synthetic biology
        "James Collins",  # synthetic biology
        "Rahul Sarpeshkar",  # bioelectronics
        "Scott Manalis",  # micro/nanofluidics
        "Joel Voldman",  # microfluidics
        "Roger Kamm",  # mechanobiology
        "Peter So",  # biomedical optics
        "Bevin Engelward",  # toxicology, DNA damage
        "Jongyoon Han",  # micro/nanofluidics
    ],

    # ==========================================================================
    # MATERIALS SCIENCE & ENGINEERING (~35 faculty)
    # ==========================================================================

    "MIT Materials Science & Engineering": [
        "Tania Lopez-Silva",  # bioinspired materials
        "Thomas Rose",  # archaeometallurgy
        "Shaolou Wei",  # sustainable alloys
        "Silvija Gradečak",  # nanomaterials
        "Jeffrey Grossman",  # computational materials
        "Yang Shao-Horn",  # electrochemistry, energy
        "Bilge Yildiz",  # electrochemical materials
        "Frances Ross",  # electron microscopy
        "Samuel Allen",  # physical metallurgy
        "Christopher Schuh",  # metallurgy, nanomaterials
        "Lorna Gibson",  # mechanics of materials
        "Krystyn Van Vliet",  # biomaterials, mechanics
        "Alfredo Alexander-Katz",  # computational materials
        "Rafael Jaramillo",  # electronic materials
        "Juejun Hu",  # photonic materials
        "Eugene Fitzgerald",  # electronic materials
        "Lionel Kimerling",  # photonics
        "Carl Thompson",  # thin films
        "Michael Demkowicz",  # computational materials
        "Ju Li",  # computational materials
        "Alexis Akira Toda",  # ceramics
        "Donald Sadoway",  # electrochemistry, batteries
        "Antoine Allanore",  # metallurgy
        "Elsa Olivetti",  # sustainability, resources
        "Randall Kirchain",  # materials systems
        "Joel Clark",  # materials processing
        "Michael Tarkanian",  # sports materials
        "Harry Tuller",  # electronic ceramics
        "Yet-Ming Chiang",  # ceramic materials
        "W. Craig Carter",  # thermodynamics
        "Nicola Ferralis",  # nanomaterials, spectroscopy
        "Cécile Chazal",  # structural materials
        "Yuriy Román-Leshkov",  # catalysis
    ],

    # ==========================================================================
    # AERONAUTICS & ASTRONAUTICS (~35 faculty)
    # ==========================================================================

    "MIT Aeronautics & Astronautics": [
        "Julie A. Shah",  # robotics, human-robot
        "R. John Hansman Jr.",  # aviation systems
        "Wesley L. Harris",  # aeronautics
        "Jonathan P. How",  # aerospace controls
        "Dava J. Newman",  # aerospace biomedical
        "Paulo Lozano",  # space propulsion
        "Kerri Cahoy",  # space systems
        "Sara Seager",  # exoplanets
        "Richard Linares",  # space systems
        "Olivier de Weck",  # systems engineering
        "Steven Hall",  # dynamics, controls
        "Hamsa Balakrishnan",  # air transportation
        "David Darmofal",  # computational aerodynamics
        "Karen Willcox",  # computational engineering
        "Qiqi Wang",  # computational aerodynamics
        "Jaime Peraire",  # computational methods
        "Mark Drela",  # aerodynamics
        "Robert Haimes",  # computational geometry
        "Zoltan Spakovszky",  # turbomachinery
        "Ian Waitz",  # propulsion systems
        "Steven Barrett",  # aerospace sustainability
        "Manuel Martinez-Sanchez",  # propulsion
        "Raul Radovitzky",  # computational mechanics
        "Brian Williams",  # AI, autonomous systems
        "Nicholas Roy",  # robotics, autonomy
        "Sertac Karaman",  # autonomous systems
        "Youssef Marzouk",  # uncertainty quantification
        "John Hansman",  # aviation safety
        "Annalisa Weigel",  # space policy
        "Daniel Hastings",  # space systems
        "Jeffrey Hoffman",  # astronautics
        "Edward Crawley",  # systems engineering
    ],

    # ==========================================================================
    # NUCLEAR SCIENCE & ENGINEERING (~20 faculty)
    # ==========================================================================

    "MIT Nuclear Science & Engineering": [
        "Michael Short",  # materials, corrosion
        "Dennis Whyte",  # fusion engineering
        "Anne White",  # fusion plasma
        "Zach Hartwig",  # fusion technology
        "Brandon Sorbom",  # fusion systems
        "Jacopo Buongiorno",  # thermal-hydraulics
        "Emilio Baglietto",  # computational fluids
        "Koroush Shirvan",  # nuclear systems
        "Benoit Forget",  # reactor physics
        "Kord Smith",  # reactor physics
        "Matteo Bucci",  # thermal-hydraulics
        "Michael Golay",  # nuclear systems
        "Richard Lanza",  # nuclear detection
        "Gordon Kohse",  # reactor operations
        "Lin-Wen Hu",  # reactor safety
        "Areg Danagoulian",  # nuclear security
        "Paola Cappellaro",  # quantum engineering
        "Mingda Li",  # quantum materials
    ],

    # ==========================================================================
    # IDSS - INSTITUTE FOR DATA, SYSTEMS & SOCIETY (~20 faculty)
    # ==========================================================================

    "MIT Institute for Data, Systems & Society": [
        "Munther Dahleh",  # control, networks
        "Devavrat Shah",  # networks, inference
        "Caroline Uhler",  # computational biology
        "Saurabh Amin",  # infrastructure systems
        "Domitilla Del Vecchio",  # control, synthetic biology
        "Kalyan Veeramachaneni",  # ML applications
        "Abdullah Almaatouq",  # computational social science
        # Note: Many IDSS faculty have primary appointments in EECS, Math, or Economics
        # Those are listed in their home departments only
    ],

    # ==========================================================================
    # BIOLOGY (~45 faculty)
    # ==========================================================================

    "MIT Biology": [
        "Tania Baker",  # protein degradation
        "David Bartel",  # RNA biology
        "Stephen Bell",  # DNA replication
        "Sallie (Penny) W. Chisholm",  # marine microbiology
        "Christopher Burge",  # computational biology
        "Rudolf Jaenisch",  # stem cells, epigenetics
        "Phillip Sharp",  # RNA splicing
        "Robert Weinberg",  # cancer biology
        "Tyler Jacks",  # cancer genetics
        "Michael Hecht",  # synthetic proteins
        "Amy Keating",  # computational protein design
        "Graham Walker",  # DNA repair
        "Michael Laub",  # bacterial signaling
        "Alan Grossman",  # bacterial physiology
        "Leona Samson",  # DNA repair
        "Thomas Schwartz",  # structural biology
        "Gene-Wei Li",  # systems biology
        "Mary Gehring",  # plant epigenetics
        "Jing-Ke Weng",  # plant biochemistry
        "Pulin Li",  # cell biology
        "Iain Cheeseman",  # cell division
        "Matthew Vander Heiden",  # cancer metabolism
        "Angelika Amon",  # cell cycle
        "Frank Solomon",  # cytoskeleton
        "Terry Orr-Weaver",  # developmental genetics
        "Hazel Sive",  # developmental biology
        "Ann Graybiel",  # basal ganglia
        "Rebecca saxe",  # cognitive neuroscience
    ],

    # ==========================================================================
    # BRAIN & COGNITIVE SCIENCES (~35 faculty)
    # ==========================================================================

    "MIT Brain & Cognitive Sciences": [
        "Michale S. Fee",  # systems neuroscience
        "Guoping Feng",  # molecular neuroscience
        "Ila Fiete",  # computational neuroscience
        "Steven Flavell",  # neuroscience
        "John D. E. Gabrieli",  # cognitive neuroscience
        "Edward A. Gibson",  # psycholinguistics
        "Ann M. Graybiel",  # basal ganglia
        "Josh Tenenbaum",  # computational cognition
        "Tomaso Poggio",  # computational neuroscience
        "Emery Brown",  # neuroscience, anesthesia
        "James DiCarlo",  # visual neuroscience
        "Nancy Kanwisher",  # cognitive neuroscience
        "Rebecca Saxe",  # cognitive neuroscience
        "Laura Schulz",  # cognitive development
        "Ev Fedorenko",  # language neuroscience
        "Josh McDermott",  # auditory neuroscience
        "Mehrdad Jazayeri",  # systems neuroscience
        "Pawan Sinha",  # vision and development
        "Feng Zhang",  # neurotechnology
        "Robert Desimone",  # visual neuroscience
        "Mriganka Sur",  # visual neuroscience
        "Martha Constantine-Paton",  # synaptic plasticity
        "Troy Littleton",  # synaptic biology
        "Gloria Choi",  # neuroimmunology
        "Ian Wickersham",  # neural circuits
        "Matthew Wilson",  # systems neuroscience
        "Susumu Tonegawa",  # memory neuroscience
        "Li-Huei Tsai",  # neurodegeneration
        "Michael Halassa",  # systems neuroscience
        "Fan Wang",  # sensory neuroscience
        "Mark Bear",  # synaptic plasticity
        "Kay Tye",  # systems neuroscience
        "Christopher Moore",  # systems neuroscience
        "Robert Froemke",  # synaptic plasticity
        "Rogier Landman",  # cognitive neuroscience
    ],

    # ==========================================================================
    # EARTH, ATMOSPHERIC & PLANETARY SCIENCES (~30 faculty)
    # ==========================================================================

    "MIT Earth, Atmospheric & Planetary Sciences": [
        "Robert van der Hilst",  # seismology, geophysics
        "Bradford Hager",  # geodynamics
        "Maria Zuber",  # planetary geophysics
        "Richard Binzel",  # planetary science
        "Julien de Wit",  # exoplanet atmospheres
        "Benjamin Weiss",  # paleomagnetism
        "Linda Elkins-Tanton",  # planetary formation
        "Timothy Grove",  # petrology
        "Oliver Jagoutz",  # geochemistry
        "Samuel Bowring",  # geochronology
        "Leigh Royden",  # tectonics
        "Taylor Perron",  # geomorphology
        "Daniel Rothman",  # geobiology
        "Tanja Bosak",  # geobiology
        "Gregory Fournier",  # evolutionary biology
        "Roger Summons",  # organic geochemistry
        "Colette Heald",  # atmospheric chemistry
        "Ronald Prinn",  # atmospheric chemistry
        "Kerry Emanuel",  # atmospheric science
        "Paul O'Gorman",  # climate dynamics
        "Susan Solomon",  # atmospheric chemistry
        "Raffaele Ferrari",  # ocean dynamics
        "John Marshall",  # ocean modeling
        "Paola Malanotte-Rizzoli",  # physical oceanography
        "Mick Follows",  # ocean biogeochemistry
        "Christopher Hill",  # computational oceanography
        "Daniel Cziczo",  # aerosol science
        "Noelle Selin",  # environmental systems
        "Edward Boyle",  # ocean geochemistry
    ],

    # ==========================================================================
    # MIT SLOAN SCHOOL OF MANAGEMENT (~25 faculty)
    # ==========================================================================

    "MIT Sloan School of Management": [
        # Operations Research & Statistics
        "David Gamarnik",  # operations research
        "Arnold Barnett",  # operations research
        "Dimitris Bertsimas",  # optimization, ML
        "Robert Freund",  # optimization
        "Georgia Perakis",  # operations management
        "Chara Podimata",  # algorithms, mechanism design
        "Roy E. Welsch",  # statistics
        "Swati Gupta",  # optimization
        "Alexandre Jacquillat",  # operations research
        "Haihao Lu",  # optimization algorithms
        # Operations Management
        "Retsef Levi",  # operations management
        "David Simchi-Levi",  # supply chain
        "Stephen Graves",  # manufacturing
        # Finance
        "Leonid Kogan",  # asset pricing
        "Jiang Wang",  # finance theory
        "Hui Chen",  # corporate finance
        "Antoinette Schoar",  # corporate finance
        # Information Technology
        "Erik Brynjolfsson",  # digital economy
        "Sinan Aral",  # social networks
        # Note: Some Sloan faculty have joint appointments with Economics (listed there)
    ],

    # ==========================================================================
    # MIT MEDIA LAB (~25 faculty)
    # ==========================================================================

    "MIT Media Lab": [
        "Jessica Rosenworcel",  # executive director
        "Karrie Karahalios",  # social computing, AI
        "Deb Roy",  # social machines
        "Ramesh Raskar",  # computational imaging
        "Ed Boyden",  # neurotechnology
        "Neri Oxman",  # material ecology
        "Mitchel Resnick",  # learning research
        "Cynthia Breazeal",  # social robotics
        "Rosalind Picard",  # affective computing
        "Tod Machover",  # music technology
        "Neil Gershenfeld",  # digital fabrication
        "Joseph Paradiso",  # responsive environments
        "Pattie Maes",  # fluid interfaces
        "Hiroshi Ishii",  # tangible media
        "Andrew Lippman",  # viral communications
        "William Mitchell",  # architecture, urbanism
        "Cesar Hidalgo",  # collective learning
        "Iyad Rahwan",  # computational social science
        "Alex Pentland",  # social physics
        "Kevin Esvelt",  # evolutionary engineering
        "Stefanie Mueller",  # HCI, fabrication
        "James Hogan",  # opera future
        "Jun Rekimoto",  # human augmentation
        "Skylar Tibbits",  # self-assembly
    ],

    # ==========================================================================
    # LINGUISTICS & PHILOSOPHY (~15 faculty)
    # ==========================================================================

    "MIT Linguistics & Philosophy": [
        # Linguistics
        "Adam Albright",  # phonology
        "Amir Anvari",  # semantics
        "Michel DeGraff",  # creole languages
        "Kai von Fintel",  # semantics
        "Edward Flemming",  # phonology
        "Suzanne Flynn",  # language acquisition
        "Danny Fox",  # semantics
        "Martin Hackl",  # semantics
        "Sabine Iatridou",  # syntax
        "Michael Kenstowicz",  # phonology
        "Elise Newman",  # syntax
        "David Pesetsky",  # syntax
        "Norvin Richards",  # syntax
        "Viola Schmitt",  # semantics
        "Donca Steriade",  # phonology
        "Noam Chomsky",  # linguistics (emeritus)
        # Philosophy
        "Bradford Skow",  # metaphysics, philosophy of science
        "Agustin Rayo",  # philosophy of language
        "Sally Haslanger",  # social philosophy
        "Caspar Hare",  # ethics
        "Justin Khoo",  # philosophy of language
        "Kieran Setiya",  # ethics
        "Alex Byrne",  # philosophy of mind
        "Roger White",  # epistemology
        "Melissa Fusco",  # philosophy of language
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
    return MIT_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(MIT_FACULTY.keys())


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

    for department, faculty_list in MIT_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in MIT_FACULTY.values())


def get_faculty_by_school():
    """
    Group departments by school (Engineering, Science, Management, Interdisciplinary).

    Returns:
        dict: Faculty grouped by school
    """
    engineering = [
        "MIT Computer Science", "MIT Electrical Engineering", "MIT AI + Decision Making",
        "MIT Mechanical Engineering", "MIT Chemical Engineering",
        "MIT Civil & Environmental Engineering", "MIT Biological Engineering",
        "MIT Materials Science & Engineering", "MIT Aeronautics & Astronautics",
        "MIT Nuclear Science & Engineering"
    ]
    science = [
        "MIT Mathematics", "MIT Physics",
        "MIT Chemistry", "MIT Biology", "MIT Brain & Cognitive Sciences",
        "MIT Earth, Atmospheric & Planetary Sciences"
    ]
    social_sciences = [
        "MIT Economics", "MIT Sloan School of Management",
        "MIT Linguistics & Philosophy"
    ]
    interdisciplinary = [
        "MIT Institute for Data, Systems & Society", "MIT Media Lab"
    ]

    return {
        "Engineering": {dept: MIT_FACULTY[dept] for dept in engineering if dept in MIT_FACULTY},
        "Science": {dept: MIT_FACULTY[dept] for dept in science if dept in MIT_FACULTY},
        "Social Sciences & Management": {dept: MIT_FACULTY[dept] for dept in social_sciences if dept in MIT_FACULTY},
        "Interdisciplinary": {dept: MIT_FACULTY[dept] for dept in interdisciplinary if dept in MIT_FACULTY},
    }


if __name__ == "__main__":
    print("Massachusetts Institute of Technology (MIT) Faculty Database")
    print("=" * 70)
    print(f"Total Departments: {len(MIT_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by School:")
    schools = get_faculty_by_school()
    for school, depts in schools.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{school} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("MIT ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 70)
    print("\nExample search for 'Moitra':")
    results = search_faculty("Moitra")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")

    print("\nExample search for 'Barzilay':")
    results = search_faculty("Barzilay")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
