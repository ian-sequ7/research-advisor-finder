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
        "Alexei (Alyosha) Efros",  # computer vision
        "Armando Fox",  # software engineering
        "Ken Goldberg",  # robotics
        "Shafi Goldwasser",  # cryptography
        "Venkatesan Guruswami",  # algorithms
        "Ali Javey",  # nanoelectronics
        "Dan Klein",  # natural language processing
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
        "Björn Hartmann",  # HCI
        "Jason Lee",  # machine learning
        "Sergey Levine",  # robotics, deep learning
        "Giuseppe Loianno",  # robotics
        "Rikky Muller",  # neural engineering
        "Pierluigi Nuzzo",  # embedded systems
        "Aditya Parameswaran",  # databases
        "Raluca Ada Popa",  # security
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
        "Alane Suhr",  # NLP
        "Grigory Tikhomirov",  # synthetic biology
        "Allon Wagner",  # computational biology
        "John Wright",  # signal processing
        "Mengjie Yu",  # photonics
        "Behcet Acikmese",  # on the department page (Jan 2027)
        "Carmen Amo Alonso",  # on the department page (Jan 2027)
        "Jennifer Chayes",  # on the department page (Jan 2027)
        "Victoria Coleman",  # on the department page (Jan 2027)
        "Steven Conolly",  # on the department page (Jan 2027)
        "Dylan Foster",  # on the department page (Jan 2027)
        "Sanjam Garg",  # on the department page (Jan 2027)
        "Nika Haghtalab",  # on the department page (Jan 2027)
        "Marti Hearst",  # on the department page (Jan 2027)
        "Rishabh Iyer",  # on the department page (Jan 2027)
        "YoungJu Jo",  # on the department page (Jan 2027)
        "Anthony D. Joseph",  # on the department page (Jan 2027)
        "Boubacar Kanté",  # on the department page (Jan 2027)
        "Sagar Karandikar",  # on the department page (Jan 2027)
        "Jennifer Listgarten",  # on the department page (Jan 2027)
        "Chunlei Liu",  # on the department page (Jan 2027)
        "Michael Lustig",  # on the department page (Jan 2027)
        "Kater Murch",  # on the department page (Jan 2027)
        "Jelani Nelson",  # on the department page (Jan 2027)
        "Eric Paulos",  # on the department page (Jan 2027)
        "Amy Pavel",  # on the department page (Jan 2027)
        "Emma Pierson",  # on the department page (Jan 2027)
        "Satish Rao",  # on the department page (Jan 2027)
        "Sylvia Ratnasamy",  # on the department page (Jan 2027)
        "Jonathan Shewchuk",  # on the department page (Jan 2027)
        "Irfan Siddiqi",  # on the department page (Jan 2027)
        "Alistair Sinclair",  # on the department page (Jan 2027)
        "Max Willsey",  # on the department page (Jan 2027)
        "Qian Xu",  # on the department page (Jan 2027)
    ],
    "Berkeley Mechanical Engineering": [
        "M. Reza Alam",  # ocean engineering
        "Francesco Borrelli",  # control systems
        "Van P. Carey",  # thermal systems
        "Chris Dames",  # heat transfer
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
        "Simo Mäkiharju",  # fluid mechanics
        "Sara McMains",  # manufacturing
        "Negar Mehr",  # control, robotics
        "Mohammad R. K. Mofrad",  # biomechanics
        "Mark W. Mueller",  # drones, control
        "Grace D. O'Connell",  # biomechanics
        "Oliver M. O'Reilly",  # dynamics
        "Panayiotis Papadopoulos",  # mechanics
        "Kameshwar Poolla",  # control
        "Lisa Pruitt",  # biomaterials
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
        "Behçet Açıkmeşe",  # on the department page (Jan 2027)
        "Salvador Rey Gomez",  # on the department page (Jan 2027)
        "Deepak Krishnamurthy",  # on the department page (Jan 2027)
        "Emily Miller",  # on the department page (Jan 2027)
        "Michael D. Sangid",  # on the department page (Jan 2027)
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
        "Cynthia Gerlein-Safdi",  # hydrology
        "Allen Goldstein",  # atmospheric chemistry
        "Marta Gonzalez",  # urban mobility
        "Sanjay Govindjee",  # mechanics
        "Robert Harley",  # air quality
        "Arpad Horvath",  # sustainability
        "Cesunica Ivey",  # air quality
        "Khalid M. Mosalam",  # earthquake engineering
        "Scott Moura",  # energy systems
        "Kara L. Nelson",  # water
        "Eyitayo Ademola Opabola",  # structures
        "Amy Pickering",  # water, health
        "James W. Rector",  # geophysics
        "Stefano Schiavon",  # building science
        "David L. Sedlak",  # water treatment
        "Raja Sengupta",  # transportation
        "Kenichi Soga",  # geotechnical
        "Mark Stacey",  # environmental fluid mechanics
        "Iris D. Tommelein",  # construction
        "Evan A. Variano",  # environmental fluid mechanics
        "Joan Walker",  # transportation
        "Ziqi Wang",  # machine learning
        "Manxi Wu",  # transportation
        "Dimitrios Zekkos",  # geotechnical
        "Franco Zunino",  # materials
        "Mark Hansen",  # on the department page (Jan 2027)
        "Vedhus Hoskere",  # on the department page (Jan 2027)
        "Dimitrios Konstantinidis",  # on the department page (Jan 2027)
        "Krishna Kumar",  # on the department page (Jan 2027)
        "Shaofan Li",  # on the department page (Jan 2027)
        "Baoxia Mi",  # on the department page (Jan 2027)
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
        "Babak Vajdi Hokmabad",  # on the department page (Jan 2027)
    ],
    "Berkeley Materials Science & Engineering": [
        "Zakaria Al Balushi",  # 2D materials
        "Mark Asta",  # computational materials
        "Gerbrand Ceder",  # batteries
        "Daryl Chrzan",  # materials theory
        "Oscar Dubon",  # semiconductors
        "Kevin Healy",  # biomaterials
        "Jiyun Kang",  # catalysis
        "Scott McCormack",  # high-temperature materials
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
        "Chenyang Zhong",  # on the department page (Jan 2027)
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
        "Sunčica Čanić",  # PDEs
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
        "Antonio Montalbán",  # logic
        "David Nadler",  # representation theory
        "Sung-Jin Oh",  # PDEs
        "Martin Olsson",  # algebraic geometry
        "Per-Olof Persson",  # numerical analysis
        "Fraydoun Rezakhanlou",  # probability
        "Thomas Scanlon",  # logic
        "Vera Serganova",  # representation theory
        "James A. Sethian",  # computational math
        "Chris Shannon",  # mathematical economics
        "Vivek Shende",  # geometry
        "Sug Woo Shin",  # number theory
        "Nikhil Srivastava",  # algorithms
        "Yunqing Tang",  # number theory
        "Daniel Tataru",  # PDEs
        "Constantin Teleman",  # topology
        "Dan-Virgil Voiculescu",  # operator algebras
        "Katrin Wehrheim",  # symplectic geometry
        "Jon Wilkening",  # numerical analysis
        "Mariusz Wodzicki",  # K-theory
        "Ruixiang Zhang",  # number theory
        "Maciej Zworski",  # spectral theory
        "Richard Bamler",  # on the department page (Jan 2027)
        "Aaron Calderon",  # on the department page (Jan 2027)
        "Christian Gaetz",  # on the department page (Jan 2027)
        "Olga Holtz",  # on the department page (Jan 2027)
        "Srivatsav Kunnawalkam Elayavalli",  # on the department page (Jan 2027)
        "Hannah K. Larson",  # on the department page (Jan 2027)
        "Franziska Weber",  # on the department page (Jan 2027)
        "Kevin Yang",  # on the department page (Jan 2027)
    ],
    "Berkeley Statistics": [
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
        "Fernando Pérez",  # scientific computing
        "Sam Pimentel",  # causal inference
        "Elizabeth Purdom",  # bioinformatics
        "Alistair Sinclair",  # algorithms
        "Yun S. Song",  # computational biology
        "Ryan Tibshirani",  # machine learning
        "Mark van der Laan",  # biostatistics
        "Bin Yu",  # machine learning
        "Nikita Zhivotovskiy",  # learning theory
        "Jingfeng Wu",  # on the department page (Jan 2027)
        "Kevin Yang",  # on the department page (Jan 2027)
    ],
    "Berkeley Physics": [
        "Mina Aganagic",  # string theory
        "Ehud Altman",  # condensed matter
        "James Analytis",  # condensed matter
        "Stuart Bale",  # space physics
        "Eric Betzig",  # microscopy
        "Raphael Bousso",  # cosmology
        "Raúl Briceño",  # nuclear theory
        "Carlos Bustamante",  # biophysics
        "Yuan Cao",  # 2D materials
        "Michael Crommie",  # nanoscience
        "Michael DeWeese",  # neuroscience
        "Ori Ganor",  # string theory
        "Joel Moore",  # condensed matter
        "Holger Mueller",  # atomic physics
        "Saul Perlmutter",  # cosmology
        "Benjamin Safdi",  # particle theory
        "Chiara Salemi",  # dark matter
        "Uros Seljak",  # cosmology
        "Irfan Siddiqi",  # quantum computing
        "Alp Sipahigil",  # quantum optics
        "Dan M. Stamper-Kurn",  # atomic physics
        "Aziza Suleymanzade",  # quantum optics
        "Gabriel Orebi Gann",  # on the department page (Jan 2027)
        "Hernan Garcia",  # on the department page (Jan 2027)
        "Naomi Ginsberg",  # on the department page (Jan 2027)
        "Heather Gray",  # on the department page (Jan 2027)
        "Hartmut Haeffner",  # on the department page (Jan 2027)
        "Oskar Hallatschek",  # on the department page (Jan 2027)
        "William Holzapfel",  # on the department page (Jan 2027)
        "Luca Victor Iliesiu",  # on the department page (Jan 2027)
        "Barbara Jacak",  # on the department page (Jan 2027)
        "Na Ji",  # on the department page (Jan 2027)
        "Steven Kahn",  # on the department page (Jan 2027)
        "Dan Kasen",  # on the department page (Jan 2027)
        "Shimon Kolkowitz",  # on the department page (Jan 2027)
        "Yury Kolomensky",  # on the department page (Jan 2027)
        "Ethan Lake",  # on the department page (Jan 2027)
        "Alessandra Lanzara",  # on the department page (Jan 2027)
        "Adrian Lee",  # on the department page (Jan 2027)
        "Dung-Hai Lee",  # on the department page (Jan 2027)
        "Stephen Leone",  # on the department page (Jan 2027)
        "Harry Levine",  # on the department page (Jan 2027)
        "Chung-Pei Ma",  # on the department page (Jan 2027)
        "Eric Y. Ma",  # on the department page (Jan 2027)
        "Raffaella Margutti",  # on the department page (Jan 2027)
        "Daniel McKinsey",  # on the department page (Jan 2027)
        "Hitoshi Murayama",  # on the department page (Jan 2027)
        "Kater Murch",  # on the department page (Jan 2027)
        "Jeffrey Neaton",  # on the department page (Jan 2027)
        "Yasunori Nomura",  # on the department page (Jan 2027)
        "Joseph Orenstein",  # on the department page (Jan 2027)
        "Geoff Penington",  # on the department page (Jan 2027)
        "Matt C. Pyle",  # on the department page (Jan 2027)
        "Zi Qiang Qiu",  # on the department page (Jan 2027)
        "R. Ramesh",  # on the department page (Jan 2027)
        "Daniel Rokhsar",  # on the department page (Jan 2027)
        "Feng Wang",  # on the department page (Jan 2027)
        "Haichen Wang",  # on the department page (Jan 2027)
        "Martin White",  # on the department page (Jan 2027)
        "Victoria Xu",  # on the department page (Jan 2027)
        "Ahmet Yildiz",  # on the department page (Jan 2027)
        "Mike Zaletel",  # on the department page (Jan 2027)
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
        "Alexandra Brown",  # on the department page (Jan 2027)
        "Tatyana Polenova",  # on the department page (Jan 2027)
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
        "Jill F. Banfield",  # geomicrobiology
        "Kristie A. Boering",  # atmospheric chemistry
        "William Boos",  # climate dynamics
        "Roland Burgmann",  # tectonics
        "Eugene Chiang",  # planetary science
        "Ronald Cohen",  # atmospheric chemistry
        "William Collins",  # climate modeling
        "Kurt Cuffey",  # glaciology
        "Madison Douglas",  # seismology
        "Douglas Dreger",  # seismology
        "Bethanie Edwards",  # geochemistry
        "Lindy Elkins-Tanton",  # planetary science
        "Inez Fung",  # climate
        "Raymond Jeanloz",  # high pressure
        "Francis Macdonald",  # stratigraphy
        "Michael Manga",  # geophysics
        "Burkhard Militzer",  # planetary interiors
        "James Rector",  # geophysics
        "Mark Richards",  # geodynamics
        "David Romps",  # atmospheric science
        "David Shuster",  # geochemistry
        "Daniel Stolper",  # geochemistry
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
        "Tyrone B. Hayes",  # developmental biology
        "Eileen A. Lacey",  # behavior
        "Charles Marshall",  # paleontology
        "Daniel Okamoto",  # marine ecology
        "Víctor Ortega Jiménez",  # biomechanics
        "Caroline Williams",  # physiology
        "Noah Whiteman",  # evolutionary biology
        "George A. Brooks",  # on the department page (Jan 2027)
        "Todd E. Dawson",  # on the department page (Jan 2027)
        "Robert Dudley",  # on the department page (Jan 2027)
        "Michael B. Eisen",  # on the department page (Jan 2027)
        "Moisés Expósito-Alonso",  # on the department page (Jan 2027)
        "Paul V.A. Fine",  # on the department page (Jan 2027)
        "Seth Finnegan",  # on the department page (Jan 2027)
        "John Huelsenbeck",  # on the department page (Jan 2027)
        "Daniela Kaufer",  # on the department page (Jan 2027)
        "Sarah Kocher",  # on the department page (Jan 2027)
        "Britt Koskella",  # on the department page (Jan 2027)
        "Cindy Looy",  # on the department page (Jan 2027)
        "Christopher Martin",  # on the department page (Jan 2027)
        "Jimmy A. McGuire",  # on the department page (Jan 2027)
        "Michael Nachman",  # on the department page (Jan 2027)
        "Rasmus Nielsen",  # on the department page (Jan 2027)
        "Onja Razafindratsima",  # on the department page (Jan 2027)
        "Michael Shapira",  # on the department page (Jan 2027)
        "Tierra Smiley Evans",  # on the department page (Jan 2027)
        "Peter Sudmant",  # on the department page (Jan 2027)
        "Rebecca Tarvin",  # on the department page (Jan 2027)
        "Frederic Theunissen",  # on the department page (Jan 2027)
        "Jack Tseng",  # on the department page (Jan 2027)
        "José Pablo Vázquez-Medina",  # on the department page (Jan 2027)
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
        "James Nuñez",  # CRISPR
        "James Olzmann",  # metabolism
        "Alanna Schepartz",  # chemical biology
        "Randy Schekman",  # cell biology
        "Helen Bateup",  # on the department page (Jan 2027)
        "Michael B. Eisen",  # on the department page (Jan 2027)
        "Marla Feller",  # on the department page (Jan 2027)
        "John G. Flannery",  # on the department page (Jan 2027)
        "Meng-meng Fu",  # on the department page (Jan 2027)
        "Hernan G. Garcia",  # on the department page (Jan 2027)
        "Britt Glaunsinger",  # on the department page (Jan 2027)
        "Andrea Gomez",  # on the department page (Jan 2027)
        "Iswar Hariharan",  # on the department page (Jan 2027)
        "Richard Harland",  # on the department page (Jan 2027)
        "Lin He",  # on the department page (Jan 2027)
        "Rebecca Heald",  # on the department page (Jan 2027)
        "Dirk Hockemeyer",  # on the department page (Jan 2027)
        "James Hurley",  # on the department page (Jan 2027)
        "Nicholas Ingolia",  # on the department page (Jan 2027)
        "Ehud Isacoff",  # on the department page (Jan 2027)
        "Gary Karpen",  # on the department page (Jan 2027)
        "Nicole King",  # on the department page (Jan 2027)
        "Richard H. Kramer",  # on the department page (Jan 2027)
        "Samantha Lewis",  # on the department page (Jan 2027)
        "Bronwyn Lucas",  # on the department page (Jan 2027)
        "Ellen Lumpkin",  # on the department page (Jan 2027)
        "Kunxin Luo",  # on the department page (Jan 2027)
        "Thomas Mann",  # on the department page (Jan 2027)
        "Megan Martik",  # on the department page (Jan 2027)
        "Andreas Martin",  # on the department page (Jan 2027)
        "Sabeeha Merchant",  # on the department page (Jan 2027)
        "Tycho Mevissen",  # on the department page (Jan 2027)
        "Barbara Meyer",  # on the department page (Jan 2027)
        "Craig T. Miller",  # on the department page (Jan 2027)
        "Evan Miller",  # on the department page (Jan 2027)
        "Priya Moorjani",  # on the department page (Jan 2027)
        "Ahmad Nabhan",  # on the department page (Jan 2027)
        "Dipti Nayak",  # on the department page (Jan 2027)
        "Eva Nogales",  # on the department page (Jan 2027)
        "Daniel K. Nomura",  # on the department page (Jan 2027)
        "Molly Ohainle",  # on the department page (Jan 2027)
        "Eunyong Park",  # on the department page (Jan 2027)
        "Daniel Portnoy",  # on the department page (Jan 2027)
        "Michael Rape",  # on the department page (Jan 2027)
        "Donald Rio",  # on the department page (Jan 2027)
        "Ellen Robey",  # on the department page (Jan 2027)
        "Daniel S. Rokhsar",  # on the department page (Jan 2027)
        "David Savage",  # on the department page (Jan 2027)
        "Robert Saxton",  # on the department page (Jan 2027)
        "David Schaffer",  # on the department page (Jan 2027)
        "Sarah A. Stanley",  # on the department page (Jan 2027)
        "Ian Swinburne",  # on the department page (Jan 2027)
        "Robert Tjian",  # on the department page (Jan 2027)
        "Elçin Ünal",  # on the department page (Jan 2027)
        "Fyodor Urnov",  # on the department page (Jan 2027)
        "Russell Vance",  # on the department page (Jan 2027)
        "Allon Wagner",  # on the department page (Jan 2027)
        "Michael Ward",  # on the department page (Jan 2027)
        "Matthew Welch",  # on the department page (Jan 2027)
        "Noah Whiteman",  # on the department page (Jan 2027)
        "Ahmet Yildiz",  # on the department page (Jan 2027)
        "Roberto Zoncu",  # on the department page (Jan 2027)
    ],
    # ==========================================================================
    # SOCIAL SCIENCES (~180 faculty)
    # ==========================================================================
    "Berkeley Economics": [
        "Matthew Backus",  # industrial organization
        "Nano Barahona",  # industrial organization
        "Sydnee Caldwell",  # labor economics
        "Stefano DellaVigna",  # behavioral economics
        "Federico Echenique",  # microeconomic theory
        "Aaron Edlin",  # law and economics
        "Barry Eichengreen",  # international economics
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
        "Andrés Rodríguez-Clare",  # trade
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
        "Quitzé Valenzuela-Stookey",  # microeconomic theory
        "Reed Walker",  # environmental economics
        "Christopher Walters",  # labor economics
        "Chenzi Xu",  # finance
        "Danny Yagan",  # public economics
        "Gabriel Zucman",  # public economics
        "Nina Buchmann",  # on the department page (Jan 2027)
        "Federico Crippa",  # on the department page (Jan 2027)
        "Nicolas Longuet-Marx",  # on the department page (Jan 2027)
        "Garima Sharma",  # on the department page (Jan 2027)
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
        "Marina Dubova",  # on the department page (Jan 2027)
        "Manuel Galvan",  # on the department page (Jan 2027)
        "Daniel DongWon Oh",  # on the department page (Jan 2027)
    ],
    "Berkeley School of Information": [
        "Eric T. Meyer",  # social informatics
        "Marti Hearst",  # NLP, HCI
        "David Bamman",  # NLP
        "Joshua Blumenstock",  # data science
        "Deirdre Mulligan",  # law and technology
        "Coye Cheshire",  # social psychology
        "Niloufar Salehi",  # HCI
        "Timothy Tangherlini",  # data science
        "John Chuang",  # on the department page (Jan 2027)
        "Diag Davenport",  # on the department page (Jan 2027)
        "Sayash Kapoor",  # on the department page (Jan 2027)
        "Kate Metcalf",  # on the department page (Jan 2027)
        "Kimiko Ryokai",  # on the department page (Jan 2027)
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
        "Amani Nuru-Jeter",  # on the department page (Jan 2027)
        "Leonardo Martinez",  # on the department page (Jan 2027)
        "Maya Petersen",  # on the department page (Jan 2027)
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
        "Mara Loveman",  # historical sociology
        "Ayesha Mahmud",  # infectious disease
        "Edward Miguel",  # development
        "Jenna Nobles",  # migration
    ],
    "Berkeley School of Education": [
        "Mark R. Wilson",  # measurement
        "Sophia Rabe-Hesketh",  # statistics
        "Zachary A. Pardos",  # learning analytics
        "Lisa García Bedolla",  # education policy
        "Marcia Linn",  # science education
        "Michelle Wilkerson",  # science education
        "Dor Abrahamson",  # on the department page (Jan 2027)
        "Travis J. Bristol",  # on the department page (Jan 2027)
        "Jennifer Ann Delaney",  # on the department page (Jan 2027)
        "Glynda A. Hull",  # on the department page (Jan 2027)
        "Zeus Leonardo",  # on the department page (Jan 2027)
        "Jabari Mahiri",  # on the department page (Jan 2027)
        "Laura Sterponi",  # on the department page (Jan 2027)
        "Elliot Turiel",  # on the department page (Jan 2027)
        "Michelle D. Young",  # on the department page (Jan 2027)
        "Patricia Baquedano-López",  # on the department page (Jan 2027)
        "Tolani Britton",  # on the department page (Jan 2027)
        "Anne E. Cunningham",  # on the department page (Jan 2027)
        "Kris Gutiérrez",  # on the department page (Jan 2027)
        "Kourtney Kawano",  # on the department page (Jan 2027)
        "Dana Miller-Cotto",  # on the department page (Jan 2027)
        "Janelle Scott",  # on the department page (Jan 2027)
        "Jose Eos Trinidad",  # on the department page (Jan 2027)
        "Frank C. Worrell",  # on the department page (Jan 2027)
        "Maggie Chan",  # on the department page (Jan 2027)
        "Cati V. de los Ríos",  # on the department page (Jan 2027)
        "Gina Garcia",  # on the department page (Jan 2027)
        "Kristin Keane",  # on the department page (Jan 2027)
        "Thomas M. Philip",  # on the department page (Jan 2027)
        "Tesha Sengupta-Irving",  # on the department page (Jan 2027)
        "Tina Trujillo",  # on the department page (Jan 2027)
    ],
    # =============================================================================
    # MORE DEPARTMENTS (Jan 2027, from department pages and the UC catalogs)
    # =============================================================================
    "Berkeley English": [
        "Oliver Arnold",
        "Farah Bakaari",
        "Sukanya Banerjee",
        "Stephen M. Best",
        "C. D. Blanton",
        "Raúl Coronado",
        "John Alba Cutler",
        "Mark Danner",
        "Kathleen Donegan",
        "Ian Duncan",
        "Nadia Ellis",
        "Eric Falci",
        "Catherine Flynn",
        "Anne-Lise François",
        "Joshua Gang",
        "Mark Goble",
        "Amanda Jo Goldstein",
        "Kevis Goodman",
        "Sara Guyer",
        "Kristin Hanson",
        "Cathy Park Hong",
        "Donna V. Jones",
        "David Landreth",
        "Celeste Langan",
        "Grace Lavery",
        "Steven S. Lee",
        "Andrew Way Leong",
        "Alexandra Lossada",
        "Shu-han Luo",
        "Colleen Lye",
        "Tadiwa Madenga",
        "David Marno",
        "Fiona McFarlane",
        "Jennifer Miller",
        "Maura Nolan",
        "Geoffrey G. O'Brien",
        "Beth Piatote",
        "Joanna M Picciotto",
        "Kent Puckett",
        "Poulomi Saha",
        "Scott Saul",
        "Solmaz Sharif",
        "Katherine Snyder",
        "Janet Sorensen",
        "Elisa Tamarkin",
        "James Grantham Turner",
        "Bryan Wagner",
        "Dora Zhang",
    ],
    "Berkeley History": [
        "Diliana Angelova",
        "Janaki Bakhle",
        "Andrew E. Barshay",
        "Mark Brilliant",
        "Dmitri Brown",
        "Cathryn Carson",
        "John Connelly",
        "Thomas James Dandelet",
        "Brian DeLay",
        "Dzovinar Derderian",
        "Sandra Eder",
        "John M. Efron",
        "Susanna Elm",
        "Puck Engman",
        "Victoria Frede",
        "Bruce S. Hall",
        "David Henkin",
        "Rebecca Herman",
        "Carla Hesse",
        "Hidetaka Hirota",
        "Stefan-Ludwig Hoffmann",
        "Trevor Jackson",
        "Stephanie E. Jones-Rogers",
        "Abhishek Kaicker",
        "Ethan Katz",
        "H. Yumi Kim",
        "Emily Mackil",
        "Ussama Makdisi",
        "Maria Mavroudi",
        "Massimo Mazzotti",
        "Rebecca M. McLennan",
        "Maureen C. Miller",
        "Carlos F. Noreña",
        "Dylan C. Penningroth",
        "Bernadette Pérez",
        "Christine Philliou",
        "Rebekah Ramsay",
        "Caitlin C. Rosenthal",
        "Jaime Sánchez, Jr.",
        "Daniel Sargent",
        "Elena A. Schneider",
        "Ethan H. Shagan",
        "Jonathan Sheehan",
        "Matthew Shutzer",
        "Ronit Y. Stahl",
        "Nicolas Tackett",
        "Stacey Van Vleet",
        "Wen-hsin Yeh",
        "Hannah Zeavin",
        "Peter B. Zinoman",
    ],
    "Berkeley Political Science": [
        "Vinod Aggarwal",
        "Christopher Ansell",
        "Sarah Anzia",
        "Kirk Bansak",
        "Mark Bevir",
        "Henry Brady",
        "Robert Braun",
        "David Broockman",
        "Ryan Brutger",
        "Jennifer Bussell",
        "Daniela Cammack",
        "Pradeep K Chhibber",
        "Amanda Clayton",
        "Ernesto Dal Bo",
        "Thad Dunning",
        "M. Steven Fish",
        "Sean Gailmard",
        "Erin Hartman",
        "Ron Hassner",
        "Kinch Hoekstra",
        "Susan Hyde",
        "Desmond Jagmohan",
        "Marika Landau-Wells",
        "Daniel Lee",
        "Gabriel Lenz",
        "Amy Lerman",
        "Jonah Levy",
        "Andrew Little",
        "Xiaobo Lü",
        "Michaela Mattes",
        "Cecilia Hyunjung Mo",
        "Rebecca Perlman",
        "Paul Pierson",
        "Alison Post",
        "Hunter Rendleman",
        "Eric Schickler",
        "Hillel David Soifer",
        "Anna Stilz",
        "Scott Straus",
        "Robert Van Houweling",
        "Steven Vogel",
        "Omar Wasow",
        "Martha Wilfahrt",
        "Jason Wittenberg",
        "Stephanie Zonszein",
    ],
    "Berkeley Sociology": [
        "Robert Braun",
        "Eliza Brown",
        "Stephanie L Canizales",
        "Daniel Aldana Cohen",
        "Christina J. Cross",
        "Luis Flores",
        "Marion Fourcade",
        "Cybelle Fox",
        "Ricarda Hammer",
        "David J. Harding",
        "Kristen Harknett",
        "Heather A. Haveman",
        "Jennifer Johnson-Hanks",
        "Danya Lagos",
        "Armando Lara-Millan",
        "John Lie",
        "Jeffrey W. Lockhart",
        "Yan Long",
        "Mara Loveman",
        "Reuben Jonathan Miller",
        "G Cristina Mora",
        "Ekédi Mpondo-Dika",
        "Katherine Newman",
        "Trond Petersen",
        "Raka Ray",
        "Dylan John Riley",
        "Michael Rodríguez-Muñiz",
        "Areej Sabbagh-Khoury",
        "Cihan Tugal",
        "Loïc Wacquant",
    ],
    "Berkeley Anthropology": [
        "Sabrina C. Agarwal",
        "Sewasew Haileselassie Assefa",
        "Charles L. Briggs",
        "Lawrence Cohen",
        "Mariane C. Ferme",
        "Daniel Fisher",
        "Daena Funahashi",
        "Junko Habu",
        "William F. Hanks",
        "Cori Hayden",
        "Charles Hirschkind",
        "James Holston",
        "Randeep Singh Hothi",
        "Andrew Wooyoung Kim",
        "Nicholas Laluk",
        "John Lindo",
        "Xin Liu",
        "Lisa Maher",
        "Karen Nakamura",
        "Stefania Pandolfo",
        "Aarti Sethi",
        "Carolyn Smith",
        "Jun Sunseri",
        "Sarah E. Vaughn",
        "William White",
        "Laurie A. Wilkie",
        "Charlotte Williams",
        "Alexei Yurchak",
    ],
    "Berkeley Geography": [
        "Gerónimo Barrera de la Torre",
        "Tianna Bruno",
        "Jeffrey Q. Chambers",
        "Sharad Chari",
        "John Chiang",
        "Charmaine Chua",
        "Kurt Cuffey",
        "Desiree Fields",
        "Emma Fraser",
        "Jake Kosek",
        "Jovan Scott Lewis",
        "Stephanie Pau",
        "Nathan Sayre",
        "Clancy Wilmott",
    ],
    "Berkeley Linguistics": [
        "Gašper Beguš",
        "Isaac L. Bleaman",
        "Amy Rose Deal",
        "Susanne Gahl",
        "Andrew Garrett",
        "Nicole Holliday",
        "Sharon Inkelas",
        "Peter Jenks",
        "Darya Kavitskaya",
        "Lev Michael",
        "Line Mikkelsen",
        "Terry Regier",
        "Hannah Sande",
        "Alan Yu",
    ],
    "Berkeley Philosophy": [
        "Olivia Bailey",
        "John Campbell",
        "Shamik Dasgupta",
        "Johann Frick",
        "Hannah Ginsborg",
        "Verónica Gómez Sánchez",
        "Wesley H. Holliday",
        "Niko Kolodny",
        "Geoffrey Lee",
        "John MacFarlane",
        "Paolo Mancosu",
        "Karin Nisenbaum",
        "Christopher Noble",
        "Alva Noë",
        "Andreja Novakovic",
        "Kristin Primus",
        "Ezra Rubenstein",
        "Lea Schroeder",
        "Daniel Viehoff",
        "R. Jay Wallace",
        "Seth Yalcin",
        "Xueyin (Snow) Zhang",
    ],
    "Berkeley Rhetoric": [
        "David Bates",
        "Pheng Cheah",
        "Marianne Constable",
        "Samera Esmeir",
        "Shannon Jackson",
        "Samiha Khalil",
        "Michael Mascuch",
        "Ramona Naddaff",
        "Fumi Okiji",
        "James I. Porter",
        "Mario Telò",
        "Winnie Wong",
        "Nasser Zakariya",
    ],
    "Berkeley African American Studies": [
        "Brandi Wilkins Catanese",
        "Darlene Dubuisson",
        "Nikki Jones",
        "Micah Khater",
        "G. Ugo Nwokeji",
        "Tianna Paschel",
        "Leigh Raiford",
        "Darieck B. Scott",
        "Ula Y. Taylor",
        "Henry Washington Jr.",
    ],
    "Berkeley Ethnic Studies": [
        "Brandi Bushman",
        "Carolyn Chen",
        "Catherine Ceniza Choy",
        "Keith P. Feldman",
        "Shari Huhndorf",
        "Long Le-Khac",
        "Salar Mameni",
        "Peter Nelson",
        "Lorena Oropeza",
        "Christian Paiz",
        "Laura E. Pérez",
        "Ikaika Ramones",
        "Liliana Rodriguez",
        "Lok Siu",
        "Cheryl Suzack",
        "Khatharya Um",
        "Nicholas Vargas",
        "Michelle Vasquez Ruiz",
        "Vernadette Vicuña Gonzalez",
        "Kathleen Whiteley",
        "Ida Yalzadeh",
    ],
    "Berkeley Gender & Women's Studies": [
        "Paola Bacchetta",
        "Mel Y. Chen",
        "Patrice D. Douglass",
        "Minoo Moallem",
        "Courtney Desiree Morris",
        "Laura C. Nelson",
        "Ianna Hawkins Owen",
        "Leslie Salzinger",
        "Dora Silva Santana",
        "Elora Shehabuddin",
        "Eric Stanley",
    ],
    "Berkeley Art Practice": [
        "Al-An deSouza",
        "Xandra Ibarra",
        "Asma Kazmi",
        "Cathy Lu",
        "Jill Miller",
        "Greg Niemeyer",
        "Luanne Redeye",
        "Brody Reiman",
        "Stephanie Syjuco",
        "Anne Walsh",
    ],
    "Berkeley Ancient Greek & Roman Studies": [
        "Jackie Elliott",
        "Susanna Elm",
        "Grace Erny",
        "Giovanni R. F. (John) Ferrari",
        "Linda Gosner",
        "Todd Hickey",
        "Leslie Kurke",
        "Sherry (Chiayi) Lee",
        "Emily Mackil",
        "Duncan MacRae",
        "Maria Mavroudi",
        "Trevor Murphy",
        "Ellen Oliensis",
        "Nikolaos Papazarkadas",
        "James Porter",
        "Dylan Sailor",
        "Kim Shelton",
        "Mario Telò",
        "Kathleen McCarthy",
    ],
    "Berkeley Comparative Literature": [
        "Mohamed Wajdi Ben Hammed",
        "Karl Britto",
        "Anne-Lise François",
        "Timothy Hampton",
        "Robert Kaufman",
        "Leslie V. Kurke",
        "Niklaus Largier",
        "Michael Lucey",
        "Tadiwa Madenga",
        "Roni Masel",
        "Tom McEnaney",
        "Ramsey McGlazer",
        "Eric Naiman",
        "Ellen Oliensis",
        "Beth Piatote",
        "Miryam Sas",
        "Mario Telò",
        "Sophie Volpp",
        "Dora Zhang",
    ],
    "Berkeley East Asian Languages & Cultures": [
        "Jinsoo An",
        "Robert Ashmore",
        "Mark Blum",
        "Marjorie Burge",
        "Mark Csikszentmihalyi",
        "Jacob Dalton",
        "Andrew F. Jones",
        "Stella Kim",
        "Ling Hon Lam",
        "Dan O'Neill",
        "Kevin Shadel",
        "Robert Sharf",
        "Alan Tansman",
        "Paula Varsano",
        "Sophie Volpp",
        "Jonathan Zwicker",
    ],
    "Berkeley Film & Media": [
        "Nicholas Baer",
        "Weihong Bao",
        "Rizvana Bradley",
        "Natalia Brizuela",
        "Iggy Cortez",
        "Jacob Gaboury",
        "Katerina Korola",
        "Mark Minch-de Leon",
        "Anne Nesbet",
        "Miryam Sas",
        "Nicole Starosielski",
        "Kristen Whissel",
        "Damon Young",
    ],
    "Berkeley French": [
        "Déborah Blocker",
        "Karl A. Britto",
        "William M. Burton",
        "Timothy Hampton",
        "Richard Kern",
        "Michael Lucey",
        "Susan Maslan",
        "Mairi-Louise McLaughlin",
        "Nicholas Paige",
        "Henry Ravenhall",
        "Debarati Sanyal",
        "Soraya Tlatli",
        "Liesl Yamaguchi",
        "Damon R. Young",
    ],
    "Berkeley German": [
        "Nicholas Baer",
        "Hannes Bajohr",
        "Lilla Balint",
        "Jeroen Dewulf",
        "Karen Feldman",
        "Deniz Göktürk",
        "Niklaus Largier",
        "Chenxi Tang",
    ],
    "Berkeley History of Art": [
        "Diliana Angelova",
        "Shiben Banerji",
        "Aglaya Glebova",
        "Darcy Grimaldo Grigsby",
        "Atreyee Gupta",
        "Jun Hu",
        "Lauren Kroiz",
        "Henrike C. Lange",
        "Anneka Lenssen",
        "Margaretta Lovell",
        "Zamansele Nsele",
        "Todd Olson",
        "Juliana Ramírez Herrera",
        "Sugata Ray",
    ],
    "Berkeley Italian Studies": [
        "Akash Kumar",
        "Henrike Christiane Lange",
        "Carlotta Moro",
        "Diego Pirillo",
        "Rhiannon Noel Welch",
    ],
    "Berkeley Music": [
        "Marié Abe",
        "Chris Batterman Cháirez",
        "Edmund Campion",
        "Carmine-Emanuele Cella",
        "James Q. Davies",
        "Lester Hu",
        "Mu-Xuan Lin",
        "Nicholas Mathew",
        "Myra Melford",
        "David Milnes",
        "Ana M. Ochoa Gautier",
        "Andrei Pohorelsky",
        "Juan David Rubio Restrepo",
        "Mary Ann Smart",
        "Matthew Evan Taylor",
        "Ken Ueno",
        "Emily Zazulia",
    ],
    "Berkeley Middle Eastern Languages & Cultures": [
        "Wali Ahmadi",
        "Asad Q. Ahmed",
        "Rama Alhabian",
        "Adam Benkato",
        "Yonatan Binyam",
        "Joseph Cross",
        "Nora Jacobsen Ben Hammed",
        "Rita Lucarelli",
        "Dima Nasser",
        "Rafael Neis",
        "Benjamin W. Porter",
    ],
    "Berkeley Scandinavian": [
        "Kate Heslop",
        "Johan Klingborg",
        "Katie Ritson",
        "Timothy Tangherlini",
        "Jonas Wellendorf",
    ],
    "Berkeley Slavic Languages & Literatures": [
        "Polina Barskova",
        "Luba Golburt",
        "Darya Kavitskaya",
        "Eric Naiman",
        "Anne Nesbet",
        "Djordje Popović",
        "Harsha Ram",
        "Edward Tyerman",
    ],
    "Berkeley South & Southeast Asian Studies": [
        "Lisandro Claudio",
        "Lawrence Cohen",
        "Jacob Dalton",
        "Penny Edwards",
        "Munis D. Faruqui",
        "Vasugi Kailasam",
        "Luther Obrock",
        "Rahul Parson",
        "Raka Ray",
        "Sugata Ray",
        "Sylvia Tiwon",
        "Alexander von Rospatt",
        "Peter Zinoman",
    ],
    "Berkeley Spanish & Portuguese": [
        "Thomaz Amancio",
        "Natalia Brizuela",
        "Daniella Cádiz Bedini",
        "Raúl Coronado",
        "Justin Davidson",
        "Daylet Domínguez",
        "Michael Iarocci",
        "Sarah Lease",
        "Paulina León",
        "Tom McEnaney",
        "Alex Saum-Pascual",
        "Estelle Tarica",
        "Nathaniel Wolfson",
    ],
    "Berkeley Theater, Dance & Performance Studies": [
        "Brandi Wilkins Catanese",
        "Abigail De Kosnik",
        "Timmia Hearn DeRoy",
        "Julia Fawcett",
        "Karina Gutiérrez",
        "Shannon Jackson",
        "Roshanak Kheshti",
        "SanSan Kwan",
        "Angela Marino",
        "Shannon Steen",
        "Latanya d. Tigner",
        "Lisa Wymore",
    ],
    "Berkeley Neuroscience": [
        "Hillel Adesnik",
        "Helen Bateup",
        "Yang Dan",
        "Michael DeWeese",
        "Gül Dölen",
        "David Feinberg",
        "Dan Feldman",
        "Marla Feller",
        "Yvette Fisher",
        "David Foster",
        "Jack Gallant",
        "Liberty Hamilton",
        "Preeya Khanna",
        "Richard Kramer",
        "Stephan Lammel",
        "Sergey Stavisky",
        "Frédéric Theunissen",
        "Doris Tsao",
        "Joni Wallis",
        "Kevin Weiner",
        "Michael Yartsev",
    ],
    "Berkeley Environmental Science, Policy & Management": [
        "David Ackerly",
        "Rodrigo Almeida",
        "Ronald Amundson",
        "Jillian Banfield",
        "John Battles",
        "Benjamin Blonder",
        "Carl Boettiger",
        "Timothy Bowles",
        "Justin Brashares",
        "Rachel Carlson",
        "Stephanie Carlson",
        "Youjin Chung",
        "Adrienne Correa",
        "Paolo D'Odorico",
        "Todd Dawson",
        "Kathryn Teigen De Master",
        "Iryna Dronova",
        "Alejandra Echeverri Ochoa",
        "Damian Octavio Elias",
        "Laureano Gherardi",
        "Rosemary Gillespie",
        "Manuela Girotto",
        "Allen Goldstein",
        "Seth M. Holmes",
        "Elizabeth Hoover",
        "Alastair Iles",
        "Trevor Keenan",
        "Justin Luong",
        "Michael Mascarenhas",
        "Jonas Meckling",
        "Arthur Middleton",
        "Meg Mills-Novoa",
        "Rachel Morello-Frosch",
        "Peter Nelson",
        "Dara O'Rourke",
        "Céline Pallud",
        "Stephanie Pau",
        "Matthew Potts",
        "Miranda Redmond",
        "George Roderick",
        "Bree Rosenblum",
        "Albert Ruhí",
        "Christopher Schell",
        "Whendee Silver",
        "Eric Slessarev",
        "Scott Stephens",
        "Mark Tanouye",
        "Sunaura Taylor",
        "Neil D. Tsutsui",
        "Lucas Vargas Zeppetello",
        "Ian Wang",
        "Kipling Will",
        "Perry de Valpine",
    ],
    "Berkeley Agricultural & Resource Economics": [
        "Michael Anderson",
        "Francis Annan",
        "Shifrah Aron-Dine",
        "Maximilian Auffhammer",
        "Ignacio Banares-Sanchez",
        "Kirill Borusyak",
        "Ellen Bruno",
        "Tamma Carleton",
        "Thibault Fally",
        "Meredith Fowlie",
        "Marco Gonzalez-Navarro",
        "Alexandra Hill",
        "Larry Karp",
        "Ethan Ligon",
        "Jeremy Magruder",
        "Aprajit Mahajan",
        "Jeffrey Perloff",
        "James Michael Sallee",
        "Manisha Shah",
        "Joseph Shapiro",
        "Aaron Smith",
        "Sofia Berto Villas-Boas",
    ],
    "Berkeley Metabolic Biology & Nutrition": [
        "Gregory Aponte",
        "Ana Paula Arruda",
        "Danica Chen",
        "Alessandra Ferrari",
        "Marc Hellerstein",
        "Sona Kang",
        "David Moore",
        "Anders Näär",
        "Joni Nikkanen",
        "James Olzmann",
        "Gunes Parlakgul",
        "Andreas Stahl",
        "Hei Sook Sul",
        "Denis Titov",
        "Jen Chywan Wang",
    ],
    "Berkeley Plant & Microbial Biology": [
        "Rebecca Bart",
        "Benjamin Blackman",
        "Rachel Brem",
        "Steven Brenner",
        "John Coates",
        "Karine Gibbs",
        "Britt Glaunsinger",
        "Yan Gong",
        "Yangnan Gu",
        "Arash Komeili",
        "Ksenia Krasileva",
        "Patricia Lang",
        "Peggy Lemaux",
        "Lotus Lofgren",
        "Sheng Luan",
        "N. Cecilia Martinez-Gomez",
        "Anastasios Melis",
        "Sabeeha Merchant",
        "Dipti Nayak",
        "Krishna Niyogi",
        "Daniel Portnoy",
        "Kathleen Ryan",
        "Kim Seed",
        "Patrick Shih",
        "Michi Taga",
        "Matthew Traxler",
        "Mary Wildermuth",
        "Ben Williams",
    ],
    "Berkeley Energy & Resources Group": [
        "David Anthoff",
        "Duncan Callaway",
        "Youjin Chung",
        "Lara Kueppers",
        "Meg Mills-Novoa",
        "Paige Weber",
    ],
    "Berkeley Architecture": [
        "Mark Anderson",
        "Andrew Atwood",
        "Gail Brager",
        "Luisa Caldas",
        "Christopher Calott",
        "Sean Canty",
        "Greg Castillo",
        "C. Greig Crysler",
        "René Davids",
        "Georgios Eftaxiopoulos",
        "Liz Gálvez",
        "Maria Paz Gutierrez",
        "Lisa Iwamoto",
        "Ajay Manthripragada",
        "Diana J. S. Martinez",
        "Ronald Rael",
        "Stefano Schiavon",
        "Simon Schleicher",
        "Andrew Shanken",
        "Kyle Steinfeld",
        "Philip Tidwell",
        "Neyran Turan",
        "Yasmin Vobis",
        "Ramon Weber",
        "Emmett Zeifman",
    ],
    "Berkeley City & Regional Planning": [
        "Charisma Acey",
        "Sai Balakrishnan",
        "Max Buchholz",
        "Teresa Caldeira",
        "Daniel G. Chatman",
        "Stephen Collier",
        "Jason Corburn",
        "Karen Trapenberg Frick",
        "Marta Gonzalez",
        "Zoé Hamstead",
        "Maryam Hosseini",
        "Zachary Lamb",
        "Daniel Rodríguez",
        "Monica Varsanyi",
    ],
    "Berkeley Landscape Architecture & Environmental Planning": [
        "Anna Livia Brand",
        "Danika Cooper",
        "Iryna Dronova",
        "Kristina Hill",
        "Richard Hindle",
        "Dorothée Imbert",
        "G. Mathias Kondolf",
        "Karl Kullmann",
        "Lu Liang",
        "Louise Mozingo",
        "Danielle Rivera",
    ],
    "Berkeley Haas School of Business": [
        "Cameron Anderson",
        "Ned Augenblick",
        "Matthew Backus",
        "Erica R. Bailey",
        "Matteo Benetton",
        "Martin Beraja",
        "Matilde Bombardini",
        "Olivia Bordeu",
        "Sydnee Caldwell",
        "Dana R. Carney",
        "David Chan",
        "Clayton R. Critcher",
        "Ernesto Dal Bó",
        "Lucas W. Davis",
        "Mathijs de Vaan",
        "Solène Delecourt",
        "Stefano DellaVigna",
        "Sunil Dutta",
        "Omri Even-Tov",
        "Ellen Evers",
        "Anastassia Fedyk",
        "Frederico Finan",
        "Lee Fleming",
        "Celia Gaertig",
        "Rachel Gershon",
        "Paul J. Gertler",
        "Pierre-Olivier Gourinchas",
        "Jose Guajardo",
        "Ann E. Harrison",
        "Heather Haveman",
        "Terrence Hendershott",
        "Benjamin E. Hermalin",
        "Ming Hsu",
        "Sa-kiera Tiarra Jolynn Hudson",
        "Ganesh Iyer",
        "B. Kelsey Jack",
        "Drew Jacoby-Senghor",
        "Ali Kakhbod",
        "Yuichiro Kamada",
        "Samuel Kapon",
        "Zsolt Katona",
        "Rohan Kekre",
        "Amir Kermani",
        "Shawn Kim",
        "Jonathan Kolstad",
        "Yaniv Konchitchki",
        "Laura Kray",
        "Ambar La Forgia",
        "Eben Lazarus",
        "Martin Lettau",
        "David I. Levine",
        "Antoine Levy",
        "Dmitry Livdan",
        "Richard K. Lyons",
        "Ulrike Malmendier",
        "Gustavo Manso",
        "Alexandre Mas",
        "Peter Maxted",
        "Timothy McQuade",
        "Conrad Miller",
        "Don A. Moore",
        "Enrico Moretti",
        "Ilan Morgenstern",
        "Adair Morse",
        "Sarah Moshary",
        "Abhishek Nagaraj",
        "Olivia Natan",
        "Leif Nelson",
        "Terrance Odean",
        "Ryan Oprea",
        "Christine Parlour",
        "Panos N. Patatoukas",
        "Tanya Paul",
        "Trond K. Petersen",
        "Aruna Ranganathan",
        "Gautam Rao",
        "James Sallee",
        "Juliana Schroeder",
        "Park Sinchaisri",
        "Cailin Ryan Slattery",
        "David Sraer",
        "Sameer Srivastava",
        "Richard H. Stanton",
        "Carolyn Stein",
        "Steven Tadelis",
        "Terry Taylor",
        "Francesco Trebbi",
        "Nick Tsivanidis",
        "J. Miguel Villas-Boas",
        "Johan Walden",
        "Reed Walker",
        "Nancy E. Wallace",
        "Jonathan Weigel",
        "Laura Weiwu",
        "Sytske Wijnsma",
        "Xi Wu",
        "Guo Xu",
        "Luyi Yang",
        "Candace A. Yano",
        "Biwen Zhang",
        "Valerie Zhang",
        "Xiao-Jun Zhang",
        "Jenny Chatman",
    ],
    "Berkeley Goldman School of Public Policy": [
        "Sarah F. Anzia",
        "Joshua Blumenstock",
        "Henry E. Brady",
        "Diag Davenport",
        "Avi Feller",
        "Jack Glaser",
        "Jacob (Jake) Grumbach",
        "Hilary Hoynes",
        "Rucker Johnson",
        "Dorothy Kronick",
        "Adam Leive",
        "Amy E. Lerman",
        "Cecilia Hyunjung Mo",
        "Janet Napolitano",
        "Katherine Newman",
        "Felix Owusu",
        "Caitlin Patler",
        "Steven Raphael",
        "Hunter Rendleman",
        "Jesse Rothstein",
        "Daniel Sargent",
        "Carlos Schmidt-Padilla",
        "Na’ama Shenhav",
        "Jennifer Skeem",
        "Jeanne Sorin",
        "David C. Wilson",
    ],
    "Berkeley School of Social Welfare": [
        "Susan Stone",
        "Tess Abrahamson-Richards",
        "Adrian Aguilera",
        "Jill Duerr Berrick",
        "Jamie Chang",
        "Yu-Ling Chang",
        "Julian Chun-Chung Chow",
        "Emmeline Chuang",
        "Neil Gilbert",
        "Anu Manchikanti Gómez",
        "Erin Michelle Turner Kerrison",
        "Kristina Lovato",
        "Yamile Martí",
        "Kurt Organista",
        "Angela Perone",
        "Laurent Reyes",
        "Tina Sacks",
        "Valerie Shapiro",
        "Jennifer Skeem",
        "Paul Sterzing",
        "Brianna Suslovic",
    ],
    "Berkeley Law": [
        "Kathryn Abrams",
        "Catherine Albiston",
        "Abhay Aneja",
        "Veronica Aoki Santarosa",
        "José Argueta Funes",
        "Abbye Atkinson",
        "Alan Auerbach",
        "Kenneth Ayotte",
        "Adam Badawi",
        "Andrew C. Baker",
        "Kenneth A. Bamberger",
        "Eric Biber",
        "Andrew Bradt",
        "Khiara M. Bridges",
        "Elena Chachko",
        "Erwin Chemerinsky",
        "Colleen Chien",
        "Hanoch Dagan",
        "Seth Davis",
        "Dhammika Dharmapala",
        "Holly Doremus",
        "Aaron Edlin",
        "Ofer Eldar",
        "Daniel Farber",
        "Sean Farhang",
        "Jason L. Ferguson",
        "Catherine Fisk",
        "Stavros Gadinis",
        "Brian Galle",
        "Jonah B. Gelbach",
        "Mark Gergen",
        "Jonathan D. Glater",
        "David Singh Grewal",
        "Aaron Hall",
        "David Hausman",
        "Kinch Hoekstra",
        "Sharon Jacobs",
        "Sonia Katyal",
        "Prasad Krishnamurthy",
        "Christopher Kutz",
        "Katerina Linos",
        "Laurent Mayali",
        "Peter Menell",
        "Robert Merges",
        "Joy Milligan",
        "Saira Mohamed",
        "Calvin Morrill",
        "Tejas N. Narechania",
        "Osagie K. Obasogie",
        "Manisha Padi",
        "Frank Partnoy",
        "Dylan C. Penningroth",
        "Victoria Plaut",
        "John A. Powell",
        "Asad Rahim",
        "Diana S. Reddy",
        "Russell Robinson",
        "Bertrall Ross",
        "Andrea Roth",
        "Ryan T. Sakoda",
        "Pamela Samuelson",
        "Paul Schwartz",
        "Ayelet Shachar",
        "Jonathan Simon",
        "Steven Davidoff Solomon",
        "Sarah Song",
        "Rachel Stern",
        "Christopher Tomlins",
        "Amanda L. Tyler",
        "Molly Van Houweling",
        "Leti Volpp",
        "Kevin K. Washburn",
        "Charles Weisselberg",
        "John Yoo",
        "Emily Rong Zhang",
    ],
    "Berkeley Graduate School of Journalism": [
        "Geeta Anand",
        "Lisa Armstrong",
        "David Barstow",
        "Michael D. Bolden",
        "Elena Conis",
        "Mark Danner",
        "Bill Drummond",
        "Jennifer LaFleur",
        "Shereen Marisol Meraji",
        "Jennifer Redfearn",
        "Jason Spingarn-Koff",
        "Edward Wasserman",
    ],
    "Berkeley Public Health - Community Health Sciences": [
        "Sabrina Boyce",
        "Ronald Dahl",
        "Sean Darling-Hammond",
        "Julianna Deardorff",
        "Lia Fernald",
        "Mark Fleming",
        "Darlene Francis",
        "Jodi Halpern",
        "Denise Herd",
        "Ann Keller",
        "Brian Keum",
        "Barbara Laraia",
        "Isabel Madzorera",
        "Cassondra Marshall",
        "Amani Nuru-Jeter",
        "Emily Ozer",
        "Valerie Shapiro",
        "Mienah Sharif",
    ],
    "Berkeley Public Health - Environmental Health Sciences": [
        "Joshua Apte",
        "Misbath Daouda",
        "Rosemarie de la Rosa",
        "David J.X. González",
        "Carly Hyland",
        "Laura Kwong",
        "Rachel Morello-Frosch",
        "Bambarendage Pinithi Upekka Perera",
        "Ajay Pillarisetti",
        "Justin Remais",
    ],
    "Berkeley Public Health - Health Policy & Management": [
        "Stefano Bertozzi",
        "Amanda Brewster",
        "William Dow",
        "Jenny Guadamuz",
        "James Robinson",
        "Hector Rodriguez",
        "Becky Staiger",
        "Dan Zeltzer",
    ],
    "Berkeley Public Health - Infectious Diseases & Vaccinology": [
        "Eva Harris",
        "Fenyong Liu",
        "Filipa Rijo-Ferreira",
        "Charles Whittaker",
        "Ashley Wolf",
    ],
    "Berkeley School of Public Health": [
        "Tierra Smiley Evans",
        "Sarah Stanley",
        "Ziad Obermeyer",
        "Jason Corburn",
    ],
    "Berkeley Optometry & Vision Science": [
        "Sharon Bentley",
        "Lu Chen",
        "Susana Chung",
        "John G. Flanagan",
        "Suzanne M.J. Fleiszig",
        "John G. Flannery",
        "Xiaohua Gong",
        "Karsten Gronert",
        "Dennis Levi",
        "Nancy McNamara",
        "Guanghan Meng",
        "Bruno A. Olshausen",
        "Jorge Otero-Millan",
        "Teresa Puthussery",
        "Michael Silver",
        "W. Rowland Taylor",
        "William Tuten",
        "Christine F. Wildsoet",
        "Jacob Yates",
    ],
}
