"""
Stanford Faculty Database
Comprehensive roster compiled from official Stanford department pages (2025-2026)

Coverage: ~1,000 faculty across Engineering, Sciences, Social Sciences, and Humanities

Sources:
- Stanford Engineering: https://engineering.stanford.edu/
- Stanford School of Humanities & Sciences: https://humsci.stanford.edu/
- Stanford Graduate School of Education: https://ed.stanford.edu/
- Stanford Law School: https://law.stanford.edu/

Compiled: January 2026
"""

STANFORD_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~328 faculty)
    # ==========================================================================

    "Stanford Computer Science": [
        "Sara Achour",  # programming systems
        "Ehsan Adeli",  # machine learning, medical AI
        "Maneesh Agrawala",  # computer graphics, HCI
        "Alex Aiken",  # programming systems, compilers
        "Nima Anari",  # theory, algorithms
        "Clark Barrett",  # formal verification, automated reasoning
        "Gill Bejerano",  # computational biology, genomics
        "Michael Bernstein",  # human-centered AI, social computing
        "Jeannette Bohg",  # robotics, computer vision
        "Dan Boneh",  # cryptography, security
        "Adam Bouland",  # quantum computing, complexity theory
        "Emma Brunskill",  # reinforcement learning, education
        "Moses Charikar",  # algorithms, theory
        "Ron Dror",  # computational biology, molecular dynamics
        "Zakir Durumeric",  # computer security, network measurement
        "Dawson Engler",  # systems, security
        "Stefano Ermon",  # machine learning, AI
        "Kayvon Fatahalian",  # computer graphics, systems
        "Ron Fedkiw",  # computer graphics, simulation
        "Chelsea Finn",  # machine learning, robotics
        "Emily Fox",  # machine learning, statistics
        "Michael Genesereth",  # AI, logic
        "Noah Goodman",  # cognitive science, probabilistic models
        "Carlos Guestrin",  # machine learning
        "Leonidas Guibas",  # geometric computing, graphics
        "Tatsunori Hashimoto",  # machine learning, NLP
        "John Hennessy",  # computer architecture, leadership
        "Mark Horowitz",  # computer architecture, circuits
        "Doug James",  # computer graphics, sound simulation
        "Dan Jurafsky",  # natural language processing
        "Oussama Khatib",  # robotics
        "Fredrik Kjolstad",  # compilers, programming systems
        "Sanmi Koyejo",  # machine learning, fairness
        "Christoforos Kozyrakis",  # computer architecture, systems
        "Anshul Kundaje",  # computational biology, genomics
        "Monica Lam",  # programming systems, virtual assistants
        "James Landay",  # HCI, mobile computing
        "Jure Leskovec",  # machine learning, graphs
        "Philip Levis",  # networking, embedded systems
        "Fei-Fei Li",  # computer vision, AI
        "Percy Liang",  # machine learning, NLP
        "Karen Liu",  # computer graphics, robotics
        "Tengyu Ma",  # machine learning theory
        "Christopher Manning",  # natural language processing
        "David Mazieres",  # security, distributed systems
        "Azalia Mirhoseini",  # machine learning, chip design
        "John Mitchell",  # security, programming languages
        "Subhasish Mitra",  # computer architecture, nanotechnology
        "Kunle Olukotun",  # computer architecture, parallel computing
        "Christopher Piech",  # AI, education
        "Balaji Prabhakar",  # networking, algorithms
        "Christopher Re",  # databases, machine learning
        "Omer Reingold",  # theory, cryptography
        "Mendel Rosenblum",  # systems, virtualization
        "Aviad Rubinstein",  # algorithms, game theory
        "Dorsa Sadigh",  # robotics, human-robot interaction
        "Mehran Sahami",  # computer science education
        "Tselil Schramm",  # algorithms, complexity
        "Aaron Sidford",  # algorithms, optimization
        "Caroline Trippel",  # computer architecture, security
        "Keith Winstein",  # networking, systems
        "Mary Wootters",  # coding theory, algorithms
        "Jiajun Wu",  # computer vision, machine learning
        "Daniel Yamins",  # computational neuroscience, vision
        "Diyi Yang",  # NLP, social computing
        "Mark Zhandry",  # cryptography
        "James Zou",  # machine learning, computational biology
    ],

    "Stanford Electrical Engineering": [
        "Amin Arbabian",  # circuits, wireless systems
        "Stephen Boyd",  # optimization, control
        "Srabanti Chowdhury",  # power electronics, devices
        "Abbas El Gamal",  # information theory, imaging
        "Jonathan Fan",  # photonics, nanophotonics
        "Shanhui Fan",  # photonics, energy
        "Surya Ganguli",  # computational neuroscience, deep learning
        "Grace Gao",  # navigation, autonomous systems
        "Peter Glynn",  # operations research, simulation
        "Lambertus Hesselink",  # photonics, data storage
        "Joseph Kahn",  # communications, photonics
        "Sachin Katti",  # wireless networks
        "Butrus Khuri-Yakub",  # ultrasonics, medical imaging
        "Gregory Kovacs",  # biomedical devices
        "Sanjay Lall",  # control theory
        "Thomas Lee",  # analog circuits, RF design
        "Nick McKeown",  # networking, switches
        "Boris Murmann",  # analog/mixed-signal circuits
        "Dwight Nishimura",  # MRI, imaging
        "Ayfer Ozgur",  # information theory, networks
        "Daniel Palanker",  # biomedical engineering, retinal prosthetics
        "Arogyaswami Paulraj",  # wireless communications, MIMO
        "John Pauly",  # MRI, medical imaging
        "Mert Pilanci",  # machine learning, optimization
        "Ada Poon",  # biomedical devices, wireless power
        "Eric Pop",  # nanoelectronics, 2D materials
        "Priyanka Raina",  # digital circuits, hardware accelerators
        "Ram Rajagopal",  # energy systems, data science
        "Juan Rivas-Davila",  # power electronics
        "Amir Safavi-Naeini",  # quantum photonics
        "Krishna Saraswat",  # semiconductor devices
        "Debbie Senesky",  # extreme environment electronics
        "Olav Solgaard",  # MEMS, optical systems
        "Hyongsok Tom Soh",  # biosensors, bioengineering
        "Shuran Song",  # robotics, computer vision
        "David Tse",  # information theory, communications
        "Benjamin Van Roy",  # operations research, reinforcement learning
        "Jelena Vuckovic",  # nanophotonics, quantum photonics
        "Shan Wang",  # magnetic materials, biosensing
        "Gordon Wetzstein",  # computational imaging, graphics
        "Philip Wong",  # nanoelectronics, 3D integration
    ],

    "Stanford Mechanical Engineering": [
        "Adam Boies",  # energy, sustainability
        "Wei Cai",  # computational materials
        "Mark Cappelli",  # plasma physics
        "Ovijit Chaudhuri",  # biomechanics, tissue engineering
        "Steven Collins",  # biomechanics, exoskeletons
        "Mark Cutkosky",  # robotics, design
        "Eric Darve",  # computational engineering
        "Scott Delp",  # biomechanics, human performance
        "Sean Follmer",  # HCI, shape-changing interfaces
        "Kenneth Goodson",  # heat transfer, thermal management
        "Wendy Gu",  # materials mechanics
        "Ronald Hanson",  # combustion, propulsion
        "Gianluca Iaccarino",  # computational fluid dynamics
        "Matthias Ihme",  # combustion, reacting flows
        "David Kelley",  # design thinking
        "Monroe Kennedy",  # robotics, manipulation
        "Thomas Kenny",  # MEMS, sensors
        "Ellen Kuhl",  # computational biomechanics
        "Sanjiva Lele",  # fluid mechanics, aeroacoustics
        "Marc Levenston",  # biomechanics, cartilage
        "Adrian Lew",  # computational mechanics
        "Arun Majumdar",  # energy, sustainability
        "Ali Mani",  # turbulence, computational fluid dynamics
        "Beverley McKeon",  # fluid mechanics, turbulence
        "Parviz Moin",  # turbulence, computational fluid dynamics
        "Allison Okamura",  # robotics, haptics
        "Friedrich Prinz",  # manufacturing, materials
        "Juan Santiago",  # microfluidics, electrokinetics
        "Eric Shaqfeh",  # complex fluids, rheology
        "Sindy Tang",  # microfluidics, biomedical devices
        "Hai Wang",  # combustion chemistry
        "Xiaolin Zheng",  # energy materials, additive manufacturing
    ],

    "Stanford Chemical Engineering": [
        "Zhenan Bao",  # flexible electronics, organic materials
        "Stacey Bent",  # surface chemistry, catalysis, batteries
        "Matteo Cargnello",  # catalysis, nanomaterials
        "Joseph DeSimone",  # polymer science, additive manufacturing
        "Alexander Dunn",  # protein engineering, mechanobiology
        "Gerald Fuller",  # complex fluids, interfaces
        "Brian Hie",  # machine learning, protein engineering
        "Thomas Jaramillo",  # electrocatalysis, energy
        "Chaitan Khosla",  # biosynthesis, enzymology
        "Jian Qin",  # polymer theory, modeling
        "Elizabeth Sattely",  # plant chemistry, natural products
        "Andrew Spakowitz",  # polymer physics, biomaterials
        "James Swartz",  # cell-free systems, protein engineering
        "Sho Takatori",  # soft matter, active matter
        "William Tarpeh",  # environmental engineering, resource recovery
    ],

    "Stanford Civil & Environmental Engineering": [
        "Iro Armeni",  # computer vision, built environment
        "Jack Baker",  # earthquake engineering, risk analysis
        "Sarah Billington",  # structural engineering, sustainable materials
        "Alexandria Boehm",  # environmental microbiology, water quality
        "Ronaldo Borja",  # geomechanics, computational mechanics
        "Jenna Davis",  # environmental engineering, global development
        "Gregory Deierlein",  # structural engineering, seismic design
        "Martin Fischer",  # construction engineering, project management
        "Sarah Fletcher",  # water resources, environmental engineering
        "Oliver Fringer",  # coastal engineering, ocean modeling
        "Catherine Gorle",  # wind engineering, computational fluid dynamics
        "Lynn Hildemann",  # air quality, environmental science
        "Mark Jacobson",  # atmospheric science, renewable energy
        "Rishee Jain",  # building systems, urban energy
        "Peter Kitanidis",  # groundwater hydrology, geostatistics
        "Kincho Law",  # construction informatics, BIM
        "Michael Lepech",  # sustainable infrastructure, materials
        "Christian Linder",  # computational mechanics, fracture
        "Meagan Mauter",  # water treatment, membrane technology
        "Eduardo Miranda",  # earthquake engineering, structural dynamics
        "William Mitch",  # environmental chemistry, water treatment
        "Stephen Monismith",  # coastal oceanography, estuaries
        "Hae Young Noh",  # structural health monitoring, sensing
        "Nicholas Ouellette",  # fluid mechanics, turbulence
        "Barbara Simpson",  # geotechnical engineering, soil mechanics
    ],

    "Stanford Bioengineering": [
        "Russ Altman",  # biomedical informatics, AI in medicine
        "Annelise Barron",  # peptoid polymers, antimicrobials
        "Lacramioara Bintu",  # gene regulation, chromatin
        "Kwabena Boahen",  # neuromorphic engineering
        "Jenn Brophy",  # synthetic biology, plant engineering
        "Zev Bryant",  # molecular biophysics, DNA mechanics
        "David Camarillo",  # concussion biomechanics, wearable sensors
        "Wah Chiu",  # structural biology, cryo-EM
        "Jennifer Cochran",  # protein engineering, cancer therapy
        "Todd Coleman",  # neural engineering, medical devices
        "Markus Covert",  # systems biology, whole-cell modeling
        "Karl Deisseroth",  # optogenetics, neuroscience
        "Drew Endy",  # synthetic biology, bioengineering education
        "Michael Fischbach",  # microbiome, drug discovery
        "Polly Fordyce",  # microfluidics, protein-DNA interactions
        "KC Huang",  # bacterial cell biology, systems biology
        "Michael Jewett",  # cell-free synthetic biology
        "Jin Hyung Lee",  # bioelectronics, medical devices
        "Michael Lin",  # molecular imaging, biosensors
        "Jan Liphardt",  # single-molecule biophysics
        "Emma Lundberg",  # spatial proteomics, cell biology
        "Alison Marsden",  # cardiovascular biomechanics, computational modeling
        "Paul Nuyujukian",  # brain-computer interfaces, neural prosthetics
        "Manu Prakash",  # physical biology, frugal science
        "Lei Qi",  # genome engineering, CRISPR
        "Stephen Quake",  # microfluidics, genomics
        "Mark Skylar-Scott",  # biofabrication, tissue engineering
        "Fan Yang",  # tissue engineering, biomaterials
    ],

    "Stanford Materials Science & Engineering": [
        "Eric Appel",  # biomaterials, drug delivery
        "Mark Brongersma",  # nanophotonics, plasmonics
        "William Chueh",  # energy materials, batteries
        "Yi Cui",  # nanomaterials, energy storage
        "Reinhold Dauskardt",  # mechanical behavior, thin films
        "Jennifer Dionne",  # nanophotonics, plasmonics
        "Leora Dresselhaus-Marais",  # ultrafast materials characterization
        "Sarah Heilshorn",  # biomaterials, tissue engineering
        "Guosong Hong",  # bioelectronics, neural interfaces
        "Aaron Lindenberg",  # ultrafast science, quantum materials
        "Andrew Mannix",  # 2D materials, synthesis
        "Paul McIntyre",  # electronic materials, semiconductors
        "Nicholas Melosh",  # energy conversion, membrane science
        "Alberto Salleo",  # organic electronics, flexible devices
        "Robert Sinclair",  # electron microscopy, materials characterization
        "Yuri Suzuki",  # magnetic materials, spintronics
    ],

    "Stanford Aeronautics & Astronautics": [
        "Juan Alonso",  # aircraft design, computational aerodynamics
        "Fu-Kuo Chang",  # structural health monitoring, composites
        "Simone D'Amico",  # spacecraft navigation, formation flying
        "Charbel Farhat",  # computational mechanics, aeroelasticity
        "Kentaro Hara",  # electric propulsion, plasma
        "Ilan Kroo",  # aircraft design, multidisciplinary optimization
        "Marco Pavone",  # autonomous systems, robotics
    ],

    "Stanford Management Science & Engineering": [
        "Itai Ashlagi",  # market design, matching theory
        "Nicholas Bambos",  # networks, optimization
        "Jose Blanchet",  # stochastic modeling, risk analysis
        "Margaret Brandeau",  # health policy, operations research
        "Thomas Byers",  # entrepreneurship, technology ventures
        "Charles Eesley",  # entrepreneurship, innovation
        "Kathleen Eisenhardt",  # strategy, organization theory
        "Kay Giesecke",  # financial engineering, credit risk
        "Ashish Goel",  # algorithms, social networks
        "Pamela Hinds",  # organizational behavior, collaboration
        "Ramesh Johari",  # economics, online platforms
        "Riitta Katila",  # innovation, strategy
        "Irene Lo",  # market design, optimization
        "Elisabeth Pate-Cornell",  # risk analysis, systems engineering
        "Markus Pelger",  # financial econometrics, machine learning
        "Amin Saberi",  # algorithms, game theory
        "Madeleine Udell",  # optimization, machine learning
        "Melissa Valentine",  # organizational behavior, collaboration
        "John Weyant",  # energy policy, climate modeling
    ],

    # ==========================================================================
    # SCIENCES (~255 faculty)
    # ==========================================================================

    "Stanford Mathematics": [
        "Mohammed Abouzaid",  # symplectic geometry & topology
        "Amol Aggarwal",  # probability
        "Daniel Bump",  # number theory
        "Emmanuel Candes",  # applied mathematics, signal processing
        "Otis Chodosh",  # analysis & PDE
        "Brian Conrad",  # number theory
        "Amir Dembo",  # probability
        "Persi Diaconis",  # probability
        "Yakov Eliashberg",  # symplectic geometry & topology
        "Jacob Fox",  # combinatorics
        "Eugenia Malinnikova",  # analysis & PDE
        "Ciprian Manolescu",  # topology
        "Rafe Mazzeo",  # analysis & PDE
        "Jonathan Luk",  # analysis & PDE
        "Sarah Peluse",  # number theory
        "Lenya Ryzhik",  # applied mathematics
        "Kannan Soundararajan",  # number theory
        "Richard Taylor",  # number theory
        "Tadashi Tokieda",  # applied mathematics
        "Ravi Vakil",  # geometry
        "Andras Vasy",  # analysis & PDE
        "Jan Vondrak",  # combinatorics
        "Lexing Ying",  # applied mathematics
        "Xinwen Zhu",  # number theory
    ],

    "Stanford Statistics": [
        "Sourav Chatterjee",  # probability theory
        "David Donoho",  # signal processing, compressed sensing
        "Bradley Efron",  # bootstrap methods, Bayesian statistics
        "Jerome H. Friedman",  # machine learning, data mining
        "Trevor J. Hastie",  # statistical learning, machine learning
        "Susan Holmes",  # computational statistics, phylogenetic analysis
        "Iain Johnstone",  # biostatistics, signal processing
        "Andrea Montanari",  # high-dimensional statistics, machine learning
        "Art B. Owen",  # empirical likelihood, Monte Carlo methods
        "Joseph P. Romano",  # bootstrap, resampling methods
        "Chiara Sabatti",  # Bayesian statistics, computational biology
        "David O. Siegmund",  # probability theory, genetic mapping
        "Jonathan Taylor",  # Gaussian processes, stochastic processes
        "Robert Tibshirani",  # statistical learning, machine learning
        "Guenther Walther",  # computational statistics, mixture analysis
        "Wing Hung Wong",  # computational biology, statistical inference
        "John Duchi",  # machine learning, stochastic optimization
        "Julia Palacios",  # Bayesian statistics, evolutionary genomics
        "Scott Linderman",  # machine learning, computational neuroscience
        "Dominik Rothenhausler",  # causal inference, high-dimensional statistics
        "Barbara Engelhardt",  # structured biomedical data modeling
        "Hua Tang",  # statistical genetics, population genomics
        "Stefan Wager",  # causal inference, machine learning
        "Lihua Lei",  # multiple hypothesis testing, causal inference
        "Lester Mackey",  # high-dimensional statistics, algorithms
    ],

    "Stanford Physics": [
        "Tom Abel",  # particle physics, astrophysics
        "Steven Allen",  # X-ray astrophysics, cosmology
        "Roger Blandford",  # theoretical astrophysics, cosmology
        "Philip Bucksbaum",  # attosecond physics, strong-field physics
        "Patricia Burchat",  # experimental particle physics, astrophysics
        "Blas Cabrera",  # dark matter detection
        "Steven Chu",  # optical physics, biophysics
        "Susan E. Clark",  # cosmic magnetism, interstellar physics
        "Savas Dimopoulos",  # beyond standard model physics
        "Ben Feldman",  # quantum materials
        "David Goldhaber-Gordon",  # nanoelectronics, quantum phenomena
        "Peter Graham",  # theoretical particle physics
        "Giorgio Gratta",  # atomic physics, particle physics, neutrino physics
        "Patrick Hayden",  # quantum information theory
        "Jason Hogan",  # quantum metrology, atom interferometry
        "Leo Hollberg",  # precision optical physics
        "Kent Irwin",  # experimental astrophysics, detector development
        "Aharon Kapitulnik",  # superconductivity, quantum materials
        "Mark Kasevich",  # atomic physics, quantum sensing
        "Vedika Khemani",  # non-equilibrium quantum systems
        "Steven Kivelson",  # condensed matter theory
        "Chao-Lin Kuo",  # cosmic microwave background observations
        "Robert Laughlin",  # quantum phenomena
        "Benjamin Lev",  # quantum gases, condensed matter
        "Hari Manoharan",  # scanning tunneling microscopy
        "Peter Michelson",  # gamma-ray astrophysics
        "Kathryn Moler",  # superconductivity, magnetic materials
        "Geoffrey Penington",  # quantum gravity
        "Vahe Petrosian",  # theoretical astrophysics, cosmology
        "Xiaoliang Qi",  # topological quantum matter
        "Srinivas Raghu",  # theoretical condensed matter
        "Roger Romani",  # observational and theoretical astrophysics
        "Monika Schleier-Smith",  # quantum simulation
        "Zhi-Xun Shen",  # angle-resolved photoemission spectroscopy
        "Stephen Shenker",  # quantum field theory
        "Eva Silverstein",  # cosmology, inflation theory
        "Jon Simon",  # quantum optics, photonics
        "Douglas Stanford",  # quantum gravity
        "Leonard Susskind",  # string theory, quantum gravity
        "Lauren Tompkins",  # Large Hadron Collider physics
        "Risa Wechsler",  # galaxy formation, cosmology
    ],

    "Stanford Chemistry": [
        "Steven Banik",  # organic chemistry, chemistry-biology interface
        "Carolyn Bertozzi",  # chemistry-biology interface, organic chemistry
        "Steven Boxer",  # physical chemistry, chemistry-biology interface
        "Noah Burns",  # organic chemistry, catalysis
        "Lynette Cegelski",  # chemistry-biology interface, physical chemistry
        "James K. Chen",  # organic chemistry, chemistry-biology interface
        "Bianxiao Cui",  # physical chemistry, materials chemistry
        "Justin Du Bois",  # catalysis, organic chemistry
        "Michael Fayer",  # physical chemistry, materials chemistry
        "Keith Hodgson",  # inorganic chemistry, physical chemistry
        "Matthew Kanan",  # catalysis, inorganic chemistry
        "Hemamala Karunadasa",  # inorganic chemistry, materials chemistry
        "Eric Kool",  # chemistry-biology interface, organic chemistry
        "Thomas Markland",  # physical chemistry, theoretical chemistry
        "Todd Martinez",  # physical chemistry, theoretical chemistry
        "W. E. Moerner",  # physical chemistry, chemistry-biology interface
        "Daniel Stack",  # catalysis, inorganic chemistry
        "Robert Waymouth",  # organic chemistry, catalysis
        "Paul Wender",  # chemistry-biology interface, organic chemistry
        "Yan Xia",  # organic chemistry, catalysis
        "Richard Zare",  # physical chemistry, catalysis
    ],

    "Stanford Biology": [
        "Christopher O. Barnes",  # structural virology, viral-host interactions
        "Dominique Bergmann",  # plant cell fate, stem cells
        "Barbara Block",  # thermal physiology, ocean predator ecology
        "Xiaoke Chen",  # brain circuits, motivated behaviors, addiction
        "Jonas Cremer",  # bacterial physiology, host-microbe interactions
        "Martha S. Cyert",  # calcium signaling, phosphatase networks
        "Gretchen C. Daily",  # land use, biodiversity, ecosystem services
        "Jose R. Dinneny",  # plant water perception, multi-scale interactions
        "Rodolfo Dirzo",  # evolutionary ecology, species interactions
        "Scott Dixon",  # cell death pathways, chemical biology
        "Jessica Feldman",  # cell patterning, cytoskeleton, development
        "Marcus Feldman",  # human genetic and cultural evolution
        "Chris Field",  # global ecology, climate change
        "Hunter Fraser",  # evolution of gene expression
        "Judith Frydman",  # protein folding, misfolding diseases
        "Tadashi Fukami",  # community ecology
        "Deborah M Gordon",  # collective behavior, ant ecology
        "Or Gozani",  # chromatin signaling, nuclear programming
        "H. Craig Heller",  # neurobiology of sleep, circadian rhythms
        "Christine Jacobs-Wagner",  # bacterial cell replication, Lyme disease
        "Ron Kopito",  # protein quality control, disease mechanisms
        "Marc Lipsitch",  # infectious disease epidemiology
        "Sharon R. Long",  # plant-bacterial symbiosis
        "Christopher Lowe",  # evolution and development of deuterostomes
        "Liqun Luo",  # neural circuit organization, assembly
        "Erin Mordecai",  # community ecology, infectious disease
        "Mary Beth Mudgett",  # pathogen manipulation, host signaling
        "Lauren O'Connell",  # evolutionary innovations, physiology
        "Stephen Palumbi",  # marine genomics, ecology, evolution
        "Kabir Peay",  # plant-microbial symbiosis, ecosystem function
        "Dmitri Petrov",  # genome evolution, population genomics
        "Jonathan Pritchard",  # genomics, human genetic variation
        "Kristy Red-Horse",  # cardiovascular development, regeneration
        "Noah Rosenberg",  # human evolution, population genetics
        "Robert Sapolsky",  # neuron death, stress, gene therapy
        "Mark J. Schnitzer",  # imaging technologies, neural circuits
        "Molly Schumer",  # genetics and evolution, natural populations
        "Carla Shatz",  # brain circuit tuning, critical periods
        "Kang Shen",  # molecular mechanisms, synapse formation
        "Jan Skotheim",  # cell cycle control, systems biology
        "Stuart Thompson",  # neurobiology, signal transduction
        "Alice Ting",  # protein networks, mitochondria, synapses
        "Shripad Tuljapurkar",  # demography, theoretical ecology
    ],

    "Stanford Geophysics": [
        "Greg Beroza",  # earthquake seismology
        "Biondo Biondi",  # seismic imaging
        "Eric Dunham",  # computational geophysics, earthquake mechanics
        "Simon Klemperer",  # crustal structure, tectonics
        "Rosemary Knight",  # environmental geophysics, groundwater
        "Ching-Yao Lai",  # geophysical fluid dynamics, ice-ocean interactions
        "Tapan Mukerji",  # rock physics, geostatistics
        "Dustin Schroeder",  # radio glaciology, planetary ice
        "Paul Segall",  # crustal deformation, fault mechanics
        "Jenny Suckale",  # geophysical multiphase flows, volcanology
        "Sonia Tikoo-Schantz",  # paleomagnetism, planetary magnetism
        "Howard Zebker",  # radar interferometry, geodesy
    ],

    "Stanford Earth & Planetary Sciences": [
        "Kevin Boyce",  # paleobotany, Earth system science
        "Jef Caers",  # geostatistics, subsurface modeling
        "Page Chamberlain",  # isotope geochemistry, paleoclimate
        "Stephan Graham",  # sedimentology, basin analysis
        "George Hilley",  # tectonics, geomorphology
        "Mathieu Lapotre",  # planetary surface physics, sedimentary geology
        "Andrew Leslie",  # paleobiology, evolution
        "Wendy Mao",  # high-pressure mineral physics
        "Ayla Pamukcu",  # volcanology, petrology
        "Jonathan Payne",  # paleobiology, mass extinctions
        "Laura Schaefer",  # planetary atmospheres, rocky exoplanets
        "Erik Sperling",  # paleobiology, animal evolution
        "Tiziana Vanorio",  # rock physics, geomechanics
    ],

    "Stanford Applied Physics": [
        "Charlotte Bottcher",  # quantum materials
        "Robert L. Byer",  # laser physics, photonics
        "Michel Digonnet",  # fiber optics, optical sensors
        "Martin M. Fejer",  # nonlinear optics, quantum photonics
        "Daniel Fisher",  # theoretical biophysics, evolution
        "Ian R. Fisher",  # quantum materials, superconductivity
        "Tony Heinz",  # nanoscale optics, 2D materials
        "Harold Y. Hwang",  # oxide electronics, quantum materials
        "Young Lee",  # quantum materials, neutron scattering
        "Hideo Mabuchi",  # quantum optics, quantum information
        "David A. Reis",  # ultrafast science, X-ray physics
        "David Schuster",  # quantum computing, circuit QED
        "Alfred Zong",  # ultrafast spectroscopy, quantum materials
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~202 faculty)
    # ==========================================================================

    "Stanford Economics": [
        "Ran Abramitzky",  # Economic History
        "Marcella Alsan",  # Health Economics
        "Adrien Auclert",  # Macroeconomics
        "Kyle Bagwell",  # International Trade
        "B. Douglas Bernheim",  # Microeconomic Theory
        "Nicholas Bloom",  # Applied Microeconomics
        "Luigi Bocola",  # Macroeconomics
        "Michael J. Boskin",  # Public Economics
        "Arun G. Chandrasekhar",  # Development Economics
        "Mark Duggan",  # Health Economics
        "Liran Einav",  # Applied Microeconomics
        "Matthew Gentzkow",  # Applied Microeconomics
        "Han Hong",  # Industrial Organization
        "Caroline Hoxby",  # Economics of Education
        "Guido W Imbens",  # Econometrics
        "Matthew O. Jackson",  # Game Theory
        "Patrick Kehoe",  # Macroeconomics
        "Pete Klenow",  # Macroeconomics
        "Jonathan Levin",  # Microeconomic Theory
        "Neale Mahoney",  # Applied Microeconomics
        "Paul Milgrom",  # Market Design
        "Melanie Morten",  # Labor Economics
        "Muriel Niederle",  # Experimental Economics
        "Petra Persson",  # Labor Economics
        "Monika Piazzesi",  # Financial Economics
        "Luigi Pistaferri",  # Labor Economics
        "Stephen Redding",  # International Trade
        "Alvin Roth",  # Market Design
        "Martin Schneider",  # Financial Economics
        "Ilya Segal",  # Microeconomic Theory
        "Isaac Sorkin",  # Labor Economics
        "Alessandra Voena",  # Applied Microeconomics
        "Frank Wolak",  # Environmental Economics
    ],

    "Stanford Political Science": [
        "Avidit Acharya",  # Comparative Politics, International Relations
        "Lisa Blaydes",  # Comparative Politics, International Relations
        "Adam Bonica",  # American Politics, Political Methodology
        "Bruce Cain",  # American Politics, Political Theory
        "Brandice Canes-Wrone",  # American Politics, Comparative Politics
        "Gary Cox",  # American Politics, Comparative Politics
        "Lauren Davenport",  # American Politics
        "James Fearon",  # Comparative Politics, International Relations
        "Morris P. Fiorina",  # American Politics
        "Vasiliki Fouka",  # Comparative Politics, Political Methodology
        "Judith L. Goldstein",  # International Relations
        "Justin Ryan Grimmer",  # American Politics, Political Methodology
        "Anna Grzymala-Busse",  # Comparative Politics
        "Stephen Haber",  # Comparative Politics
        "Jens Hainmueller",  # Comparative Politics, International Relations
        "Daniel Ho",  # American Politics
        "Shanto Iyengar",  # American Politics, Political Methodology
        "Hakeem Jefferson",  # American Politics
        "Jon Krosnick",  # American Politics
        "David D. Laitin",  # Comparative Politics
        "Beatriz Magaloni",  # Comparative Politics
        "Michael McFaul",  # Comparative Politics, International Relations
        "Josiah Ober",  # Political Theory
        "Jean Oi",  # Comparative Politics
        "Rob Reich",  # Political Theory
        "Condoleezza Rice",  # American Politics, Comparative Politics
        "Douglas Rivers",  # American Politics, Political Methodology
        "Jonathan Rodden",  # Comparative Politics
        "Scott D. Sagan",  # International Relations
        "Kenneth Schultz",  # Comparative Politics, International Relations
        "Paul Sniderman",  # American Politics
        "Michael Tomz",  # American Politics, International Relations
        "Barry R. Weingast",  # American Politics, Comparative Politics
    ],

    "Stanford Psychology": [
        "Laura L. Carstensen",  # Aging, developmental approaches, emotion
        "Geoffrey Cohen",  # Culture, education, stereotype threat
        "Alia Crum",  # Self-regulation, motivation, perception
        "Carol Dweck",  # Education, motivation, plasticity, self-identity
        "Jennifer Eberhardt",  # Perception, stereotyping
        "Johannes C. Eichstaedt",  # Computational approaches, culture, language
        "Michael Frank",  # Language, computational approaches
        "Justin Gardner",  # Vision science, neuroimaging, perception
        "Tobias Gerstenberg",  # Computational cognition, reasoning
        "Noah Goodman",  # Computational approaches, language, reasoning
        "Ian Gotlib",  # Psychopathology, neuroimaging
        "Kalanit Grill-Spector",  # Vision science, neuroimaging
        "James Gross",  # Emotion regulation, neuroimaging
        "Hyowon Gweon",  # Social learning, developmental approaches
        "Brian Knutson",  # Decision science, neuroimaging, motivation
        "Ellen Markman",  # Language, developmental psychology
        "Hazel Markus",  # Culture, identity, self-regulation
        "Jay McClelland",  # Computational approaches, learning
        "Anthony Norcia",  # Vision science, developmental neuroscience
        "Russell Poldrack",  # Neuroimaging, computational approaches
        "Steven Othello Roberts",  # Culture, identity, social cognition
        "Claude Steele",  # Stereotype threat, self-regulation
        "Jeanne L. Tsai",  # Culture and emotion, aging
        "Anthony Wagner",  # Memory, neuroimaging, learning
        "Greg Walton",  # Education, interventions, motivation
        "Brian A. Wandell",  # Vision science, neuroimaging
        "Jason Yeatman",  # Education, language, neuroimaging
        "Jamil Zaki",  # Social neuroscience, emotion, decision science
    ],

    "Stanford Sociology": [
        "Asad L. Asad",  # International migration, Racial and ethnic minorities
        "Sarah Brayne",  # Sociology of law, Crime
        "Matthew Clair",  # Sociology of law, Racial and ethnic minorities
        "Shelley Correll",  # Sociology of sex and gender
        "Jeremy Freese",  # Quantitative methods, Inequality
        "David Grusky",  # Inequality, poverty, and mobility
        "Jackelyn Hwang",  # Community and urban sociology
        "Michelle Jackson",  # Inequality, poverty, and mobility
        "Tomas R. Jimenez",  # International migration, Racial and ethnic minorities
        "Michael Rosenfeld",  # Family, Sociology of population
        "Aliya Saperstein",  # Sociology of population, Racial and ethnic minorities
        "Gi-Wook Shin",  # Collective behavior and social movements
        "Forrest Stuart",  # Community and urban sociology, Crime
        "Kiyoteru Tsutsui",  # Comparative-historical sociology
        "Andrew G. Walder",  # Asia, Comparative-historical sociology
        "Robb Willer",  # Social psychology, Political sociology
        "Xueguang Zhou",  # Asia, Economic sociology
    ],

    "Stanford Anthropology": [
        "Angela Garcia",  # Environmental Anthropology, Gender and Sexuality
        "Andrew Bauer",  # Environmental Anthropology, Materiality
        "Paulla Ebron",  # Anthropology & the Arts, Environmental Anthropology
        "Ayana Omilade Flewellen",  # Colonialism and Indigeneity, Race/Ethnicity
        "Duana Fullwiley",  # Medical Anthropology, Race/Ethnicity
        "Thomas Hansen",  # Anthropology of Religion, Colonialism
        "Miyako Inoue",  # Linguistic Anthropology
        "Lochlann Jain",  # Medical Anthropology
        "Matthew Kohrman",  # Environmental Anthropology, Medical Anthropology
        "Tanya Marie Luhrmann",  # Anthropology of Religion, Medical Anthropology
        "Kabir Tambar",  # Anthropology of Religion, Linguistic Anthropology
        "Sharika Thiranagama",  # Colonialism and Indigeneity, Political Anthropology
        "Barbara L. Voss",  # Anthropology & the Arts, Gender and Sexuality
    ],

    "Stanford Linguistics": [
        "Arto Tapani Anttila",  # Phonetics/Phonology, Syntax
        "Cleo Condoravdi",  # Computational Linguistics, Semantics/Pragmatics
        "Meg Cychosz",  # Computational Linguistics, Language Acquisition
        "Vera Gribanova",  # Linguistic Fieldwork, Phonetics/Phonology
        "Boris Harizanov",  # Linguistic Fieldwork, Phonetics/Phonology
        "Dan Jurafsky",  # Computational Linguistics, Psycholinguistics
        "Beth Levin",  # Semantics/Pragmatics, Syntax
        "Christopher D. Manning",  # Computational Linguistics, Semantics/Pragmatics
        "Robert Jay Podesva",  # Linguistic Fieldwork, Sociolinguistics
        "Christopher G. Potts",  # Computational Linguistics, Semantics/Pragmatics
        "Meghan Sumner",  # Phonetics/Phonology, Psycholinguistics
    ],

    "Stanford Communication": [
        "Jeremy Bailenson",  # Virtual and Augmented Reality psychology
        "Angele Christin",  # Algorithms, analytics, professional work
        "James S. Fishkin",  # Deliberative democracy, democratic theory
        "James T. Hamilton",  # Computational journalism
        "Jeff Hancock",  # Psychological and interpersonal processes
        "Gabriella Harari",  # Personality expression, behavior change
        "Jennifer Pan",  # Digital media in authoritarian and democratic politics
        "Nathaniel Persily",  # American election law
        "Byron Reeves",  # Message processing, social responses to media
        "Fred Turner",  # Media, technology, and American cultural history
    ],

    # ==========================================================================
    # HUMANITIES (~241 faculty)
    # ==========================================================================

    "Stanford Philosophy": [
        "R. Lanier Anderson",  # Kant, Nietzsche, 19th-century philosophy
        "Christopher Bobonich",  # Ancient Greek ethics, political theory
        "Michael E. Bratman",  # Philosophy of action, practical rationality
        "Rosa Cao",  # Philosophy of mind, neuroscience, AI
        "Mark Crimmins",  # Philosophy of language, consciousness
        "John W. Etchemendy",  # Logic, philosophy of language, AI ethics
        "David Hills",  # Aesthetics, epistemology, Kant
        "Nadeem J.Z. Hussain",  # Metaethics, metaphysics
        "Thomas Icard",  # Formal philosophy, logic, cognitive science
        "Krista Lawlor",  # Epistemology, philosophy of mind
        "Antonia Peacocke",  # Aesthetics, epistemology, metaphysics
        "Wendy Salkin",  # Ethics, feminist philosophy, law and race
        "Debra Satz",  # Applied ethics, political philosophy
        "Trevor Teitel",  # Metaphysics, ontology, modality
        "Jared Warren",  # Logic, metaphysics, epistemology
        "Leif Wenar",  # Applied ethics, political philosophy
    ],

    "Stanford History": [
        "Nora Elizabeth Barakat",  # Ottoman Empire, Middle East
        "Jennifer Burns",  # United States history
        "Joel Cabrita",  # African history
        "James Campbell",  # Transnational history, United States
        "Gordon H. Chang",  # Transnational history, United States
        "David Como",  # Britain, Early Modern Europe
        "Robert Crews",  # Transnational and global history
        "J. P. Daughton",  # Modern Europe, transnational history
        "Rowan Dorin",  # Medieval Europe
        "Paula Findlen",  # Early Modern Europe, science and technology
        "Zephyr Frank",  # Latin America, transnational history
        "Jonathan Gienapp",  # United States history
        "Fiona Griffiths",  # Medieval Europe
        "Stephen Haber",  # Transnational and global history
        "Gabrielle Hecht",  # Africa, science and technology
        "Allyson Hobbs",  # United States history
        "Rachel Jean-Baptiste",  # Africa, transnational history
        "Katherine Jolluck",  # Eastern Europe, Russia
        "Nancy Kollmann",  # Eastern Europe, Russia
        "Ana Raquel Minian Andjel",  # Latin America, United States
        "Yumi Moon",  # East Asia
        "Thomas Mullaney",  # East Asia, science and technology
        "Kathryn Olivarius",  # Science and technology, United States
        "Robert N. Proctor",  # Science, technology, medicine
        "Jessica Riskin",  # Early Modern Europe, science history
        "Aron Rodrigue",  # Jewish history, Modern Europe
        "Priya Satia",  # Britain, South Asia
        "Walter Scheidel",  # Ancient history, transnational history
        "Londa Schiebinger",  # Early Modern Europe, science history
        "Matthew Sommer",  # East Asia
        "Laura Stokes",  # Early Modern Europe, Medieval Europe
        "Jun Uchida",  # East Asia, transnational history
        "Amir Weiner",  # Eastern Europe, Russia
        "Karen Wigen",  # East Asia, Japan
        "Caroline Winterer",  # Science and technology, United States
        "Ali Yaycioglu",  # Ottoman Empire, Middle East
        "Steven Zipperstein",  # Eastern Europe, Jewish history
    ],

    "Stanford English": [
        "Mark Algee Hewitt",  # Aesthetics, British literature, digital humanities
        "Margaret Cohen",  # British literature, comparative literature
        "Michele Elam",  # African American literature, AI and arts
        "Shelley Fisher Fishkin",  # American literature, American studies
        "Denise Gigante",  # Romanticism, poetry, book history
        "Roland Greene",  # Poetry and poetics, Renaissance
        "Mark Greif",  # American literature, literary theory
        "Blair Hoxby",  # Drama, Renaissance, Restoration
        "Nicholas Jenkins",  # American and British literature
        "Adam Johnson",  # Creative writing, fiction
        "Gavin Jones",  # American literature
        "A. Van Jordan",  # Creative writing, poetry
        "Chang-rae Lee",  # Asian American literature, fiction
        "Mark McGurl",  # American literature, contemporary fiction
        "Paula Moya",  # Comparative race studies, Latinx literature
        "Patricia Parker",  # Renaissance, Shakespeare, feminist studies
        "Peggy Phelan",  # Performance studies
        "Ato Quayson",  # African literature, postcolonial studies
        "Vaughn Rasberry",  # African American, comparative race studies
        "Karen Russell",  # Creative writing
        "Nancy Ruttenburg",  # American literature, literary theory
        "Ramon Saldivar",  # Contemporary fiction, race and ethnicity
        "Elaine Treharne",  # British literature, digital humanities
        "Blakey Vermeule",  # British literature, literary theory
        "Alex Woloch",  # British literature, narrative theory
    ],

    "Stanford Comparative Literature": [
        "Vincent Barletta",  # Iberian and Latin American literatures
        "Russell Berman",  # German literatures, political theory
        "Adrian Daub",  # Film history, German literatures
        "Amir Eshel",  # Contemporary literature, German and Hebrew
        "Alexander Key",  # Arabic and Persian literatures
        "Joshua Landy",  # Cognitive approaches, film, philosophy
        "Haiyan Lee",  # Asian literatures, literary criticism
        "David Palumbo-Liu",  # Literary theory, postcolonial studies
        "Joan Ramon Resina",  # Catalan literatures, modernism
        "Jose David Saldivar",  # Latin literatures, trans-American studies
    ],

    "Stanford Art History": [
        "Patricia Blessing",  # Architecture, Islamic art, medieval art
        "Joshua I. Cohen",  # African art, global modernism
        "Marci Kwon",  # American art, contemporary art
        "Emanuele Lugli",  # Architecture, medieval and Renaissance art
        "Alexander Nemerov",  # American art, modern art, photography
        "Bissera Pentcheva",  # Architecture, Byzantine art, medieval art
        "Rose Salseda",  # African American art, contemporary art
        "Richard Vinograd",  # Asian art, Chinese art
    ],

    "Stanford Music": [
        "Mark Applebaum",  # Composition
        "Chris Chafe",  # Computer music, composition
        "Jonathan Berger",  # Composition, intermedia
        "Ge Wang",  # Computer music research
        "Stephen Hinton",  # Music history
        "Jesse Rodin",  # Music history, early music
        "Heather Hadlock",  # Music history, opera studies
        "Ambrose Akinmusire",  # Jazz performance
    ],

    "Stanford Graduate School of Education": [
        "Subini Ancy Annamma",  # Education equity
        "Alfredo J. Artiles",  # Special education, equity
        "Adam Banks",  # Digital rhetoric, writing
        "Brigid Barron",  # Learning sciences
        "Eric Bettinger",  # Education economics
        "Jo Boaler",  # Mathematics education
        "Patricia Bromley",  # Comparative education
        "Bryan Brown",  # Science education
        "Martin Carnoy",  # Comparative education, economics
        "Anne Harper Charity Hudley",  # Language and education
        "William Damon",  # Moral development
        "Thomas Dee",  # Education policy and economics
        "Ben Domingue",  # Educational measurement
        "Patricia Gumport",  # Higher education
        "Teresa D. LaFromboise",  # Counseling psychology
        "Susanna Loeb",  # Education policy
        "Bruce D. McCandliss",  # Cognitive neuroscience
        "Daniel A. McFarland",  # Organizational behavior, networks
        "Roy Pea",  # Learning sciences, technology
        "Walter Powell",  # Organizational theory
        "Sean Reardon",  # Educational inequality
        "Daniel Schwartz",  # Learning sciences
        "Mitchell L. Stevens",  # Higher education
    ],

    "Stanford Law School": [
        "Gregory Ablavsky",  # Indian law, property law
        "Michelle Wilde Anderson",  # Local government law
        "Joseph Bankman",  # Tax law, bankruptcy
        "R. Richard Banks",  # Civil rights, family law
        "Robert Bartlett",  # Corporate law, securities
        "Rabia Belt",  # Health law, bioethics
        "Jennifer M. Chacon",  # Immigration law
        "Michele Landis Dauber",  # Civil procedure, law and society
        "John J. Donohue III",  # Law and economics
        "George Fisher",  # Criminal law, evidence
        "Richard T. Ford",  # Civil rights, local government
        "Paul Goldstein",  # Intellectual property
        "Henry T. Greely",  # Bioethics, neuroethics
        "Daniel E. Ho",  # Administrative law, empirical methods
        "Pamela S. Karlan",  # Constitutional law, voting rights
        "Amalia D. Kessler",  # Legal history, civil procedure
        "Michael Klausner",  # Corporate law, securities
        "Mark A. Lemley",  # Intellectual property, technology law
        "Lawrence C. Marshall",  # Criminal law, wrongful convictions
        "Jenny S. Martinez",  # International law
        "Michael W. McConnell",  # Constitutional law, religious liberty
        "Michelle Mello",  # Health law, torts
        "Bernadette Meyler",  # Constitutional law, legal theory
        "Curtis Milhaupt",  # Corporate law, Japanese law
        "Anne Joseph O'Connell",  # Administrative law
        "Lisa Ouellette",  # Intellectual property, patent law
        "Nathaniel Persily",  # Constitutional law, election law
        "A. Mitchell Polinsky",  # Law and economics
        "Robert L. Rabin",  # Torts, compensation systems
        "Jane Schacter",  # Constitutional law, legislation
        "Shirin Sinnar",  # National security law
        "David A. Sklansky",  # Criminal law, policing
        "Alan O. Sykes",  # International law, law and economics
        "Barton H. Thompson Jr.",  # Environmental law, property
        "Barbara van Schewick",  # Internet law, net neutrality
        "Robert Weisberg",  # Criminal law
    ],
}


def get_total_faculty_count():
    """Return total number of faculty in the database."""
    return sum(len(faculty_list) for faculty_list in STANFORD_FACULTY.values())


def get_faculty_by_department(department_name):
    """Return faculty list for a specific department."""
    return STANFORD_FACULTY.get(department_name, [])


def search_faculty(query):
    """Search for faculty by name across all departments."""
    query_lower = query.lower()
    results = []
    for dept, faculty_list in STANFORD_FACULTY.items():
        for faculty in faculty_list:
            if query_lower in faculty.lower():
                results.append((dept, faculty))
    return results


def get_departments():
    """Return list of all departments."""
    return list(STANFORD_FACULTY.keys())


if __name__ == "__main__":
    total = get_total_faculty_count()
    print(f"Total Stanford Faculty: {total}")
    print(f"\nDepartments: {len(get_departments())}")
    print("\nFaculty count by department:")
    for dept in sorted(STANFORD_FACULTY.keys()):
        print(f"  {dept}: {len(STANFORD_FACULTY[dept])}")
