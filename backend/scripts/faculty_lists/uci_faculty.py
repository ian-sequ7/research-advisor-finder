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
        "Judy Hoffman",  # on the department page (Jan 2027)
        "Sandy Irani",  # on the department page (Jan 2027)
        "Sven Koenig",  # on the department page (Jan 2027)
        "Paul Pearce",  # on the department page (Jan 2027)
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
        "Rainer Doemer",  # system design
        "Franco De Flaviis",  # antennas
        "Glenn Healey",  # image processing
        "Michael Green",  # circuits
        "Hung Cao",  # bioelectronics
        "Aparna Chandramowlishwaran",  # high-performance computing
        "Dion Khodagholy",  # bioelectronics
        "Zhou Li",  # security
        "Hamidreza Aghasi",  # signal processing
        "Mohammad Al Faruque",  # embedded systems, CPS
        "Rahim Esfandyar-Pour",  # biosensors
        "Sitao Huang",  # FPGA
        "A. Lee Swindlehurst",  # on the department page (Jan 2027)
        "Athina Markopoulou",  # on the department page (Jan 2027)
        "Fabio Pasqualetti",  # on the department page (Jan 2027)
        "Terry Sanger",  # on the department page (Jan 2027)
        "Maxim Shcherbakov",  # on the department page (Jan 2027)
        "Yanning Shen",  # on the department page (Jan 2027)
        "Chen-Yu (Phillip) Sheu",  # on the department page (Jan 2027)
        "Yasser Shoukry",  # on the department page (Jan 2027)
        "Keyue Smedley",  # on the department page (Jan 2027)
        "Boris Vaisband",  # on the department page (Jan 2027)
        "Zhiying Wang",  # on the department page (Jan 2027)
        "Fei Xia",  # on the department page (Jan 2027)
    ],

    "UCI Mechanical & Aerospace Engineering": [
        "Tryphon Georgiou",  # control theory
        "Dimitri Papamoschou",  # aeroacoustics
        "William Sirignano",  # combustion
        "Jack Brouwer",  # fuel cells, energy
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
        "Jaeho Lee",  # thermal transport
        "Jacqueline Huynh",  # biomechanics
        "Perry Johnson",  # turbomachinery
        "Bihter Padak",  # combustion
        "Xian Shi",  # propulsion
        "Yuri Shimane",  # astrodynamics
        "Andrei Shkel",  # on the department page (Jan 2027)
        "Camilo Velez Cuervo",  # on the department page (Jan 2027)
        "Alexandra Voloshina",  # on the department page (Jan 2027)
        "Xizheng Wang",  # on the department page (Jan 2027)
        "Yun Wang",  # on the department page (Jan 2027)
        "Yoonjin Won",  # on the department page (Jan 2027)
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
        "Yu Otsuki",  # on the department page (Jan 2027)
        "Diego Rosso",  # on the department page (Jan 2027)
        "Brett Sanders",  # on the department page (Jan 2027)
        "Jean-Daniel Saphores",  # on the department page (Jan 2027)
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
        "Arash Kheradvar",  # on the department page (Jan 2027)
        "Michelle Khine",  # on the department page (Jan 2027)
        "Abraham Lee",  # on the department page (Jan 2027)
        "Chang Liu",  # on the department page (Jan 2027)
        "Wendy Liu",  # on the department page (Jan 2027)
        "Beth Lopour",  # on the department page (Jan 2027)
        "Joshua Mauney",  # on the department page (Jan 2027)
        "Zoran Nenadic",  # on the department page (Jan 2027)
        "Ronke Olabisi",  # on the department page (Jan 2027)
        "Pim Oomen",  # on the department page (Jan 2027)
        "Daryl Preece",  # on the department page (Jan 2027)
        "Gurneet Sangha",  # on the department page (Jan 2027)
        "Liangzhong (Shawn) Xiang",  # on the department page (Jan 2027)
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
        "Nancy Da Silva",  # on the department page (Jan 2027)
        "Ryan Hayes",  # on the department page (Jan 2027)
        "Ali Mohraz",  # on the department page (Jan 2027)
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
        "Jun Allard",  # on the department page (Jan 2027)
    ],

    "UCI Statistics": [
        "Veronica Berrocal",  # spatial statistics
        "Hengrui Cai",  # causal inference
        "Daniel Gillen",  # biostatistics
        "Ana Maria Kenney",  # biostatistics
        "Volodymyr Minin",  # computational biology
        "Bin Nan",  # biostatistics
        "Tianchen Qian",  # causal inference
        "Arka Saha",  # machine learning
        "Babak Shahbaba",  # Bayesian methods
        "Weining Shen",  # Bayesian statistics
        "Hal Stern",  # Bayesian methods
        "Sebastien Haneuse",  # on the department page (Jan 2027)
        "Zhaoxia Yu",  # on the department page (Jan 2027)
        "Wenzhuo Zhou",  # on the department page (Jan 2027)
        "Wanrong Zhu",  # on the department page (Jan 2027)
    ],

    "UCI Physics & Astronomy": [
        "Kevork N. Abazajian",  # cosmology
        "Aaron J. Barth",  # galaxies
        "Christopher P. J. Barty",  # ultrafast lasers
        "Steven W. Barwick",  # particle astrophysics
        "David A. Buote",  # X-ray astronomy
        "David W. Casper",  # particle physics
        "Mu-chun Chen",  # particle theory
        "William W. Heidbrink",  # plasma physics
        "Wilson Ho",  # surface physics
        "Manoj Kaplinghat",  # dark matter
        "David P. Kirkby",  # observational cosmology
        "Ilya N. Krivorotov",  # spintronics
        "Andrew J. Lankford",  # particle physics
        "Zhihong Lin",  # plasma physics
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
        "Javier D. Sanchez-Yamagishi",  # 2D materials
        "Anyes C. Taffard",  # particle physics
        "Timothy Tait",  # particle theory
        "Toshiki Tajima",  # plasma physics
        "Steven R. White",  # computational physics
        "Daniel O. Whiteson",  # particle physics
        "Ruqian Wu",  # condensed matter
        "Jing Xia",  # condensed matter
        "Huolin Xin",  # electron microscopy
        "Clare C. Yu",  # condensed matter
        "Jun Allard",  # on the department page (Jan 2027)
        "Jianming Bian",  # on the department page (Jan 2027)
        "Alexander L. Chernyshev",  # on the department page (Jan 2027)
        "Michael Cooper",  # on the department page (Jan 2027)
        "Asantha R. Cooray",  # on the department page (Jan 2027)
        "Michael B. Dennin",  # on the department page (Jan 2027)
        "Franklin Dollar",  # on the department page (Jan 2027)
        "Jonathan L. Feng",  # on the department page (Jan 2027)
        "Andre Frankenthal",  # on the department page (Jan 2027)
        "Luis A. Jauregui",  # on the department page (Jan 2027)
        "Howard Lee",  # on the department page (Jan 2027)
        "Shirley Li",  # on the department page (Jan 2027)
        "Judit Romhanyi",  # on the department page (Jan 2027)
        "Thomas Scaffidi",  # on the department page (Jan 2027)
        "Aomawa Shields",  # on the department page (Jan 2027)
        "Peter Taborek",  # on the department page (Jan 2027)
        "Jin Yu",  # on the department page (Jan 2027)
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
        "Matt Sheldon",  # physical chemistry
        "Manabu Shiraiwa",  # atmospheric chemistry
        "Seunghyun Sim",  # materials chemistry
        "James Smith",  # atmospheric chemistry
        "David Van Vranken",  # organic chemistry
        "Christopher Vanderwal",  # organic chemistry
        "Jenny Yang",  # inorganic chemistry
        "Seth Cohen",  # on the department page (Jan 2027)
        "Zhihao Cui",  # on the department page (Jan 2027)
    ],

    "UCI Earth System Science": [
        "Jane Wilson Baldwin",  # climate dynamics
        "Claudia I. Czimczik",  # biogeochemistry
        "Henri Drake",  # ocean modeling
        "Ellen Druffel",  # radiocarbon
        "Benis Egoh",  # ecosystem services
        "Mark England",  # climate modeling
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
        "Kwasi Connor",  # ecophysiology
        "Monica Daley",  # locomotion
        "Celia Faiola",  # atmospheric biology
        "Steven Frank",  # evolutionary biology
        "Brandon Gaut",  # plant genomics
        "Donovan German",  # physiology
        "Tobin J. Hammer",  # microbiome
        "Travis Huxman",  # plant ecology
        "Grace Lee",  # evolution
        "Deborah Lutterschmidt",  # physiology
        "Christopher Martinez",  # physiology
        "Adam Martiny",  # marine microbiology
        "Jennifer Martiny",  # microbial ecology
        "Matthew McHenry",  # biomechanics
        "Kailen Mooney",  # community ecology
        "Jose Ranz",  # genomics
        "Maria Rebolleda-Gomez",  # microbial evolution
        "Alejandra Rodriguez Verdugo",  # experimental evolution
        "Cascade Sorte",  # marine ecology
        "Celia Symons",  # ecology
        "Kathleen Treseder",  # ecosystem ecology
        "Katherine Xue",  # on the department page (Jan 2027)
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
        "Matthew Evans",  # on the department page (Jan 2027)
        "Chenghan Li",  # on the department page (Jan 2027)
    ],

    "UCI Neurobiology & Behavior": [
        "Mathew Blurton-Jones",  # stem cells
        "Elizabeth Chrastil",  # spatial navigation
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
        "Eitan Schechtman",  # sleep
        "Craig Stark",  # memory
        "Georg Striedter",  # brain evolution
        "Vivek Swarup",  # neurogenomics
        "Leslie Thompson",  # Huntington's
        "Marcelo Wood",  # epigenetics
        "Huixin Xu",  # Alzheimer's
        "Michael Yassa",  # memory
        "Sean Piantadosi",  # on the department page (Jan 2027)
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
        "Lakshmi Govindarajan",  # on the department page (Jan 2027)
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
        "Pia Dietze",  # on the department page (Jan 2027)
        "Peter H. Ditto",  # on the department page (Jan 2027)
        "Tao Jiang",  # on the department page (Jan 2027)
        "Oliver Sng",  # on the department page (Jan 2027)
        "Denise Werchan",  # on the department page (Jan 2027)
        "DeWayne Williams",  # on the department page (Jan 2027)
    ],

    "UCI Informatics": [
        "Elena Agapie",  # HCI, health
        "Iftekhar Ahmed",  # software engineering
        "Stacy Branham",  # accessibility
        "Yunan Chen",  # health informatics
        "Roderic Crooks",  # critical data studies
        "Paul Dourish",  # HCI, ubiquitous computing
        "Daniel Epstein",  # personal informatics
        "Joshua Garcia",  # software engineering
        "Gillian Hayes",  # HCI, accessibility
        "James A. Jones",  # software engineering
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
        "Carter Butts",  # social networks
        "Sherelle Ferguson",  # race and ethnicity
        "Kelley Fong",  # family
        "David John Frank",  # global sociology
        "Rachel Goldberg",  # demography
        "Paul Hanselman",  # education
        "Ann Hironaka",  # global sociology
        "Matt Huffman",  # organizations
        "Julia C. Lerch",  # global sociology
        "Mirian Martinez-Aranda",  # immigration
        "David S. Meyer",  # social movements
        "Andrew Penner",  # stratification
        "Francesca Polletta",  # social movements
        "Rocio Rosales",  # immigration
        "David Schaefer",  # social networks
        "Evan Schofer",  # comparative sociology
        "David A. Smith",  # global sociology
        "Edward E. Telles",  # race and ethnicity
        "Kristin Turney",  # family
        "Irene Vega",  # immigration
        "Feng Wang",  # demography
        "Yang Su",  # on the department page (Jan 2027)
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
        "Brittany Lauren Morgan Bustamante",  # on the department page (Jan 2027)
    ],

    # =============================================================================
    # MORE DEPARTMENTS (Jan 2027, from department pages and the UC catalogs)
    # =============================================================================

    "UCI Art": [
        "Rhea Anastas",
        "Kevin Appel",
        "Jennifer Bornstein",
        "Juli Carson",
        "Coleman Collins",
        "Miles Coolidge",
        "Liz Glynn",
        "Jibade-Khalil Huffman",
        "Jesse Colin Jackson",
        "Simon Leung",
        "Joseph S. Lewis III",
        "Monica Majoli",
        "Na Mira",
        "Jennifer Pastor",
        "Simon Penny",
        "Amanda Ross-Ho",
        "David Trend",
    ],

    "UCI Dance": [
        "John Crawford",
        "Jennifer Fisher",
        "Lindsay Gilmour",
        "Charlotte Griffin",
        "Chad Michael Hall",
        "Ariyan Johnson",
        "Lar Lubovitch",
        "Vitor Luiz",
        "Molly Lynch",
        "Lisa Naugle",
        "Cyrian Reed",
        "Alan Terricciano",
        "Tong Wang",
        "S. Ama Wray",
    ],

    "UCI Drama": [
        "Lonnie Alcaraz",
        "Andrew Borba",
        "Richard Brestoff",
        "Juliette Carrillo",
        "Efren Delgadillo Jr.",
        "Holly Poe Durbin",
        "Michael Hooker",
        "Daphne Lei",
        "Tiffany Ana López",
        "Annie Loui",
        "Ian Munro",
        "Yee Eun Nam",
        "Vincent Olivieri",
        "Andrew Palermo",
        "Zachary Price",
        "Bryan Reynolds",
        "Tara Rodman",
        "Eli Simon",
        "Jaymi Lee Smith",
        "Philip Thompson",
    ],

    "UCI Music": [
        "Amy Bauer",
        "David Brodbeck",
        "Michael Dessen",
        "Stephan Hammel",
        "Dennis Kim",
        "Irene Messoloras",
        "Rajna Swaminathan",
        "Darryl Taylor",
        "Kojiro Umezaki",
    ],

    "UCI African American Studies": [
        "Nahum Dimitri Chandler",
        "Bridget R. Cooks",
        "Sandra Harvey",
        "Victoria E. Johnson",
        "Jessica Millward",
        "John Murillo III",
        "Zachary Price",
        "R. Radhakrishnan",
        "Darryl Taylor",
        "Frank B. Wilderson",
    ],

    "UCI Art History": [
        "Camille Reiko Acosta",
        "Roland Betancourt",
        "Matthew Canepa",
        "Bridget R. Cooks",
        "Seungyeon Gabrielle Jung",
        "Lyle Massey",
        "Tyrus Miller",
        "James Nisbet",
        "Luiza Osorio G. Silva",
        "Bert Winther-Tamaki",
        "Roberta Wue",
    ],

    "UCI Asian American Studies": [
        "Dorothy Fujita-Rony",
        "Claire Jean Kim",
        "James Kyung-Jin Lee",
        "Julia H. Lee",
        "Isabela Quintana",
        "Judy Wu",
    ],

    "UCI Classics": [
        "Carlo G. Cereti",
        "Zina Giannopoulou",
        "Andromache Karanika",
        "Maria Pantelia",
        "Andrew Zissos",
    ],

    "UCI Comparative Literature": [
        "Eyal Amiran",
        "Alicia Carroll",
        "David H. Colmenares",
        "Herschel Farbman",
        "Margaux Fitoussi",
        "John Blair Gamber",
        "Martin Harries",
        "Adriana Johnson",
        "Catherine Malabou",
        "Liron Mor",
        "Nasrin Rahimieh",
    ],

    "UCI East Asian Studies": [
        "Chungmoo Choi",
        "Martin Weizong Huang",
        "Kyung Hyun Kim",
        "Margherita Long",
        "Jon L Pitt",
        "Xiao Rao",
        "Bert Scruggs",
        "Serk-Bae Suh",
        "Hu Ying",
    ],

    "UCI English": [
        "Jonathan Alexander",
        "Elizabeth Allen",
        "Jami Bartlett",
        "Srimayee Basu",
        "Nahum Dimitri Chandler",
        "Miles Corwin",
        "Rebecca Davis",
        "Christopher Fan",
        "Kyle Grady",
        "Daniel M. Gross",
        "Erika Hayasaki",
        "Rebeca Helfer",
        "Andrea Henderson",
        "Oren Izenberg",
        "Virginia Jackson",
        "Joseph Jeon",
        "Michelle Latiolais",
        "Jerry Won Lee",
        "Jayne Lewis",
        "Theodore Martin",
        "Annie McClanahan",
        "Tyrus Miller",
        "Valentina Montero Roman",
        "Cole Morgan",
        "R. Radhakrishnan",
        "Natalie Shapero",
        "Barry Siegel",
        "James Steintrager",
        "Michael Szalay",
        "Hector Tobar",
        "Mercedes Trigos",
        "Irene Tucker",
        "Georges Van Den Abbeele",
        "Alex Walton",
        "Claire Vaye Watkins",
        "Monica Youn",
    ],

    "UCI European Languages & Studies": [
        "Maxime Bey-Rozet",
        "Anke Biendarra",
        "Kai Evers",
        "Christophe Litwin",
        "Horacio Legrás",
        "Catherine Malabou",
        "David Pan",
        "Georges Van Den Abbeele",
    ],

    "UCI Film & Media Studies": [
        "Catherine Benamou",
        "Desha Dauchan",
        "Sohail Daulatzai",
        "Arcelia Gutiérrez",
        "Bambi Haggins",
        "Kristen Hatch",
        "Lucas Hilderbrand",
        "Victoria E. Johnson",
        "Prashanth Kamalakanthan",
        "Meryem Kamil",
        "Peter Krapp",
        "Keiji Kunigami",
        "Catherine Liu",
        "Glen Mimura",
        "Philana Payton",
        "Allison Perlman",
        "Bo Ruberg",
        "Braxton Soderman",
    ],

    "UCI Gender & Sexuality Studies": [
        "Laura Hyun Yi Kang",
        "Rudo Mudiwa",
        "Catherine Sameh",
        "Jeanne Scheper",
    ],

    "UCI History": [
        "Kevan Aguilar",
        "Rachel Baron-Bloch",
        "Emily Baum",
        "Houri Berberian",
        "Sharon Block",
        "Alex Borucki",
        "Vinayak Chaturvedi",
        "Yong Chen",
        "Ian Coller",
        "Touraj Daryaee",
        "Samantha De Vera",
        "Sarah Farmer",
        "David Fedman",
        "Margaux Fitoussi",
        "Andrew Highsmith",
        "David Igler",
        "Adria Imada",
        "Felix Jean-Louis III",
        "Mark LeVine",
        "Joan Malczewski",
        "Nancy McLoughlin",
        "Rasul Miller",
        "Jessica Millward",
        "Laura Mitchell",
        "Susan Morrissey",
        "Nivedita Nath",
        "Diu-Huong Nguyen",
        "Rachel O'Toole",
        "Allison Perlman",
        "Renee Raphael",
        "James Robertson",
        "Ana Elizabeth Rosas",
        "Chelsea Schields",
        "Patricia Seed",
        "Heidi Tinsman",
        "Jeffrey Wasserstrom",
        "Judy Tzu-Chun Wu",
    ],

    "UCI Latin American & Iberian Cultures": [
        "Nicole T. Hughes",
        "Horacio Legrás",
        "Viviane Mahieux",
        "Santiago Morales-Rivera",
        "Rocío Pichon-Rivière",
        "Jacobo Sefamí",
        "Julio Torres",
    ],

    "UCI Philosophy": [
        "Anastasia Berg",
        "Sven Bernecker",
        "Anna Boncompagni",
        "Annalisa Coliva",
        "Marcello Oreste Fiocco",
        "Juan Garcia Torres",
        "Jeffrey Helmreich",
        "Aaron James",
        "Allison Koslow",
        "Christophe Litwin",
        "Casey Perin",
        "Duncan Pritchard",
        "Katherine Ritchie",
    ],

    "UCI Anthropology": [
        "Samar Al-Bulushi",
        "Tom Boellstorff",
        "Kim Fortun",
        "Michael Fortun",
        "David Theo Goldberg",
        "Sherine Hamdy",
        "Anneeth Kaur Hundle",
        "Eleana Kim",
        "Lilith Mahmud",
        "George Marcus",
        "Bill Maurer",
        "Keith Murphy",
        "Valerie Olson",
        "Kristin Peterson",
        "Justin Richland",
        "Damien Sojoyner",
        "António Tomás",
        "Roxanne Varzi",
        "Salvador Zárate",
        "Mei Zhan",
    ],

    "UCI Chicano/Latino Studies": [
        "Isabel F. Almeida",
        "Belinda Campos",
        "Anita Casavantes Bradford",
        "Louis DeSipio",
        "Laura Enriquez",
        "Glenda M. Flores",
        "Génesis Lara",
        "Alana LeBron",
        "Christofer A. Rodelo",
        "Ana Elizabeth Rosas",
        "Luis Sánchez-López",
        "Hector Tobar",
    ],

    "UCI Global & International Studies": [
        "Yousuf Al-Bulushi",
        "Long T. Bui",
        "Sylvia Croese",
        "Eve Darian-Smith",
        "Christopher Paul Harris",
        "Alexander David Huezo",
        "Yatta Kiazolu",
        "Maria Montenegro",
        "Tiara R. Na'puti",
        "Brenda Nicolas",
        "Mamyrah Prosper",
        "Vibhuti Ramachandran",
        "Fantasia L Shaw",
        "Sarah Whitt",
        "Tiffany Willoughby-Herard",
        "Ka-eul Yoo",
    ],

    "UCI Language Science": [
        "Richard Futrell",
        "David Inman",
        "Connor Mayer",
        "Lisa Pearl",
        "Gregory Scontras",
        "Xin Xie",
    ],

    "UCI Logic & Philosophy of Science": [
        "Jeffrey A. Barrett",
        "Kenny Easwaran",
        "Jeremy Heis",
        "Simon Huttegger",
        "JB Manchak",
        "Toby Meadows",
        "Cailin O'Connor",
        "Lauren Ross",
        "Brian Skyrms",
        "P. Kyle Stanford",
        "James Owen Weatherall",
        "Kai Wehmeier",
    ],

    "UCI Criminology, Law & Society": [
        "Lee Cabatingan",
        "Simon A. Cole",
        "Susan Bibler Coutin",
        "Elliott P. Currie",
        "Amanda Geller",
        "Julian E. Gerez",
        "Jon Gould",
        "Sora Han",
        "John R. Hipp",
        "Nicole Iturriaga",
        "Valerie Jenness",
        "Charis E. Kubrin",
        "Mona Lynch",
        "Richard McCleary",
        "Ojmarrh Mitchell",
        "Ana Muñiz",
        "Emily Owens",
        "Miguel Quintana-Navarrete",
        "Keramet Reiter",
        "Mercy Romero",
        "Christopher Seeds",
        "Eraldo Souza dos Santos",
        "Jeffrey Swindle",
        "George E. Tita",
        "Carolina Valdivia Ordorica",
    ],

    "UCI Urban Planning & Public Policy": [
        "Dominic J. Bednar",
        "Ajay Garde",
        "Douglas Houston",
        "Hun Kee Kim",
        "Jae Hong Kim",
        "Eli Knaap",
        "Mukul Kumar",
        "T. William Lester",
        "Nicholas J. Marantz",
        "Richard Matthew",
        "Michael Méndez",
        "Walter Nicholls",
        "Virginia Parks",
        "Seth Pipkin",
        "María G. Rendón",
        "L. Alejandra Reyes R.C.",
        "Nícola Ulibarrí",
    ],

    "UCI Law": [
        "Swethaa Ballakrishnen",
        "Mehrsa Baradaran",
        "Mario Barnes",
        "Joshua D. Blank",
        "Robert S. Chang",
        "Veena Dubal",
        "Victor Fleischer",
        "Howard Gillman",
        "Andrew Gold",
        "Kevin Haeberle",
        "Dalié Jiménez",
        "Sung Eun (Summer) Kim",
        "Dana Lee",
        "Stephen Lee",
        "Christopher Leslie",
        "Ji Li",
        "Omri Marian",
        "Carrie Menkel-Meadow",
        "Austen Parrish",
        "Katherine Porter",
        "Trevor G. Reed",
        "Tony Reese",
        "L. Song Richardson",
        "Kenneth W. Simons",
        "Ji Seon Song",
        "Ann Southworth",
        "Shauhin Talesh",
        "Emily Taylor Poppe",
        "Charles Tyler",
        "Ari Waldman",
        "Christopher Whytock",
        "Christopher Williams",
    ],

    "UCI Education": [
        "June Ahn",
        "Richard Arum",
        "Drew Bailey",
        "Andreas de Barros",
        "Andres Bustamante",
        "Gustavo Carlo",
        "Penelope Collins",
        "Frances Contreras",
        "Eupha Jeanne Daramola",
        "Shayan Doroudi",
        "Greg Duncan",
        "Brandy Gatlin-Nash",
        "Paola Andrea Guerrero Rosada",
        "Symone Gyles",
        "Michael Hebert",
        "Jade Jenkins",
        "Hosun Kang",
        "Young-Suk Kim",
        "Judith Kroll",
        "Nia Nixon",
        "Fred Oswald",
        "Emily Penner",
        "Elizabeth Peña",
        "Stephanie Reich",
        "Katherine Rhodes",
        "Lindsey Richland",
        "Rossella Santagata",
        "Asli Sezen-Barrie",
        "Lena Shi",
        "Sandra Simpkins",
        "Mark Warschauer",
        "Julie Washington",
        "Di Xu",
    ],

    "UCI Merage School of Business": [
        "Vibhanshu Abhishek",
        "Noah Askin",
        "Christopher W. Bauman",
        "Patrick Bergemann",
        "Behnaz Bojd",
        "Tonya Williams Bradford",
        "Vidyanand (VC) Choudhary",
        "Elizabeth Chuk",
        "N. Edward Coulson",
        "Imran Currim",
        "Sanjeev Dewan",
        "Zuguang Gao",
        "Luyi Gui",
        "Manuel Hoffmann",
        "Jingyuan Hu",
        "Chong Huang",
        "John Joseph",
        "Byungwook Kim",
        "Sharon Koppman",
        "Loraine Lau-Gesk",
        "Ming D. Leung",
        "Chuchu Liang",
        "Ben Lourie",
        "Radhika Lunawat",
        "Tingting Nian",
        "Gerardo Okhuysen",
        "Connie Pechmann",
        "Luke Rhee",
        "Violina Rindova",
        "Hope Schau",
        "Christopher Schwarz",
        "Devin M. Shanthikumar",
        "Jinfei Sheng",
        "Eric Spangenberg",
        "Zheng Sun",
        "John Turner",
        "Rajeev Tyagi",
        "Kalinda Ukanwa",
        "Ian O. Williamson",
        "Franco Wong",
        "Mingdi Xin",
        "Yuhai Xuan",
        "Shuya Yin",
        "Maia Young",
        "Amy Zhao-Ding",
        "Lu Zheng",
    ],

    "UCI Pharmaceutical Sciences": [
        "Lauren Albrecht",
        "Nicole Avalon",
        "Claudia Benavente",
        "John Chaput",
        "Olivier Civelli",
        "Suzann Duan",
        "Stephen Hanessian",
        "Naoto Hoshi",
        "Mahtab Jafari",
        "Young Jik Kwon",
        "Andrej Luptak",
        "Thomas Martínez",
        "Glenn Micalizio",
        "David Mobley",
        "Brian Paegel",
        "Thomas Poulos",
        "Benita Sjogren",
        "Robert Spitale",
        "Darci Trader",
        "Qun-Yong Zhou",
    ],

    "UCI Developmental & Cell Biology": [
        "Kavita Arora",
        "Scott Atwood",
        "Lee Bardwell",
        "Bruce Blumberg",
        "Ken W. Cho",
        "Aimee Lara Edinger",
        "Dae Seok Eom",
        "Steven P. Gross",
        "Seungsoo Kim",
        "Piotr Konieczny",
        "Evgeny Kvon",
        "Pablo Lara Gonzalez",
        "Grant R. MacGregor",
        "Michael J. Parsons",
        "Maksim Plikus",
        "Thomas F. Schilling",
        "Xiaoyu Shi",
        "Christine Suetterlin",
        "Sha Sun",
        "Katherine L. Thompson-Peer",
        "Wenqi Wang",
        "Rahul Warrior",
    ],

    "UCI Systems Biology": [
        "Haleh Alimohamadi",
        "Olivier Cinquin",
        "Arthur D. Lander",
    ],

    "UCI Environmental & Occupational Health": [
        "Scott Bartell",
        "Saurabh Chatterjee",
        "Andrea De Vizcaya Ruiz",
        "Rufus Edwards",
        "Jill Johnston",
        "Masashi Kitazawa",
        "Karen Lincoln",
        "Ulrike Luderer",
        "Marizen Ramirez",
        "David Richardson",
        "Nicole Sparks",
        "Veronica Vieira",
        "Jun Wu",
    ],

    "UCI Health, Society & Behavior": [
        "Bernadette Boden-Albala",
        "Tim Bruckner",
        "Jason A. Douglas",
        "Alein Haro-Ramos",
        "Suellen Hopfer",
        "Jessica Jones-Smith",
        "Cynthia Lakon",
        "Alana LeBrón",
        "Brandy Lipton",
        "Brittany Morey",
        "Denise Diaz Payán",
        "Annie Ro",
        "Dylan Roby",
        "Sora Park Tanjasiri",
        "Leigh Turner",
        "Kristina Uban",
    ],
}
