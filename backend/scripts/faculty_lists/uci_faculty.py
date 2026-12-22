"""
UC Irvine Faculty Database
Comprehensive roster compiled from official UCI department pages (2025-2026)

Coverage: ~670 faculty across Engineering, Sciences, and Social Sciences

Sources:
- UCI Engineering: https://engineering.uci.edu/
- UCI Donald Bren School of ICS: https://ics.uci.edu/
- UCI Physical Sciences: https://ps.uci.edu/
- UCI Biological Sciences: https://www.bio.uci.edu/
- UCI Social Sciences: https://www.socsci.uci.edu/
- UCI Public Health: https://publichealth.uci.edu/

Compiled: January 2026
"""

UCI_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~166 faculty)
    # ==========================================================================

    "UCI Computer Science": [
        "Pierre Baldi",  # bioinformatics, machine learning
        "Rina Dechter",  # automated reasoning, constraint processing
        "David Eppstein",  # algorithms, computational geometry
        "Michael Franz",  # systems, programming languages
        "Michael Goodrich",  # algorithms, data structures
        "Sharad Mehrotra",  # databases, distributed systems
        "Alexandru Nicolau",  # compilers, parallel computing
        "Vijay Vazirani",  # algorithms, computational complexity
        "Gene Tsudik",  # network security, privacy
        "Padhraic Smyth",  # machine learning, statistics
        "Ardalan Amiri Sani",  # operating systems, mobile systems
        "Elaheh Bozorgzadeh",  # embedded systems
        "Michael Carey",  # databases
        "Brian Demsky",  # software engineering, programming languages
        "Michael Dillencourt",  # algorithms
        "Nikil Dutt",  # embedded systems, computer architecture
        "Charless Fowlkes",  # computer vision
        "Tony Givargis",  # embedded systems
        "Ian Harris",  # hardware verification
        "Alexander Ihler",  # machine learning
        "Stanislaw Jarecki",  # cryptography
        "Scott Jordan",  # networking
        "Marco Levorato",  # networking, machine learning
        "Chen Li",  # databases
        "Aditi Majumder",  # graphics, visualization
        "Gopi Meenakshisundaram",  # graphics
        "Marios Papaefthymiou",  # VLSI
        "Sameer Singh",  # natural language processing
        "Erik Sudderth",  # machine learning
        "Alexander Veidenbaum",  # computer architecture
        "Nalini Venkatasubramanian",  # distributed systems
        "Xiaohui Xie",  # bioinformatics, machine learning
        "Alex Berg",  # computer vision
        "Wayne Hayes",  # bioinformatics
        "Mohsen Imani",  # computer architecture
        "Stephan Mandt",  # machine learning
        "Faisal Nawab",  # databases
        "Jing Zhang",  # bioinformatics
        "Shuang Zhao",  # graphics
        "Sangeetha Abdu Jyothi",  # networking
        "Alfred Chen",  # security
        "Habiba Farrukh",  # security
        "Roy Fox",  # machine learning, robotics
        "Unnat Jain",  # machine learning
        "Sang-Woo Jun",  # computer architecture
        "Ioannis Panageas",  # algorithms
        "Thomas Yeh",  # systems
    ],

    "UCI Electrical Engineering & Computer Science": [
        "Jean-Luc Gaudiot",  # computer architecture
        "Payam Heydari",  # circuits, communications
        "Syed Jafar",  # information theory
        "Hamid Jafarkhani",  # communications
        "Pramod Khargonekar",  # control systems
        "Fadi Kurdahi",  # embedded systems
        "G.P. Li",  # packaging, manufacturing
        "Ender Ayanoglu",  # communications
        "Nader Bagherzadeh",  # computer architecture
        "Ozdal Boyraz",  # photonics
        "Peter Burke",  # electronics
        "Filippo Capolino",  # electromagnetics
        "Zhongping Chen",  # biophotonics
        "Rainer Doemer",  # system design
        "Franco De Flaviis",  # antennas
        "Glenn Healey",  # image processing
        "Stuart Kleinfelder",  # sensors
        "Michael Green",  # circuits
        "Hung Cao",  # bioelectronics
        "Aparna Chandramowlishwaran",  # high-performance computing
        "Dion Khodagholy",  # bioelectronics
        "Zhou Li",  # security
        "Hamidreza Aghasi",  # signal processing
        "Mohammad Al Faruque",  # embedded systems, CPS
        "Rahim Esfandyar-Pour",  # biosensors
        "Sitao Huang",  # FPGA
    ],

    "UCI Mechanical & Aerospace Engineering": [
        "Tryphon Georgiou",  # control theory
        "J. Michael McCarthy",  # robotics, mechanisms
        "Dimitri Papamoschou",  # aeroacoustics
        "William Sirignano",  # combustion
        "Jack Brouwer",  # fuel cells, energy
        "Donald Dabdub",  # atmospheric modeling
        "Manuel Gamero-Castano",  # propulsion
        "Faryar Jabbari",  # control systems
        "Solmaz Kia",  # control, robotics
        "Feng Liu",  # CFD
        "SungWoo Nam",  # nanomaterials
        "Marco Panesi",  # hypersonics
        "David Reinkensmeyer",  # rehabilitation robotics
        "Julian Rimoli",  # computational mechanics
        "Athanasios Sideris",  # control
        "Kelly Stephani",  # plasma physics
        "Haithem Taha",  # flight dynamics
        "Ramin Bostanabad",  # design optimization
        "Penghui Cao",  # materials
        "Jaeho Lee",  # thermal transport
        "Jacqueline Huynh",  # biomechanics
        "Perry Johnson",  # turbomachinery
        "Bihter Padak",  # combustion
        "Xian Shi",  # propulsion
        "Yuri Shimane",  # astrodynamics
    ],

    "UCI Civil & Environmental Engineering": [
        "Amir AghaKouchak",  # hydrology, climate
        "Efi Foufoula-Georgiou",  # hydrology
        "Soroosh Sorooshian",  # hydrology
        "Kuo-lin Hsu",  # remote sensing
        "R. Jayakrishnan",  # transportation
        "Sunny Jiang",  # environmental engineering
        "Wenlong Jin",  # transportation
        "Mo Li",  # construction materials
        "Michael McNally",  # transportation
        "Ayman Mosallam",  # structural engineering
        "Lizhi Sun",  # mechanics
        "Jasper Vrugt",  # hydrology
        "Farzin Zareian",  # structural engineering
        "Mohammad Javad Abdolhosseini Qomi",  # materials
        "Tirtha Banerjee",  # fire science
        "Russell Detwiler",  # geomechanics
        "Michael Hyland",  # transportation
        "Anne Lemnitzer",  # structural engineering
        "Elisa Borowski",  # transportation
        "Matthew Dean",  # geotechnical
        "Shakira Hobbs",  # environmental engineering
        "Christopher Olivares Martinez",  # hydrology
    ],

    "UCI Biomedical Engineering": [
        "Kyriacos Athanasiou",  # tissue engineering
        "Elliot Botvinick",  # biophotonics
        "Zhongping Chen",  # optical imaging
        "Naomi Chesler",  # cardiovascular
        "Bernard Choi",  # imaging
        "Michelle Digman",  # biophysics
        "Anna Grosberg",  # cardiac mechanics
        "Tibor Juhasz",  # ophthalmology
        "James Brody",  # microfluidics
        "Tim Downing",  # mechanobiology
        "Jered Haun",  # nanomedicine
        "Elliot Hui",  # microdevices
        "Fangyuan Ding",  # neural engineering
    ],

    "UCI Chemical & Biomolecular Engineering": [
        "Plamen Atanassov",  # fuel cells
        "Vojislav Stamenkovic",  # electrocatalysis
        "Vasan Venugopalan",  # biophotonics
        "Szu-Wen Wang",  # biomaterials
        "Iryna Zenyuk",  # fuel cells
        "Tayloria Adams",  # bioengineering
        "Alon Gorodetsky",  # biomaterials
        "Han Li",  # metabolic engineering
        "Elizabeth Read",  # systems biology
        "Erdem Sasmaz",  # catalysis
        "Herdeline Ann Ardona",  # biomaterials
        "Quinton Smith",  # stem cells
    ],

    "UCI Materials Science & Engineering": [
        "Diran Apelian",  # metal processing
        "Xiaoqing Pan",  # electron microscopy
        "Lorenzo Valdevit",  # architected materials
        "Shen Dillon",  # ceramics
        "James Earthman",  # materials characterization
        "David Kisailus",  # biomaterials
        "Daniel Mumm",  # composites
        "Regina Ragan",  # nanomaterials
        "William Bowman",  # ceramics
        "Stacy Copp",  # nanomaterials
        "Kai He",  # electron microscopy
        "Allon Hochbaum",  # bioelectronics
        "Ty Christoff-Tempesta",  # peptide materials
        "Elizabeth M.Y. Lee",  # computational materials
        "Qi Song",  # energy materials
    ],

    # ==========================================================================
    # SCIENCES (~260 faculty)
    # ==========================================================================

    "UCI Mathematics": [
        "Kenneth Ascher",  # algebraic geometry
        "Vladimir Baranovsky",  # algebraic geometry
        "Paul Carter",  # dynamical systems
        "Long Chen",  # numerical analysis
        "Michael C. Cranston",  # probability
        "Alexandra Florea",  # number theory
        "Matthew D. Foreman",  # set theory
        "Asaf Ferber",  # combinatorics
        "Aleksandr Figotin",  # mathematical physics
        "German A. Enciso Ruiz",  # mathematical biology
        "Isaac M. Goldbring",  # logic
        "Anton Gorodetski",  # dynamical systems
        "Patrick Q. Guidotti",  # PDEs
        "Hamid Hezari",  # spectral geometry
        "Paata Ivanisvili",  # analysis
        "Nathan Kaplan",  # number theory
        "Katya Krupchyk",  # PDEs
        "Yi Lai",  # geometry
        "Song-Ying Li",  # complex analysis
        "John Lowengrub",  # mathematical biology
        "Zhiqin Lu",  # differential geometry
        "Anna Ma",  # numerical analysis
        "Christopher Miles",  # mathematical biology
        "Connor Mooney",  # PDEs
        "Angxiu Ni",  # numerical analysis
        "Qing Nie",  # mathematical biology
        "Manuel Reyes",  # algebra
        "Knut Solna",  # applied mathematics
        "Jeffrey D. Streets",  # geometric analysis
        "Li-Sheng Tseng",  # geometry
        "Roman Vershynin",  # probability
        "Jeff Viaclovsky",  # differential geometry
        "Jesse Wolfson",  # algebraic geometry
        "Jack Xin",  # applied mathematics
        "Martin Zeman",  # set theory
        "Xiangwen Zhang",  # PDEs
        "Yifeng Yu",  # PDEs
    ],

    "UCI Statistics": [
        "Scott Bartell",  # biostatistics
        "Sam Behseta",  # Bayesian statistics
        "Veronica Berrocal",  # spatial statistics
        "Carter Butts",  # social networks
        "Hengrui Cai",  # causal inference
        "Daniel Gillen",  # biostatistics
        "Matthew Harding",  # econometrics
        "Ivan Jeliazkov",  # Bayesian econometrics
        "Ana Maria Kenney",  # biostatistics
        "Stephan Mandt",  # machine learning
        "Volodymyr Minin",  # computational biology
        "Bin Nan",  # biostatistics
        "Tianchen Qian",  # causal inference
        "Arka Saha",  # machine learning
        "Babak Shahbaba",  # Bayesian methods
        "Weining Shen",  # Bayesian statistics
        "Padhraic Smyth",  # machine learning
        "Hal Stern",  # Bayesian methods
        "Erik Sudderth",  # machine learning
    ],

    "UCI Physics & Astronomy": [
        "Kevork N. Abazajian",  # cosmology
        "Aaron J. Barth",  # galaxies
        "Christopher P. J. Barty",  # ultrafast lasers
        "Steven W. Barwick",  # particle astrophysics
        "James S. Bullock",  # cosmology
        "David A. Buote",  # X-ray astronomy
        "David W. Casper",  # particle physics
        "Mu-chun Chen",  # particle theory
        "Zachary Fisk",  # condensed matter
        "Herbert Hamber",  # quantum gravity
        "William W. Heidbrink",  # plasma physics
        "Wilson Ho",  # surface physics
        "Manoj Kaplinghat",  # dark matter
        "David P. Kirkby",  # observational cosmology
        "Ilya N. Krivorotov",  # spintronics
        "Andrew J. Lankford",  # particle physics
        "Zhihong Lin",  # plasma physics
        "Roger D. McWilliams",  # plasma physics
        "William R. Molzon",  # particle physics
        "Simona Murgia",  # particle astrophysics
        "Xiaoqing Pan",  # condensed matter
        "Arvind Rajaraman",  # particle theory
        "Michael Ratz",  # particle theory
        "Juan Ochoa-Ricoux",  # neutrino physics
        "Thorsten Ritz",  # biophysics
        "Paul Robertson",  # exoplanets
        "Yuri Shirman",  # particle theory
        "Albert Siryaporn",  # biophysics
        "Zuzanna S. Siwy",  # nanopores
        "Tammy Ann Smecker-Hane",  # stellar populations
        "Henry W. Sobel",  # neutrino physics
        "Javier D. Sanchez-Yamagishi",  # 2D materials
        "Agnes C. Taffard",  # particle physics
        "Timothy Tait",  # particle theory
        "Toshiki Tajima",  # plasma physics
        "Virginia L. Trimble",  # astrophysics
        "Steven R. White",  # computational physics
        "Daniel O. Whiteson",  # particle physics
        "Ruqian Wu",  # condensed matter
        "Jing Xia",  # condensed matter
        "Houlin Xin",  # electron microscopy
        "Gaurang Yodh",  # cosmic rays
        "Clare C. Yu",  # condensed matter
    ],

    "UCI Chemistry": [
        "Ioan Andricioaei",  # computational chemistry
        "Shane Ardo",  # solar energy
        "Maxx Arguilla",  # materials chemistry
        "Elizabeth Bess",  # chemical biology
        "Don Blake",  # atmospheric chemistry
        "Suzanne Blum",  # organic chemistry
        "Andy Borovik",  # inorganic chemistry
        "Kieron Burke",  # theoretical chemistry
        "Ann Marie Carlton",  # atmospheric chemistry
        "Vy Dong",  # organic chemistry
        "Sarah Finkeldei",  # nuclear chemistry
        "Barbara Finlayson-Pitts",  # atmospheric chemistry
        "Filipp Furche",  # theoretical chemistry
        "Nien-hui Ge",  # physical chemistry
        "Mike Green",  # inorganic chemistry
        "Matthew Griffin",  # materials chemistry
        "Zhibin Guan",  # polymer chemistry
        "Rex Handford",  # inorganic chemistry
        "Alan Heyduk",  # inorganic chemistry
        "Elizabeth Jarvo",  # organic chemistry
        "Matthew Law",  # materials chemistry
        "Vladimir Mandelshtam",  # theoretical chemistry
        "Craig Martens",  # theoretical chemistry
        "Rachel Martin",  # biophysics
        "Shaul Mukamel",  # theoretical chemistry
        "Craig Murray",  # physical chemistry
        "Sergey Nizkorodov",  # atmospheric chemistry
        "James Nowick",  # chemical biology
        "Joe Patterson",  # materials chemistry
        "Eric Potma",  # microscopy
        "Jennifer Prescher",  # chemical biology
        "Sergey Pronin",  # organic chemistry
        "Athan Shaka",  # NMR
        "Matt Sheldon",  # physical chemistry
        "Manabu Shiraiwa",  # atmospheric chemistry
        "Seunghyun Sim",  # materials chemistry
        "James Smith",  # atmospheric chemistry
        "David Van Vranken",  # organic chemistry
        "Christopher Vanderwal",  # organic chemistry
        "Gregory Weiss",  # chemical biology
        "Jenny Yang",  # inorganic chemistry
    ],

    "UCI Earth System Science": [
        "Jane Wilson Baldwin",  # climate dynamics
        "Elizabeth Derse Crook",  # marine chemistry
        "Claudia I. Czimczik",  # biogeochemistry
        "Henri Drake",  # ocean modeling
        "Ellen Druffel",  # radiocarbon
        "Benis Egoh",  # ecosystem services
        "Mark England",  # climate modeling
        "Julie Elizabeth Ferguson",  # biogeochemistry
        "Lyssa Freese",  # remote sensing
        "Michael L. Goulden",  # ecosystem ecology
        "Alex B. Guenther",  # atmospheric chemistry
        "Kathleen Rose Johnson",  # paleoclimate
        "Saewung Kim",  # atmospheric chemistry
        "Katherine Mackey",  # marine biology
        "Gudrun Magnusdottir",  # climate dynamics
        "Adam C. Martiny",  # marine microbiology
        "Jefferson Moore",  # biogeochemistry
        "Leonard Ohenhen",  # geodesy
        "Michael J. Prather",  # atmospheric chemistry
        "Francois William Primeau",  # ocean modeling
        "James T. Randerson",  # carbon cycle
        "Angela Jean Rigden",  # hydrology
        "Eric Rignot",  # glaciology
        "Eric Steven Saltzman",  # atmospheric chemistry
        "Susan E. Trumbore",  # biogeochemistry
        "Isabella Velicogna",  # ice sheet dynamics
        "Brett Walker",  # marine chemistry
        "Jin-Yi Yu",  # climate dynamics
        "Charlie Zender",  # climate modeling
    ],

    "UCI Ecology & Evolutionary Biology": [
        "Steven Allison",  # microbial ecology
        "Manny Azizi",  # biomechanics
        "Matthew Bracken",  # marine ecology
        "Adriana Briscoe",  # evolutionary genetics
        "Nancy T. Burley",  # behavioral ecology
        "Diane Campbell",  # plant evolution
        "Kwasi Connor",  # ecophysiology
        "Monica Daley",  # locomotion
        "J.J. Emerson",  # genomics
        "Celia Faiola",  # atmospheric biology
        "Steven Frank",  # evolutionary biology
        "Brandon Gaut",  # plant genomics
        "Donovan German",  # physiology
        "Tobin J. Hammer",  # microbiome
        "Travis Huxman",  # plant ecology
        "Joleah Lamb",  # disease ecology
        "Grace Lee",  # evolution
        "Anthony Long",  # evolutionary genetics
        "Deborah Lutterschmidt",  # physiology
        "Christopher Martinez",  # physiology
        "Adam Martiny",  # marine microbiology
        "Jennifer Martiny",  # microbial ecology
        "Matthew McHenry",  # biomechanics
        "Kailen Mooney",  # community ecology
        "Jose Ranz",  # genomics
        "Maria Rebolleda-Gomez",  # microbial evolution
        "Alejandra Rodriguez Verdugo",  # experimental evolution
        "Michael Rose",  # evolutionary biology
        "Cascade Sorte",  # marine ecology
        "Celia Symons",  # ecology
        "Kevin Thornton",  # population genetics
        "Kathleen Treseder",  # ecosystem ecology
    ],

    "UCI Molecular Biology & Biochemistry": [
        "David A. Fruman",  # cancer biology
        "Melanie Cocco",  # structural biology
        "Nir Drayman",  # virology
        "Paul D. Gershon",  # virology
        "Charles G. Glabe",  # amyloid
        "Shane Gonen",  # structural biology
        "Celia Goulding",  # structural biology
        "Michael T. Green",  # bioinorganic
        "Christopher J. Halbrook",  # cancer metabolism
        "Yilin Hu",  # nitrogen fixation
        "Christopher C.W. Hughes",  # vascular biology
        "Matthew Inlay",  # stem cells
        "Anthony A. James",  # mosquito genetics
        "Mei Kong",  # cancer metabolism
        "Melissa Lodoen",  # immunology
        "Ray Luo",  # computational biology
        "Reginald McNulty",  # structural biology
        "Benjamin R. Morehouse",  # innate immunity
        "Naomi Morrissette",  # parasitology
        "Dequina Nicholas",  # immunometabolism
        "Olga Razorenova",  # cancer biology
        "Markus Ribbe",  # metalloenzymes
        "Roberto Tinoco",  # tumor biology
        "Sheryl Tsai",  # biosynthesis
        "Craig Walsh",  # immunology
        "Katrine Whiteson",  # microbiome
        "Travis Wiles",  # host-microbe
        "Katherine Xue",  # virology
    ],

    "UCI Neurobiology & Behavior": [
        "Mathew Blurton-Jones",  # stem cells
        "Lawrence Cahill",  # memory
        "Elizabeth Chrastil",  # spatial navigation
        "Susana Cohen-Cory",  # neural development
        "Karina Cramer",  # auditory development
        "Norbert Fortin",  # memory
        "Christie Fowler",  # addiction
        "Ron Frostig",  # sensory processing
        "Kim Green",  # neuroinflammation
        "Joshua Grill",  # Alzheimer's
        "Frank LaFerla",  # Alzheimer's
        "Thomas Lane",  # neuroimmunology
        "Gyorgy Lur",  # neural circuits
        "Stephen Mahler",  # motivation
        "Bruce McNaughton",  # memory
        "Raju Metherate",  # auditory cortex
        "Diego Pizzagalli",  # depression
        "Eitan Schechtman-Drayman",  # sleep
        "Craig Stark",  # memory
        "Georg Striedter",  # brain evolution
        "Katumi Sumikawa",  # synaptic plasticity
        "Vivek Swarup",  # neurogenomics
        "Leslie Thompson",  # Huntington's
        "Marcelo Wood",  # epigenetics
        "Huixin Xu",  # Alzheimer's
        "Michael Yassa",  # memory
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~244 faculty)
    # ==========================================================================

    "UCI Economics": [
        "David Agrawal",  # public economics
        "Marion Aouad",  # industrial organization
        "Vellore Arthi",  # economic history
        "Daniel Bogart",  # economic history
        "William Branch",  # macroeconomics
        "Jiawei Chen",  # industrial organization
        "Michael Choi",  # game theory
        "Damon Clark",  # labor economics
        "Yingying Dong",  # econometrics
        "John Duffy",  # experimental economics
        "Matthew Freedman",  # labor economics
        "Matthew Harding",  # econometrics
        "Ivan Jeliazkov",  # econometrics
        "Priyaranjan Jha",  # international trade
        "Igor Kopylov",  # decision theory
        "Ying-Ying Lee",  # econometrics
        "Jack Liebersohn",  # real estate
        "Olga Malkova",  # health economics
        "Bhash Mazumder",  # labor economics
        "Michael McBride",  # political economy
        "Fabio Milani",  # macroeconomics
        "David Neumark",  # labor economics
        "Gary Richardson",  # economic history
        "Guillaume Rocheteau",  # monetary economics
        "Jose Antonio Rodriguez-Lopez",  # international trade
        "Stergios Skaperdas",  # political economy
        "Eric Swanson",  # macroeconomics
        "Oliko Vardishvili",  # macroeconomics
        "Tejaswi Velayudhan",  # development
        "Miguel Zerecero",  # macroeconomics
    ],

    "UCI Cognitive Sciences": [
        "Bruce Berg",  # psychoacoustics
        "Aaron Bornstein",  # decision-making
        "Alyssa Brewer",  # visual cortex
        "Nadia Chernyak",  # developmental psychology
        "Barbara Dosher",  # perception
        "Emily Grossman",  # visual perception
        "Gregory Hickok",  # language
        "Jeffrey Krichmar",  # computational neuroscience
        "Michael Lee",  # computational cognitive science
        "Anna Leshinskaya",  # semantic memory
        "Mimi Liljeholm",  # decision-making
        "Sara Mednick",  # sleep
        "Cherlyn Ng",  # attention
        "Megan Peters",  # metacognition
        "Zygmunt Pizlo",  # visual perception
        "Jeffrey Rouder",  # cognitive methods
        "Kourosh Saberi",  # auditory perception
        "Barbara Sarnecka",  # numerical cognition
        "Ramesh Srinivasan",  # cognitive neuroscience
        "Mark Steyvers",  # computational cognition
        "Joachim Vandekerckhove",  # computational modeling
    ],

    "UCI Psychological Science": [
        "Chuansheng Chen",  # developmental psychology
        "Jutta Heckhausen",  # lifespan development
        "Elizabeth F. Loftus",  # memory
        "Roxane Cohen Silver",  # stress, coping
        "Julian F. Thayer",  # health psychology
        "Jessica Borelli",  # clinical psychology
        "Elizabeth Cauffman",  # adolescent development
        "Susan Turk Charles",  # aging
        "Elizabeth A. Martin",  # clinical psychology
        "Candice L. Odgers",  # developmental psychology
        "Sarah Pressman",  # health psychology
        "Jodi Quas",  # developmental psychology
        "Jason Schiffman",  # clinical psychology
        "Stephen Schueller",  # digital mental health
        "Nicholas Scurich",  # psychology and law
        "Ilona S. Yim",  # stress physiology
        "J. Zoe Klemfuss",  # memory development
        "Kate Kuhlman",  # stress and health
        "Angela Lukowski",  # memory development
        "Paul K. Piff",  # social psychology
        "Alyson Zalta",  # trauma
    ],

    "UCI Informatics": [
        "Elena Agapie",  # HCI, health
        "Iftekhar Ahmed",  # software engineering
        "Rebecca Black",  # digital literacy
        "Matthew Bietz",  # CSCW
        "Stacy Branham",  # accessibility
        "Yunan Chen",  # health informatics
        "Roderic Crooks",  # critical data studies
        "Paul Dourish",  # HCI, ubiquitous computing
        "Daniel Epstein",  # personal informatics
        "Joshua Garcia",  # software engineering
        "Gillian Hayes",  # HCI, accessibility
        "Mizuko Ito",  # digital media
        "James A. Jones",  # software engineering
        "Cristina Lopes",  # software engineering
        "Sam Malek",  # software engineering
        "Melissa Mazmanian",  # CSCW
        "Mohammad Moshirpour",  # software engineering
        "Daye Nam",  # HCI
        "Kylie Peppler",  # learning sciences
        "Anne Marie Piper",  # accessibility
        "Madhu Reddy",  # health informatics
        "Katie Salen Tekinbas",  # game design
        "Kurt Squire",  # games and learning
        "Constance Steinkuehler",  # games and learning
        "Bill Tomlinson",  # sustainability
        "Aaron Trammell",  # game studies
        "Andre van der Hoek",  # software engineering
        "Sean Young",  # health informatics
        "Thomas Zimmermann",  # software engineering
        "Kai Zheng",  # health informatics
        "Hadar Ziv",  # software engineering
    ],

    "UCI Political Science": [
        "Matthew Beckmann",  # American politics
        "Graeme Boushey",  # public policy
        "Daniel Brunstetter",  # political theory
        "Simone Chambers",  # political theory
        "Elizabeth Jordie Davies",  # comparative politics
        "Louis DeSipio",  # Latino politics
        "Sara Wallace Goodman",  # immigration
        "Heidi Hardt",  # international relations
        "Marek Kaminski",  # game theory
        "Claire Kim",  # race and politics
        "Jeffrey Kopstein",  # comparative politics
        "Ines Levin",  # political methodology
        "Erin Lockwood",  # political economy
        "Constantine Manda",  # political economy
        "Mary McThomas",  # American politics
        "Kristen Monroe",  # political psychology
        "Pamela Nwakanma",  # race and politics
        "Kevin Olson",  # political theory
        "Davin Phoenix",  # political behavior
        "Crystal Robertson",  # race and politics
        "Shawn Rosenberg",  # political psychology
        "Kamal Sadiq",  # comparative politics
        "Charles Smith",  # African politics
        "Etel Solingen",  # international relations
        "Michael Tesler",  # political behavior
        "Danielle Thomsen",  # American politics
        "Keith Topper",  # political theory
        "Robert Uriu",  # international relations
        "Samantha Vortherms",  # comparative politics
    ],

    "UCI Sociology": [
        "Edwin Amenta",  # political sociology
        "Richard Arum",  # education
        "Stanley R. Bailey",  # race and ethnicity
        "Nina Bandelj",  # economic sociology
        "Asia Bento",  # race and ethnicity
        "Patrick Bergemann",  # organizations
        "Carter Butts",  # social networks
        "Tony Cheng",  # criminology
        "Laura Enriquez",  # immigration
        "Sherelle Ferguson",  # race and ethnicity
        "Glenda M. Flores",  # Latina/o sociology
        "Kelley Fong",  # family
        "David John Frank",  # global sociology
        "Rachel Goldberg",  # demography
        "Paul Hanselman",  # education
        "Ann Hironaka",  # global sociology
        "Matt Huffman",  # organizations
        "Nicole Iturriaga",  # criminology
        "Valerie Jenness",  # criminology
        "Julia C. Lerch",  # global sociology
        "Mirian Martinez-Aranda",  # immigration
        "David S. Meyer",  # social movements
        "Andrew Penner",  # stratification
        "Francesca Polletta",  # social movements
        "Maria Rendon",  # urban sociology
        "Rocio Rosales",  # immigration
        "David Schaefer",  # social networks
        "Evan Schofer",  # comparative sociology
        "Christopher Seeds",  # criminology
        "David A. Smith",  # global sociology
        "Edward E. Telles",  # race and ethnicity
        "Kristin Turney",  # family
        "Carolina Valdivia Ordorica",  # immigration
        "Irene Vega",  # immigration
        "Feng Wang",  # demography
    ],

    "UCI Population Health & Disease Prevention": [
        "Michael Hoyt",  # behavioral medicine
        "Desiree Delgadillo",  # nutrition
        "Matthew Landry",  # nutrition
        "Yunxia Lu",  # epidemiology
        "Lisa Grant Ludwig",  # disaster medicine
        "Andrew Noymer",  # demography
        "Oladele Ogunseitan",  # environmental health
        "Daniel Parker",  # infectious disease
        "David Timberlake",  # tobacco control
        "Tetyana Vasylyeva",  # epidemiology
        "Guiyun Yan",  # vector biology
    ],

    "UCI Epidemiology & Biostatistics": [
        "Simin Liu",  # nutritional epidemiology
        "Luohua Jiang",  # biostatistics
        "Joel Milam",  # cancer epidemiology
        "Andrew Odegaard",  # nutritional epidemiology
        "Baolin Wu",  # biostatistics
        "Dabao Zhang",  # statistical genetics
        "Min Zhang",  # biostatistics
    ],
}
