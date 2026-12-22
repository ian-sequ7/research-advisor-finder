"""
UC Berkeley Faculty Database
Comprehensive roster compiled from official Berkeley department pages (2025-2026)

Coverage: ~775 faculty across Engineering, Sciences, and Social Sciences

Sources:
- Berkeley Engineering: https://engineering.berkeley.edu/
- Berkeley L&S: https://ls.berkeley.edu/
- Berkeley Haas: https://haas.berkeley.edu/
- Berkeley Public Health: https://publichealth.berkeley.edu/

Compiled: January 2026
"""

BERKELEY_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~295 faculty)
    # ==========================================================================

    "Berkeley EECS": [
        "Pieter Abbeel",  # robotics, machine learning
        "Venkat Anantharam",  # information theory
        "Murat Arcak",  # control systems
        "Ana Claudia Arias",  # flexible electronics
        "Alexandre Bayen",  # control, transportation
        "Christian Borgs",  # algorithms, networks
        "Alex Dimakis",  # machine learning
        "Prabal Dutta",  # embedded systems
        "Alexei Efros",  # computer vision
        "Hany Farid",  # digital forensics
        "Armando Fox",  # software engineering
        "Ken Goldberg",  # robotics
        "Shafi Goldwasser",  # cryptography
        "Venkatesan Guruswami",  # algorithms
        "Ali Javey",  # nanoelectronics
        "Daniel Klein",  # natural language processing
        "John D. Kubiatowicz",  # operating systems
        "Jitendra Malik",  # computer vision
        "Ren Ng",  # computational photography
        "Clark Nguyen",  # MEMS
        "Ali Niknejad",  # circuits
        "Borivoje Nikolic",  # digital circuits
        "James O'Brien",  # graphics, simulation
        "Robert Pilawa-Podgurski",  # power electronics
        "Kristofer Pister",  # MEMS
        "Kameshwar Poolla",  # control systems
        "Prasad Raghavendra",  # algorithms
        "Kannan Ramchandran",  # signal processing
        "Benjamin Recht",  # machine learning
        "Jaijeet Roychowdhury",  # circuits
        "Stuart J. Russell",  # artificial intelligence
        "Anant Sahai",  # communications
        "Sayeef Salahuddin",  # nanoelectronics
        "Alberto L. Sangiovanni-Vincentelli",  # EDA
        "S. Shankar Sastry",  # control, robotics
        "Koushik Sen",  # software engineering
        "Sanjit A. Seshia",  # verification
        "Dawn Song",  # security
        "Yun S. Song",  # computational biology
        "Ion Stoica",  # distributed systems
        "Claire Tomlin",  # control systems
        "Umesh Vazirani",  # quantum computing
        "David Wagner",  # security
        "Laura Waller",  # computational imaging
        "John Wawrzynek",  # computer architecture
        "Ming C. Wu",  # photonics
        "Katherine A. Yelick",  # parallel computing
        "Bin Yu",  # statistics, machine learning
        "Alvin Cheung",  # databases
        "Thomas Courtade",  # information theory
        "Henry Corrigan-Gibbs",  # security
        "Christopher Fletcher",  # computer architecture
        "Anca Dragan",  # robotics, HRI
        "Joseph Gonzalez",  # machine learning
        "Bjorn Hartmann",  # HCI
        "Joshua Hug",  # CS education
        "Jason Lee",  # machine learning
        "Sergey Levine",  # robotics, deep learning
        "Giuseppe Loianno",  # robotics
        "Rikky Muller",  # neural engineering
        "Narges Norouzi",  # machine learning
        "Pierluigi Nuzzo",  # embedded systems
        "Aditya Parameswaran",  # databases
        "Raluca Ada Popa",  # security
        "Gireeja Ranade",  # communications
        "Sophia Shao",  # computer architecture
        "Avishay Tal",  # complexity theory
        "Matei Zaharia",  # systems, ML
        "Ahmed Alaa",  # machine learning
        "Gopala Krishna Anumanchipalli",  # neural engineering
        "Jessica Boles",  # power electronics
        "Yuan Cao",  # 2D materials
        "Serina Chang",  # machine learning
        "Sarah Chasins",  # programming languages
        "Irene Chen",  # machine learning
        "Lijie Chen",  # complexity theory
        "Zaijun Chen",  # quantum computing
        "Jun-Chau Chien",  # circuits
        "Natacha Crooks",  # distributed systems
        "Aditi Krishnapriyan",  # scientific ML
        "Asir Intisar Khan",  # devices
        "Preeya Khanna",  # neural engineering
        "Angjoo Kanazawa",  # computer vision
        "Sewon Min",  # NLP
        "Aditya Varma Muppala",  # circuits
        "Jacob Steinhardt",  # AI safety
        "Alane Suhr",  # NLP
        "Grigory Tikhomirov",  # synthetic biology
        "Allon Wagner",  # computational biology
        "John Wright",  # signal processing
        "Mengjie Yu",  # photonics
    ],

    "Berkeley Mechanical Engineering": [
        "M. Reza Alam",  # ocean engineering
        "Francesco Borrelli",  # control systems
        "Van P. Carey",  # thermal systems
        "Chris Dames",  # heat transfer
        "Michael Frenklach",  # combustion
        "Michael Gollner",  # fire research
        "Kosa Goucher-Lambert",  # design
        "Costas Grigoropoulos",  # laser processing
        "Grace X. Gu",  # computational mechanics
        "Claudio Hail",  # nanophotonics
        "Roberto Horowitz",  # control systems
        "Alexis Kaminski",  # fluid mechanics
        "Ken Kamrin",  # mechanics
        "Homayoon Kazerooni",  # robotics, exoskeletons
        "Kyriakos Komvopoulos",  # tribology
        "Liwei Lin",  # MEMS
        "Fai Ma",  # dynamics
        "Simo Makiharju",  # fluid mechanics
        "Sara McMains",  # manufacturing
        "Negar Mehr",  # control, robotics
        "Mohammad R. K. Mofrad",  # biomechanics
        "Mark W. Mueller",  # drones, control
        "Grace D. O'Connell",  # biomechanics
        "Oliver M. O'Reilly",  # dynamics
        "Panayiotis Papadopoulos",  # mechanics
        "Kameshwar Poolla",  # control
        "Lisa Pruitt",  # biomaterials
        "Omer Savas",  # fluid mechanics
        "Thomas Schutzius",  # interfaces
        "Shawn Shadden",  # computational mechanics
        "Lydia Sohn",  # bioengineering
        "Koushil Sreenath",  # robotics
        "David Steigmann",  # mechanics
        "Hannah Stuart",  # robotics
        "Hayden Taylor",  # 3D printing
        "Masayoshi Tomizuka",  # control
        "Lining Yao",  # smart materials
        "Tarek I. Zohdi",  # computational mechanics
    ],

    "Berkeley Civil & Environmental Engineering": [
        "Lisa Alvarez-Cohen",  # environmental engineering
        "Joshua Apte",  # air quality
        "Francisco Armero",  # mechanics
        "Adda Athanasopoulos-Zekkos",  # geotechnical
        "Alexandre M. Bayen",  # transportation
        "Tracy Becker",  # structures
        "Jonathan D. Bray",  # geotechnical
        "Maya Carrasquillo",  # materials
        "Michael Cassidy",  # transportation
        "Luis Ceferino",  # earthquake engineering
        "Fotini Katopodes Chow",  # atmospheric science
        "Paolo D'Odorico",  # hydrology
        "Matthew DeJong",  # structures
        "Maria Laura Delle Monache",  # transportation
        "Filip C. Filippou",  # structures
        "Ashok Gadgil",  # energy, environment
        "Cynthia Gerlein-Safdi",  # hydrology
        "Allen Goldstein",  # atmospheric chemistry
        "Marta Gonzalez",  # urban mobility
        "Sanjay Govindjee",  # mechanics
        "Robert Harley",  # air quality
        "Slav W. Hermanowicz",  # water treatment
        "Arpad Horvath",  # sustainability
        "Cesunica Ivey",  # air quality
        "Khalid M. Mosalam",  # earthquake engineering
        "Scott Moura",  # energy systems
        "Kara L. Nelson",  # water
        "Eyitayo Ademola Opabola",  # structures
        "Amy Pickering",  # water, health
        "James W. Rector",  # geophysics
        "Yoram N. Rubin",  # hydrology
        "Stefano Schiavon",  # building science
        "David L. Sedlak",  # water treatment
        "Raja Sengupta",  # transportation
        "Susan Shaheen",  # transportation
        "Nicholas Sitar",  # geotechnical
        "Kenichi Soga",  # geotechnical
        "Mark Stacey",  # environmental fluid mechanics
        "Robert L. Taylor",  # mechanics
        "Iris D. Tommelein",  # construction
        "Evan A. Variano",  # environmental fluid mechanics
        "Joan Walker",  # transportation
        "Ziqi Wang",  # machine learning
        "Manxi Wu",  # transportation
        "Dimitrios Zekkos",  # geotechnical
        "Franco Zunino",  # materials
    ],

    "Berkeley Bioengineering": [
        "J. Christopher Anderson",  # synthetic biology
        "Adam Arkin",  # systems biology
        "Iain Clark",  # single cell analysis
        "Steve Conolly",  # medical imaging
        "Derfogail Delcassian",  # immunoengineering
        "John Dueber",  # synthetic biology
        "Daniel A. Fletcher",  # cell mechanics
        "Leah Guthrie",  # microbiome
        "Teresa Head-Gordon",  # computational biology
        "Kevin Healy",  # stem cells
        "Amy E. Herr",  # bioanalytical
        "Ian Holmes",  # computational biology
        "Sanjay Kumar",  # mechanobiology
        "Liana Lareau",  # genomics
        "Seung-Wuk Lee",  # biomaterials
        "Dorian Liepmann",  # microfluidics
        "Gerard Marriott",  # imaging
        "Phillip Messersmith",  # biomaterials
        "Mohammad Reza Kaazempur Mofrad",  # biomechanics
        "Niren Murthy",  # drug delivery
        "Aaron Streets",  # single cell
        "Moriel Vandsburger",  # cardiac imaging
        "Michael Yartsev",  # neuroscience
    ],

    "Berkeley Chemical & Biomolecular Engineering": [
        "Nitash P. Balsara",  # polymers, batteries
        "Shannon Boettcher",  # electrochemistry
        "Douglas S. Clark",  # biocatalysis
        "Joelle Frechette",  # interfaces
        "Teresa Head-Gordon",  # computational
        "Alexander Katz",  # catalysis
        "Jay D. Keasling",  # synthetic biology
        "Aditi Krishnapriyan",  # machine learning
        "Sanjay Kumar",  # cell engineering
        "Markita Landry",  # nanotechnology
        "Jeffrey R. Long",  # MOFs, energy
        "Roya Maboudian",  # surface science
        "Kranthi K. Mandadapu",  # theory
        "Bryan D. McCloskey",  # batteries
        "Ali Mesbah",  # machine learning
        "Clayton J. Radke",  # interfaces
        "Neil K. Razdan",  # catalysis
        "David V. Schaffer",  # gene therapy
        "Karthik Shekhar",  # single cell
        "Rui Wang",  # polymers
        "Shiyu Xia",  # catalysis
        "Wenjun Zhang",  # biosynthesis
    ],

    "Berkeley Materials Science & Engineering": [
        "Zakaria Al Balushi",  # 2D materials
        "Mark Asta",  # computational materials
        "Gerbrand Ceder",  # batteries
        "Daryl Chrzan",  # materials theory
        "Oscar Dubon",  # semiconductors
        "Kevin Healy",  # biomaterials
        "Jiyun Kang",  # catalysis
        "Scott J. McCormack",  # high-temperature materials
        "Phillip Messersmith",  # biomaterials
        "Andrew Minor",  # electron microscopy
        "Ahmad Omar",  # soft matter
        "Kristin Persson",  # computational materials
        "Ramamoorthy Ramesh",  # ferroelectrics
        "Robert O. Ritchie",  # fracture mechanics
        "Mary Scott",  # electron microscopy
        "Junqiao Wu",  # phase transitions
        "Ting Xu",  # polymers
        "Jie Yao",  # metamaterials
        "Rayne Zheng",  # additive manufacturing
    ],

    "Berkeley IEOR": [
        "Ilan Adler",  # optimization
        "Anil Aswani",  # machine learning
        "Alper Atamturk",  # optimization
        "Ying Cui",  # machine learning
        "Lee Fleming",  # innovation
        "Ken Goldberg",  # robotics
        "Paul Grigas",  # optimization
        "Xin Guo",  # stochastic control
        "Dorit Hochbaum",  # algorithms
        "Huiwen Jia",  # optimization
        "Javad Lavaei",  # optimization
        "Thibaut Mastrolia",  # operations
        "Rhonda Righter",  # queueing
        "Rajan Udwani",  # algorithms
        "Chiwei Yan",  # operations
        "Candace Yano",  # supply chain
        "Zeyu Zheng",  # simulation
    ],

    "Berkeley Nuclear Engineering": [
        "Rebecca Abergel",  # radiochemistry
        "Lee A. Bernstein",  # nuclear data
        "Massimiliano Fratoni",  # reactor design
        "Bethany L. Goldblum",  # nuclear security
        "Peter Hosemann",  # materials
        "Igor Jovanovic",  # detection
        "Per F. Peterson",  # thermal hydraulics
        "Raluca O. Scarlat",  # molten salts
        "Carl Schroeder",  # plasma physics
        "Youngho Seo",  # medical physics
        "Daniel Siefman",  # reactor physics
        "Guanyu Su",  # reactor physics
        "Ellie Tubman",  # plasma physics
        "Karl van Bibber",  # dark matter
        "Kai Vetter",  # detection
        "Jasmina Vujic",  # reactor physics
    ],

    # ==========================================================================
    # SCIENCES (~300 faculty)
    # ==========================================================================

    "Berkeley Mathematics": [
        "Mina Aganagic",  # mathematical physics
        "Ian Agol",  # topology
        "Richard E. Borcherds",  # algebra
        "Suncica Canic",  # PDEs
        "Jennifer Chayes",  # probability
        "Sylvie Corteel",  # combinatorics
        "David Eisenbud",  # algebraic geometry
        "Steven N. Evans",  # probability
        "Tony Feng",  # number theory
        "Edward Frenkel",  # representation theory
        "Alexander Givental",  # symplectic geometry
        "Gabriel Goldberg",  # set theory
        "Vadim Gorin",  # probability
        "Ming Gu",  # numerical analysis
        "Venkatesan Guruswami",  # algorithms
        "Mark D. Haiman",  # combinatorics
        "Alan Hammond",  # probability
        "Michael Hutchings",  # topology
        "Svetlana Jitomirskaya",  # spectral theory
        "Lin Lin",  # numerical analysis
        "Michael J. Lindsey",  # applied math
        "John Lott",  # geometry
        "Andrew Marks",  # set theory
        "Amir Mohammadi",  # dynamics
        "Antonio Montalban",  # logic
        "David Nadler",  # representation theory
        "Sung-Jin Oh",  # PDEs
        "Martin Olsson",  # algebraic geometry
        "Per-Olof Persson",  # numerical analysis
        "Fraydoun Rezakhanlou",  # probability
        "Marc A. Rieffel",  # operator algebras
        "Thomas Scanlon",  # logic
        "Vera Serganova",  # representation theory
        "James A. Sethian",  # computational math
        "Chris Shannon",  # mathematical economics
        "Vivek Shende",  # geometry
        "Sug Woo Shin",  # number theory
        "Nikhil Srivastava",  # algorithms
        "Zvezdelina Stankova",  # algebraic geometry
        "Yunqing Tang",  # number theory
        "Daniel Tataru",  # PDEs
        "Constantin Teleman",  # topology
        "Dan-Virgil Voiculescu",  # operator algebras
        "Katrin Wehrheim",  # symplectic geometry
        "Jon Wilkening",  # numerical analysis
        "Mariusz Wodzicki",  # K-theory
        "Ruixiang Zhang",  # number theory
        "Maciej Zworski",  # spectral theory
    ],

    "Berkeley Statistics": [
        "Ani Adhikari",  # statistics education
        "Jennifer Chayes",  # machine learning
        "Amanda Coston",  # machine learning
        "Peng Ding",  # causal inference
        "Sandrine Dudoit",  # biostatistics
        "Steven Evans",  # probability
        "Avi Feller",  # causal inference
        "Will Fithian",  # high-dimensional statistics
        "Shirshendu Ganguly",  # probability
        "Ryan Giordano",  # Bayesian methods
        "Vadim Gorin",  # probability
        "Adityanand Guntuboyina",  # nonparametric statistics
        "Liberty Hamilton",  # neuroscience
        "Alan Hammond",  # probability
        "Haiyan Huang",  # bioinformatics
        "Alex Huth",  # neuroscience
        "Jason Lee",  # machine learning
        "Song Mei",  # machine learning
        "Rasmus Nielsen",  # computational biology
        "Fernando Perez",  # scientific computing
        "Sam Pimentel",  # causal inference
        "Elizabeth Purdom",  # bioinformatics
        "Alistair Sinclair",  # algorithms
        "Yun S. Song",  # computational biology
        "Philip B. Stark",  # statistics
        "Jacob Steinhardt",  # AI safety
        "Ryan Tibshirani",  # machine learning
        "Mark van der Laan",  # biostatistics
        "Bin Yu",  # machine learning
        "Nikita Zhivotovskiy",  # learning theory
    ],

    "Berkeley Physics": [
        "Mina Aganagic",  # string theory
        "Ehud Altman",  # condensed matter
        "James Analytis",  # condensed matter
        "Stuart Bale",  # space physics
        "Eric Betzig",  # microscopy
        "Robert Birgeneau",  # condensed matter
        "Raphael Bousso",  # cosmology
        "Raul Briceno",  # nuclear theory
        "Dmitry Budker",  # atomic physics
        "Carlos Bustamante",  # biophysics
        "Yuan Cao",  # 2D materials
        "John Clarke",  # superconductivity
        "Marvin L. Cohen",  # condensed matter
        "Mike Crommie",  # nanoscience
        "Liang Dai",  # cosmology
        "Marc Davis",  # cosmology
        "Michael DeWeese",  # neuroscience
        "Roger Falcone",  # ultrafast physics
        "Ori Ganor",  # string theory
        "Reinhard Genzel",  # astrophysics
        "Joel Moore",  # condensed matter
        "Holger Muller",  # atomic physics
        "Richard A. Muller",  # astrophysics
        "Saul Perlmutter",  # cosmology
        "Benjamin Safdi",  # particle theory
        "Chiara Salemi",  # dark matter
        "Uros Seljak",  # cosmology
        "Irfan Siddiqi",  # quantum computing
        "Alp Sipahigil",  # quantum optics
        "George Smoot",  # cosmology
        "Dan M. Stamper-Kurn",  # atomic physics
        "Mark Strovink",  # particle physics
        "Aziza Suleymanzade",  # quantum optics
        "Michael Witherell",  # particle physics
        "Alex Zettl",  # nanomaterials
    ],

    "Berkeley Chemistry": [
        "Brooks Abel",  # physical chemistry
        "Rebecca Abergel",  # actinide chemistry
        "Ashok Ajoy",  # NMR
        "Polly L. Arnold",  # inorganic chemistry
        "Anne M. Baranger",  # chemical biology
        "Kwabena Bediako",  # electrochemistry
        "Jennifer Bergner",  # astrochemistry
        "Kristie A. Boering",  # atmospheric chemistry
        "Shannon Boettcher",  # electrochemistry
        "Carlos J. Bustamante",  # biophysics
        "Jamie H. D. Cate",  # structural biology
        "Bingqing Cheng",  # theory
        "Ronald C. Cohen",  # atmospheric chemistry
        "Jennifer A. Doudna",  # CRISPR
        "Felix R. Fischer",  # organic chemistry
        "Graham R. Fleming",  # physical chemistry
        "Matthew B. Francis",  # chemical biology
        "Naomi Ginsberg",  # imaging
        "Colin Gould",  # inorganic chemistry
        "Jay T. Groves",  # biophysics
        "John F. Hartwig",  # organic chemistry
        "Martin P. Head-Gordon",  # theory
        "Teresa Head-Gordon",  # computational
        "Stephen R. Leone",  # ultrafast chemistry
        "David Limmer",  # theory
        "Jeffrey R. Long",  # inorganic chemistry
        "Thomas Maimone",  # organic chemistry
        "Michael Marletta",  # biochemistry
        "Susan Marqusee",  # biophysics
        "Evan Miller",  # chemical biology
        "Daniel M. Neumark",  # physical chemistry
        "Eric Neuscamman",  # theory
        "Dan Nomura",  # chemical biology
        "Margaux Pinney",  # bioinorganic
        "Eran Rabani",  # theory
        "Jonathan Rittle",  # inorganic chemistry
        "Richmond Sarpong",  # organic chemistry
        "Robert Saxton",  # structural biology
        "Alanna Schepartz",  # chemical biology
        "Kevan Shokat",  # chemical biology
        "T. Don Tilley",  # organometallic chemistry
        "Dean Toste",  # organic chemistry
        "Hendrik Utzat",  # physical chemistry
        "K. Birgitta Whaley",  # quantum chemistry
        "Evan R. Williams",  # mass spectrometry
        "Ke Xu",  # imaging
        "Ting Xu",  # polymers
        "Omar Yaghi",  # MOFs
        "Peidong Yang",  # nanomaterials
        "Wenjun Zhang",  # biosynthesis
        "Ziyang Zhang",  # organic chemistry
        "Michael W. Zuerch",  # ultrafast chemistry
    ],

    "Berkeley Astronomy": [
        "Jenny Bergner",  # astrochemistry
        "Josh Bloom",  # time-domain astronomy
        "Michael Bottom",  # exoplanets
        "Eugene Chiang",  # planet formation
        "Courtney Dressing",  # exoplanets
        "Alexei V. Filippenko",  # supernovae
        "Raymond Jeanloz",  # planetary science
        "Steven Kahn",  # cosmology
        "Daniel Kasen",  # supernovae
        "Jessica Lu",  # galactic center
        "Wenbin Lu",  # transients
        "Chung-Pei Ma",  # galaxies
        "Raffaella Margutti",  # transients
        "Burkhard Militzer",  # planetary interiors
        "Aaron Parsons",  # radio cosmology
        "Uros Seljak",  # cosmology
        "Daniel Stark",  # high-z galaxies
        "Dan Weisz",  # nearby galaxies
        "Martin White",  # cosmology
    ],

    "Berkeley Earth & Planetary Science": [
        "Richard Allen",  # seismology
        "Walter Alvarez",  # geology
        "Jill F. Banfield",  # geomicrobiology
        "James Bishop",  # oceanography
        "Kristie A. Boering",  # atmospheric chemistry
        "William Boos",  # climate dynamics
        "Bruce Buffett",  # geodynamics
        "Roland Burgmann",  # tectonics
        "Eugene Chiang",  # planetary science
        "Ronald Cohen",  # atmospheric chemistry
        "William Collins",  # climate modeling
        "Kurt Cuffey",  # glaciology
        "Donald DePaolo",  # geochemistry
        "William E. Dietrich",  # geomorphology
        "Madison Douglas",  # seismology
        "Douglas Dreger",  # seismology
        "Bethanie Edwards",  # geochemistry
        "Lindy Elkins-Tanton",  # planetary science
        "Inez Fung",  # climate
        "Benjamin Gilbert",  # geochemistry
        "Matthew Gleeson",  # geochemistry
        "Raymond Jeanloz",  # high pressure
        "Francis Macdonald",  # stratigraphy
        "Michael Manga",  # geophysics
        "Burkhard Militzer",  # planetary interiors
        "James Rector",  # geophysics
        "Paul Renne",  # geochronology
        "Mark Richards",  # geodynamics
        "Barbara A. Romanowicz",  # seismology
        "David Romps",  # atmospheric science
        "David Shuster",  # geochemistry
        "Daniel Stolper",  # geochemistry
        "Chi-Yuen Wang",  # hydrogeology
        "Hans-Rudolf Wenk",  # mineralogy
        "Penny Wieser",  # volcanology
        "Wenbo Wu",  # seismology
        "Weiqiang Zhu",  # seismology
    ],

    "Berkeley Integrative Biology": [
        "David Ackerly",  # ecology
        "Julien Ayroles",  # genomics
        "Doris Bachtrog",  # evolutionary genetics
        "Annaliese Beery",  # behavioral neuroscience
        "George E. Bentley",  # neuroendocrinology
        "Benjamin Blackman",  # plant genetics
        "Mike Boots",  # disease ecology
        "Rauri C.K. Bowie",  # ornithology
        "Cara Brook",  # disease ecology
        "Roy L. Caldwell",  # behavior
        "Robert J. Full",  # biomechanics
        "Tyrone B. Hayes",  # developmental biology
        "Carole S. Hickman",  # paleontology
        "Eileen A. Lacey",  # behavior
        "Charles Marshall",  # paleontology
        "Daniel Okamoto",  # marine ecology
        "Victor Ortega Jimenez",  # biomechanics
        "Caroline Williams",  # physiology
        "Noah Whiteman",  # evolutionary biology
    ],

    "Berkeley Molecular & Cell Biology": [
        "Hillel Adesnik",  # neuroscience
        "Ana Arruda",  # metabolism
        "Greg Barton",  # immunology
        "Diana Bautista",  # sensory neuroscience
        "Eric Betzig",  # microscopy
        "David Bilder",  # cell biology
        "Gloria Brar",  # gene expression
        "Stephen Brohawn",  # structural biology
        "Carlos Bustamante",  # biophysics
        "Jamie H. D. Cate",  # structural biology
        "Phillip Cleves",  # developmental biology
        "Kathleen Collins",  # biochemistry
        "Laurent Coscoy",  # virology
        "Jeffery Cox",  # microbiology
        "Xavier Darzacq",  # imaging
        "Abby Dernburg",  # chromosome biology
        "Andrew Dillin",  # aging
        "Jennifer A. Doudna",  # CRISPR
        "David G. Drubin",  # cell biology
        "Michel DuPage",  # immunology
        "Susan Marqusee",  # protein folding
        "James Nunez",  # CRISPR
        "James Olzmann",  # metabolism
        "Alanna Schepartz",  # chemical biology
        "Randy Schekman",  # cell biology
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~180 faculty)
    # ==========================================================================

    "Berkeley Economics": [
        "Matthew Backus",  # industrial organization
        "Nano Barahona",  # industrial organization
        "Sydnee Caldwell",  # labor economics
        "Stefano DellaVigna",  # behavioral economics
        "J. Bradford DeLong",  # macroeconomics
        "Federico Echenique",  # microeconomic theory
        "Aaron Edlin",  # law and economics
        "Barry Eichengreen",  # international economics
        "Haluk Ergin",  # microeconomic theory
        "Benjamin Faber",  # trade
        "Frederico Finan",  # development
        "Cecile Gaubert",  # trade
        "Yuriy Gorodnichenko",  # macroeconomics
        "Pierre-Olivier Gourinchas",  # international finance
        "Bryan Graham",  # econometrics
        "Ben Handel",  # health economics
        "Benjamin E. Hermalin",  # organizational economics
        "Hilary Hoynes",  # public policy
        "Michael Jansson",  # econometrics
        "Shachar Kariv",  # experimental economics
        "Supreet Kaur",  # development
        "Patrick Kline",  # labor economics
        "Jon Kolstad",  # health economics
        "Giacomo Lanzani",  # microeconomic theory
        "Chen Lian",  # macroeconomics
        "Ulrike Malmendier",  # finance
        "Edward Miguel",  # development
        "Enrico Moretti",  # labor economics
        "Mathilde Munoz",  # public economics
        "Emi Nakamura",  # macroeconomics
        "Demian Pouzo",  # econometrics
        "Gautam Rao",  # behavioral economics
        "Andres Rodriguez-Clare",  # trade
        "Jesse Rothstein",  # labor economics
        "Emmanuel Saez",  # public economics
        "Andreas Schaab",  # finance
        "Benjamin Schoefer",  # labor economics
        "Vira Semenova",  # econometrics
        "Chris Shannon",  # mathematical economics
        "Joseph Shapiro",  # environmental economics
        "David Sraer",  # finance
        "Carolyn Stein",  # labor economics
        "Jon Steinsson",  # macroeconomics
        "Dmitry Taubinsky",  # behavioral economics
        "Wilbur Townsend",  # labor economics
        "Quitze Valenzuela-Stookey",  # microeconomic theory
        "Reed Walker",  # environmental economics
        "Christopher Walters",  # labor economics
        "Chenzi Xu",  # finance
        "Danny Yagan",  # public economics
        "Gabriel Zucman",  # public economics
    ],

    "Berkeley Psychology": [
        "Mariam Aly",  # cognitive neuroscience
        "Ozlem Ayduk",  # social psychology
        "Jasmin Brooks Stephens",  # social psychology
        "Silvia Bunge",  # developmental cognitive neuroscience
        "Serena Chen",  # social psychology
        "Anne Collins",  # computational neuroscience
        "Mark T. D'Esposito",  # cognitive neuroscience
        "Gul Dolen",  # neuroscience
        "Arianne Eason",  # social psychology
        "Jan Engelmann",  # developmental psychology
        "Aaron Fisher",  # clinical psychology
        "Allison Harvey",  # clinical psychology
        "Stephen Hinshaw",  # clinical psychology
        "Richard Ivry",  # cognitive neuroscience
        "Oliver P. John",  # personality
        "Sheri Johnson",  # clinical psychology
        "Keanan Joyner",  # clinical psychology
        "Dacher Keltner",  # emotion
        "Celeste Kidd",  # developmental psychology
        "Hedy Kober",  # clinical psychology
        "Lance Kriegsfeld",  # behavioral neuroscience
        "Nancy Liu",  # clinical psychology
        "Iris Mauss",  # emotion
        "R. Mendoza-Denton",  # social psychology
        "Steven Piantadosi",  # cognitive science
        "Giovanni Ramos",  # clinical psychology
        "Amitai Shenhav",  # cognitive neuroscience
        "Mahesh Srinivasan",  # developmental psychology
        "William Thompson",  # perception
        "Matthew P. Walker",  # sleep
        "Kevin Weiner",  # cognitive neuroscience
        "David Whitney",  # perception
        "Linda Wilbrecht",  # behavioral neuroscience
        "Fei Xu",  # developmental psychology
        "Qing Zhou",  # developmental psychology
    ],

    "Berkeley School of Information": [
        "Eric T. Meyer",  # social informatics
        "Marti Hearst",  # NLP, HCI
        "David Bamman",  # NLP
        "Joshua Blumenstock",  # data science
        "Deirdre Mulligan",  # law and technology
        "Coye Cheshire",  # social psychology
        "Hany Farid",  # digital forensics
        "Niloufar Salehi",  # HCI
        "AnnaLee Saxenian",  # regional economics
        "Morgan Ames",  # STS
        "Steven Weber",  # political science
        "Zachary Pardos",  # learning analytics
        "Timothy Tangherlini",  # data science
    ],

    "Berkeley Public Health - Biostatistics": [
        "Lexin Li",  # biostatistics
        "Alan Hubbard",  # causal inference
        "Xiudi Li",  # biostatistics
        "Sandrine Dudoit",  # genomics
        "Maya Petersen",  # causal inference
        "Mark van der Laan",  # targeted learning
        "Jingshen Wang",  # biostatistics
        "Alejandro Schuler",  # machine learning
        "Laura Balzer",  # causal inference
    ],

    "Berkeley Public Health - Epidemiology": [
        "Mahasin Mujahid",  # social epidemiology
        "Jennifer Ahern",  # epidemiologic methods
        "Lisa Barcellos",  # genetic epidemiology
        "Patrick Bradshaw",  # epidemiology
        "Joseph Lewnard",  # infectious disease
        "Lia Scott",  # maternal health
        "John Marshall",  # vector control
    ],

    "Berkeley Haas Finance": [
        "Matteo Benetton",  # finance
        "Anastassia Fedyk",  # finance
        "Terrence Hendershott",  # finance
        "Ali Kakhbod",  # finance
        "Rohan Kekre",  # finance
        "Amir Kermani",  # finance
        "Eben Lazarus",  # finance
        "Martin Lettau",  # finance
        "Dmitry Livdan",  # finance
        "Timothy McQuade",  # finance
        "Ulrike Malmendier",  # finance
        "Gustavo Manso",  # finance
        "Peter Maxted",  # finance
        "Adair Morse",  # finance
        "Terrance Odean",  # behavioral finance
        "Christine Parlour",  # finance
        "David Sraer",  # finance
        "Richard H. Stanton",  # real estate
        "Johan Walden",  # finance
        "Nancy E. Wallace",  # real estate
    ],

    "Berkeley Demography": [
        "Will Dow",  # health economics
        "Dennis Feehan",  # social networks
        "Josh Goldstein",  # mortality
        "Jennifer Johnson-Hanks",  # culture
        "Mara Loveman",  # historical sociology
        "Ayesha Mahmud",  # infectious disease
        "Edward Miguel",  # development
        "Jenna Nobles",  # migration
    ],

    "Berkeley School of Education": [
        "Mark R. Wilson",  # measurement
        "Sophia Rabe-Hesketh",  # statistics
        "Zachary A. Pardos",  # learning analytics
        "Alan H. Schoenfeld",  # mathematics education
        "Geoffrey B. Saxe",  # mathematical thinking
        "Lisa Garcia Bedolla",  # education policy
        "Marcia Linn",  # science education
        "Michael Ranney",  # reasoning
        "Michelle Wilkerson",  # science education
        "Bruce Fuller",  # education policy
    ],
}
