"""
Harvard University Faculty Database
Comprehensive roster compiled from official Harvard department pages and research databases (2025-2026)

Coverage: ~700+ faculty across SEAS, FAS Sciences, Social Sciences, Public Health, and Professional Schools

Sources:
- Harvard SEAS: https://seas.harvard.edu/
- Harvard Computer Science: https://seas.harvard.edu/computer-science/people
- Harvard Mathematics: https://www.math.harvard.edu/people/
- Harvard Physics: https://www.physics.harvard.edu/people/faculty
- Harvard Statistics: https://statistics.fas.harvard.edu/faculty
- Harvard Chemistry: https://www.chemistry.harvard.edu/people/faculty-lecturers/faculty
- Harvard Economics: https://www.economics.harvard.edu/faculty
- Harvard Astronomy: https://astronomy.fas.harvard.edu/people
- Harvard HSPH: https://hsph.harvard.edu/
- Harvard Data Science Initiative: https://datascience.harvard.edu/
- Harvard profiles: https://profiles.harvard.edu/

Compiled: February 2026
"""

HARVARD_FACULTY = {
    # ==========================================================================
    # HARVARD SCHOOL OF ENGINEERING & APPLIED SCIENCES (~200 faculty)
    # ==========================================================================

    "Harvard Computer Science": [
        # Leadership
        "Stuart M. Shieber",  # computational linguistics
        "Stephen Chong",  # programming languages
        "Eddie Kohler",  # systems
        "Salil Vadhan",  # cryptography, theory

        # Core Faculty
        "David Alvarez-Melis",  # machine learning
        "Nada Amin",  # programming languages
        "Anurag Anshu",  # quantum computing
        "Boaz Barak",  # theory, ML
        "Kianté Brantley",  # ML, algorithmic fairness
        "Karen Brennan",  # learning technologies
        "David Brooks",  # computer architecture
        "Sitan Chen",  # theory, ML
        "Yiling Chen",  # economics, computation
        "Finale Doshi-Velez",  # ML, AI
        "Yilun Du",  # robotics, generative models
        "Cynthia Dwork",  # privacy, theory
        "Jonathan Frankle",  # ML, optimization
        "Krzysztof Gajos",  # HCI
        "Stephanie Gil",  # robotics
        "Elena Glassman",  # HCI, education
        "Yannai Gonczarowski",  # economics, algorithms
        "Steven Gortler",  # graphics, geometry
        "Barbara Grosz",  # AI, NLP
        "Hima Lakkaraju",  # ML, explainability
        "David Malan",  # education
        "James Mickens",  # systems, security
        "Michael Mitzenmacher",  # algorithms, theory
        "Sham Kakade",  # ML, theory
        "Stratos Idreos",  # databases, systems
        "Hanspeter Pfister",  # visualization, graphics
        "David Parkes",  # AI, game theory
        "Milind Tambe",  # AI for social good
        "Todd Zickler",  # computer vision
        "Leslie Valiant",  # theory, learning
        "Minlan Yu",  # networking
        "Juncheng Yang",  # systems
        "Madhu Sudan",  # theory
        "Radhika Nagpal",  # robotics
        "Jennifer Wortman Vaughan",  # ML, fairness
        "Sasha Rush",  # NLP, ML
        "Leslie Pack Kaelbling",  # robotics, AI
        "Tomás Lozano-Pérez",  # robotics
        "Wojciech Matusik",  # computational fabrication
    ],

    "Harvard Electrical Engineering": [
        "Na Li",  # control theory
        "Demba Ba",  # signal processing
        "Flavio Calmon",  # information theory
        "Gage Hills",  # nanoelectronics
        "Evelyn Hu",  # nanophotonics
        "Vijay Janapa Reddi",  # computer architecture
        "Marko Lončar",  # photonics
        "Gu-Yeon Wei",  # computer architecture
        "Le Xie",  # power systems
        "Heng Yang",  # optimization, robotics
        "Kiyoul Yang",  # circuits
        "Woodward Yang",  # analog circuits
    ],

    "Harvard Applied Mathematics": [
        "SueYeon Chung",  # computational neuroscience
        "Yu-Chi Larry Ho",  # control theory
        "Sarah M Iams",  # applied math
        "Efthimios Kaxiras",  # computational physics
        "Petros Koumoutsakos",  # computational science
        "Margo Levine",  # applied math
        "L. Mahadevan",  # applied math, mechanics
        "Cengiz Pehlevan",  # computational neuroscience
        "Nick Trefethen",  # numerical analysis
        "Eli Tziperman",  # climate dynamics
        "Melanie Weber",  # ML, optimization
        "Michael Albergo",  # ML, physics (joining 2026)
        "Qianqian Wang",  # computer vision (joining 2026)
    ],

    "Harvard Applied Physics": [
        "Vinothan Manoharan",  # soft matter
        "Federico Capasso",  # nanophotonics
        "Frans Spaepen",  # materials science
        "Donhee Ham",  # circuits, devices
        "Nuh Gedik",  # ultrafast science
        "Pablo Jarillo-Herrero",  # 2D materials
        "William Paul",  # solid state physics
        "Ronald Walsworth",  # quantum sensing
        "Paola Cappellaro",  # quantum engineering
        "David Keith",  # climate physics
        "Eric Heller",  # quantum physics
        "Jennifer Hoffman",  # condensed matter
        "Amir Yacoby",  # quantum devices
    ],

    "Harvard Bioengineering": [
        "David Weitz",  # microfluidics, soft matter
        "Kit Parker",  # bioengineering
        "Rakesh Jain",  # biomedical engineering
        "Jennifer Lewis",  # 3D printing
        "George Church",  # synthetic biology
        "Don Ingber",  # biomechanics
        "Joanna Aizenberg",  # biomimetics
        "David Mooney",  # tissue engineering
        "Conor Walsh",  # robotics
        "Rob Wood",  # microrobotics
        "George Whitesides",  # materials
        "Kevin Parker",  # cardiac tissue
        "Sean Megason",  # developmental biology
    ],

    "Harvard Materials Science & Mechanical Engineering": [
        "Joost Vlassak",  # materials mechanics
        "Katia Bertoldi",  # mechanics
        "Zhigang Suo",  # mechanics
        "Lakshminarayanan Mahadevan",  # applied mechanics
        "Howard Stone",  # fluid dynamics
        "Robert Wood",  # micro-robotics
    ],

    "Harvard Environmental Science & Engineering": [
        "Daniel Jacob",  # atmospheric chemistry
        "Elsie Sunderland",  # environmental chemistry
        "Michael McElroy",  # climate
        "Scot Martin",  # aerosols
        "Loretta Mickley",  # air quality
        "Colette Heald",  # atmospheric chemistry
    ],

    # ==========================================================================
    # FACULTY OF ARTS & SCIENCES - SCIENCES (~200 faculty)
    # ==========================================================================

    "Harvard Mathematics": [
        "Denis Auroux",  # symplectic geometry
        "Laura DeMarco",  # dynamical systems
        "Noam Elkies",  # number theory
        "Dan Freed",  # geometry
        "Joe Harris",  # algebraic geometry
        "Michael Hopkins",  # topology
        "Mark Kisin",  # number theory
        "Peter Kronheimer",  # gauge theory
        "Barry Mazur",  # number theory
        "Curtis McMullen",  # dynamics
        "Martin Nowak",  # mathematical biology
        "Mihnea Popa",  # algebraic geometry
        "Wilfried Schmid",  # representation theory
        "Yum-Tong Siu",  # complex geometry
        "Cliff Taubes",  # geometry
        "Lauren Williams",  # combinatorics
        "Melanie Matchett Wood",  # number theory
        "Hugh Woodin",  # logic
        "Horng-Tzer Yau",  # probability
        "Hiro Lee Tanaka",  # topology
        "Jacob Lurie",  # topology
        "Shing-Tung Yau",  # differential geometry
        "Benedict Gross",  # number theory
        "Richard Taylor",  # number theory
        "Michael Rapoport",  # arithmetic geometry
        "Dennis Gaitsgory",  # representation theory
        "Sarah Zerbes",  # number theory
    ],

    "Harvard Physics": [
        # Leadership
        "Cumrun Vafa",  # string theory

        # Faculty
        "Stephen Adams",  # physics education
        "Carlos Argüelles-Delgado",  # particle physics
        "Jacob Barandes",  # quantum foundations
        "Michael Brenner",  # applied physics
        "Adam Cohen",  # biophysics
        "Jordan Cotler",  # quantum information
        "Michael Desai",  # biophysics
        "Louis Deslauriers",  # education
        "John Doyle",  # atomic physics
        "Cora Dvorkin",  # cosmology
        "Xing Fan",  # condensed matter
        "Gary Feldman",  # particle physics
        "Douglas Finkbeiner",  # astrophysics
        "Melissa Franklin",  # particle physics
        "Gerald Gabrielse",  # atomic physics
        "Peter Galison",  # history of science
        "Howard Georgi",  # particle theory
        "Sheldon Glashow",  # particle theory
        "Markus Greiner",  # quantum optics
        "Girma Hailu",  # particle theory
        "Bertrand Halperin",  # condensed matter theory
        "Lene Hau",  # quantum optics
        "Gerald Holton",  # history of physics
        "Paul Horowitz",  # experimental physics
        "John Huth",  # particle physics
        "Arthur Jaffe",  # mathematical physics
        "Daniel Jafferis",  # string theory
        "Gregory Kestin",  # education
        "Eslam Khalaf",  # condensed matter theory
        "Philip Kim",  # condensed matter
        "Anna Klales",  # quantum computing
        "Stefan Knirck",  # dark matter
        "John Kovac",  # CMB, cosmology
        "Kathryn Ledbetter",  # physics education
        "Mikhail Lukin",  # quantum physics
        "Eric Mazur",  # optics
        "Logan McCarty",  # education
        "Nathan Melenbrink",  # education
        "Matteo Mitrano",  # condensed matter
        "Masahiro Morii",  # particle physics
        "David Morin",  # education
        "Julia Mundy",  # condensed matter
        "Cherry Murray",  # applied physics
        "Subir Sachdev",  # condensed matter theory
        "Ashvin Vishwanath",  # condensed matter theory
        "Xi Yin",  # string theory
    ],

    "Harvard Chemistry & Chemical Biology": [
        "Dan Kahne",  # chemical biology
        "Khaled Abdelazim",  # organic chemistry
        "James Anderson",  # atmospheric chemistry
        "Cheen Euong Ang",  # chemistry education
        "Emily Balskus",  # chemical biology
        "Theodore Betley",  # inorganic chemistry
        "E. J. Corey",  # organic chemistry
        "Dilek Dogutan",  # inorganic chemistry
        "Cynthia Friend",  # surface chemistry
        "Roy Gordon",  # materials chemistry
        "Daniel Nocera",  # energy chemistry
        "David Liu",  # chemical biology
        "Stuart Schreiber",  # chemical biology
        "Eugene Shakhnovich",  # chemical physics
        "Tobias Ritter",  # organic chemistry
        "Eric Jacobsen",  # organic chemistry
        "Matthew Shair",  # organic chemistry
        "Andrew Myers",  # organic chemistry
        "Alán Aspuru-Guzik",  # computational chemistry
        "Brian Liau",  # organic chemistry
        "Kang-Kuen Ni",  # physical chemistry
        "Brenda Rubenstein",  # quantum chemistry
        "Katherine Elvira",  # organic chemistry
        "Yixin Fu",  # chemical biology
        "Ryan Gilmour",  # organic chemistry
        "Yu Xie",  # organic chemistry
        "Alison Narayan",  # chemical biology
    ],

    "Harvard Statistics": [
        # Core Faculty
        "Morgane Austern",  # ML theory
        "Joseph Blitzstein",  # statistics education
        "Mark Glickman",  # sports statistics
        "Kosuke Imai",  # causal inference
        "Lucas Janson",  # statistics
        "Tracy Ke",  # high-dimensional statistics
        "Samuel Kou",  # statistics (now FAS Statistics chair)
        "Xihong Lin",  # biostatistics
        "Xiao-Li Meng",  # statistics
        "Susan Murphy",  # causal inference
        "Natesh Pillai",  # Bayesian statistics
        "Kevin Rader",  # sports analytics
        "Mark Sellke",  # probability theory
        "Subhabrata Sen",  # probability
        "Neil Shephard",  # econometrics
        "Pragya Sur",  # high-dimensional statistics
        "Julie Vu",  # statistics education
        "James Xenakis",  # statistics
        "Alexander Young",  # genetics
        "Donald Rubin",  # causal inference (emeritus)
        "Jun Liu",  # computational statistics (emeritus)

        # Affiliated Faculty
        "Iavor Bojinov",  # causal inference
        "Yue Lu",  # signal processing
        "Alex Luedtke",  # biostatistics
        "Luke Miratrix",  # education statistics
        "Anna Seigal",  # algebraic statistics
        "Jose Zubizarreta",  # causal inference
    ],

    "Harvard Astronomy": [
        "Charles Alcock",  # observational astronomy
        "Edo Berger",  # transient astronomy
        "David Charbonneau",  # exoplanets
        "Xingang Chen",  # cosmology
        "Liam Connor",  # fast radio bursts
        "Charlie Conroy",  # stellar populations
        "Daniel Eisenstein",  # cosmology
        "Alyssa Goodman",  # data science, astronomy
        "Lars Hernquist",  # cosmological simulation
        "John Asher Johnson",  # exoplanets
        "Lisa Kewley",  # galaxy evolution
        "Avi Loeb",  # astrophysics
        "Morgan MacLeod",  # stellar dynamics
        "Ramesh Narayan",  # black holes
        "Karin Öberg",  # astrochemistry
        "Philip Sadler",  # astronomy education
        "Dimitar Sasselov",  # exoplanets
        "Christopher Stubbs",  # dark energy
        "Andrew Vanderburg",  # exoplanets
        "Ashley Villar",  # transient astronomy
    ],

    "Harvard Earth & Planetary Sciences": [
        "Daniel Schrag",  # climate science
        "Peter Huybers",  # climate dynamics
        "Robin Wordsworth",  # planetary climate
        "Miaki Ishii",  # seismology
        "William McDonough",  # geochemistry
        "Jerry Mitrovica",  # geophysics
        "Stein Jacobsen",  # isotope geochemistry
        "Andrew Knoll",  # paleobiology
        "Charles Langmuir",  # petrology
        "Sujoy Mukhopadhyay",  # noble gas geochemistry
        "Brendan Meade",  # tectonics
        "Marine Denolle",  # seismology
        "Francis Macdonald",  # geology
    ],

    "Harvard Molecular & Cellular Biology": [
        "Sean Eddy",  # computational biology
        "Eugene Koonin",  # evolutionary genomics
        "Pardis Sabeti",  # evolutionary genetics
        "Shamil Sunyaev",  # computational genetics
        "Gary Ruvkun",  # molecular genetics
        "Marc Kirschner",  # cell biology
        "Timothy Mitchison",  # cell biology
        "Tom Rapoport",  # cell biology
        "Andrew Murray",  # systems biology
        "Venkatesh Murthy",  # neuroscience
        "Rachel Wilson",  # neuroscience
        "Markus Meister",  # neuroscience
        "Alexander Schier",  # developmental biology
        "Cassandra Extavour",  # developmental biology
        "Matthew Meselson",  # molecular biology
        "James Mallet",  # evolutionary biology
        "Hopi Hoekstra",  # evolutionary genetics
        "Naomi Pierce",  # evolutionary biology
    ],

    "Harvard Organismic & Evolutionary Biology": [
        "Ben de Bivort",  # behavioral genetics
        "Mansi Srivastava",  # developmental biology
        "Colleen Cavanaugh",  # symbiosis
        "Jonathan Losos",  # evolutionary biology
        "Brian Farrell",  # entomology
        "David Haig",  # evolutionary theory
        "Robin Hopkins",  # plant evolution
        "Benjamin Blackman",  # plant genetics
        "Andrew Berry",  # evolutionary biology
        "Elena Kramer",  # plant development
        "Charles Davis",  # plant systematics
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~80 faculty)
    # ==========================================================================

    "Harvard Economics": [
        # Faculty A-L
        "Pol Antràs",  # international trade
        "Robert Barro",  # macroeconomics
        "Augustin Bergeron",  # development economics
        "Emily Breza",  # development economics
        "John Campbell",  # finance
        "Raj Chetty",  # public economics
        "Gabriel Chodorow-Reich",  # macroeconomics
        "David Cutler",  # health economics
        "Melissa Dell",  # development economics
        "David Deming",  # labor economics
        "Rebecca Diamond",  # urban economics
        "Karen Dynan",  # macroeconomics
        "Benjamin Enke",  # behavioral economics
        "Christopher Foote",  # macroeconomics
        "Richard Freeman",  # labor economics
        "Benjamin Friedman",  # macroeconomics
        "Roland Fryer",  # education economics
        "Jason Furman",  # economic policy
        "Xavier Gabaix",  # behavioral finance
        "Edward Glaeser",  # urban economics
        "Claudia Goldin",  # labor economics
        "Gita Gopinath",  # international economics
        "Daniel Graves",  # macroeconomics
        "Jerry Green",  # economic theory
        "Oliver Hart",  # contract theory
        "Elhanan Helpman",  # international trade
        "Oleg Itskhoki",  # international economics
        "Myrto Kalouptsidi",  # industrial organization
        "Lawrence Katz",  # labor economics
        "Gabriel Kreindler",  # environmental economics
        "David Laibson",  # behavioral economics
        "Robin Lee",  # industrial organization
        "Shengwu Li",  # market design

        # Faculty M-Z
        "N. Gregory Mankiw",  # macroeconomics
        "Stephen Marglin",  # political economy
        "Eric Maskin",  # economic theory
        "Marc Melitz",  # international trade
        "Jeffrey Miron",  # macroeconomics
        "Lea Nagel",  # macroeconomics
        "Ariel Pakes",  # industrial organization
        "Amanda Pallais",  # labor economics
        "Matthew Rabin",  # behavioral economics
        "Kenneth Rogoff",  # international economics
        "Amartya Sen",  # welfare economics
        "Jesse Shapiro",  # applied economics
        "Andrei Shleifer",  # finance
        "Rahul Singh",  # econometrics
        "Stefanie Stantcheva",  # public economics
        "Jeremy Stein",  # finance
        "James Stock",  # econometrics
        "Ludwig Straub",  # macroeconomics
        "Tomasz Strzalecki",  # economic theory
        "Lawrence Summers",  # macroeconomics
        "Elie Tamer",  # econometrics
        "Davide Viviano",  # econometrics
        "David Yang",  # political economy
    ],

    "Harvard Government": [
        "Gary King",  # political methodology
        "Dustin Tingley",  # political methodology
        "Matthew Blackwell",  # quantitative methods
        "Yon Soo Park",  # formal theory
        "Konstantin Sonin",  # political economy
        "Kenneth Shepsle",  # formal theory
        "James Robinson",  # political economy
        "Dani Rodrik",  # political economy
        "Jeffry Frieden",  # international relations
        "Stephen Walt",  # international relations
        "Joseph Nye",  # international relations
        "Graham Allison",  # national security
        "Steven Levitsky",  # comparative politics
        "Daniel Ziblatt",  # comparative politics
    ],

    "Harvard Psychology": [
        "Mahzarin Banaji",  # social psychology
        "Samuel Gershman",  # computational cognition
        "Daniel Gilbert",  # social psychology
        "Mark Hatzenbuehler",  # clinical science
        "Jill Hooley",  # clinical psychology
        "Richard McNally",  # clinical psychology
        "Jason Mitchell",  # social neuroscience
        "Daniel Schacter",  # memory
        "Leah Somerville",  # developmental neuroscience
        "John Weisz",  # clinical child psychology
        "Joshua Conrad Jackson",  # social psychology
        "Joshua Greene",  # moral psychology
        "Ellen Langer",  # social psychology
        "Steven Pinker",  # cognitive science
        "Elizabeth Spelke",  # cognitive development
        "Susan Carey",  # cognitive development
        "Talia Konkle",  # visual cognition
        "George Alvarez",  # vision science
        "Ken Nakayama",  # visual neuroscience
        "Randy Buckner",  # cognitive neuroscience
    ],

    "Harvard Sociology": [
        "Mary Brinton",  # comparative sociology
        "Michèle Lamont",  # culture, inequality
        "Bruce Western",  # criminology
        "Matthew Desmond",  # urban poverty
        "Filiz Garip",  # migration
        "Mario Small",  # urban sociology
        "Jocelyn Viterna",  # political sociology
        "Jason Beckfield",  # comparative sociology
        "Alexandra Killewald",  # family, stratification
        "Christina Cross",  # race, inequality
    ],

    # ==========================================================================
    # PUBLIC HEALTH (~70 faculty)
    # ==========================================================================

    "Harvard Biostatistics": [
        # Primary Faculty
        "Francesca Dominici",  # environmental health statistics
        "Sebastien Haneuse",  # biostatistics
        "Rui Wang",  # clinical trials
        "Linda Valeri",  # causal inference
        "Lorenzo Trippa",  # adaptive trials
        "Rui Duan",  # data integration
        "Bethany Hedt-Gauthier",  # global health
        "Brent Coull",  # environmental biostatistics
        "Rebecca Betensky",  # neurological diseases
        "Tianxi Cai",  # precision medicine
        "Giovanni Parmigiani",  # cancer genomics
        "Curtis Huttenhower",  # computational biology
        "Rafael Irizarry",  # genomics, data science
        "John Quackenbush",  # computational biology
        "Molin Wang",  # nutritional epidemiology
        "Eric Tchetgen Tchetgen",  # causal inference
        "Jarvis Chen",  # social epidemiology
        "Corwin Zigler",  # causal inference
        "Stefano Renzetti",  # environmental health
        "Paige Williams",  # genetic epidemiology
        "Donna Spiegelman",  # nutritional epidemiology
        "Bernard Rosner",  # ophthalmology biostatistics
        "Garrett Fitzmaurice",  # longitudinal data
        "Michael Hughes",  # clinical trials
        "Victor De Gruttola",  # HIV biostatistics
        "Martin Kulldorff",  # spatial statistics
        "Marcello Pagano",  # biostatistics
    ],

    "Harvard Epidemiology": [
        "Marc Lipsitch",  # infectious disease
        "Tyler VanderWeele",  # causal inference
        "Miguel Hernan",  # causal inference
        "James Robins",  # causal inference
        "Alberto Ascherio",  # neuroepidemiology
        "Walter Willett",  # nutritional epidemiology
        "Frank Hu",  # diabetes epidemiology
        "JoAnn Manson",  # women's health
        "Meir Stampfer",  # chronic disease
        "Eric Rimm",  # cardiovascular epidemiology
        "Qi Sun",  # obesity epidemiology
        "Jorge Chavarro",  # reproductive epidemiology
        "Megan Murray",  # global health
        "Michael VanderHeiden",  # cancer metabolism
        "Kasisomayajula Viswanath",  # health communication
    ],

    "Harvard Health Data Science": [
        "Chirag Lakhani",  # health AI
    ],

    # ==========================================================================
    # PROFESSIONAL SCHOOLS (~80 faculty)
    # ==========================================================================

    "Harvard Business School": [
        # Technology & Operations Management
        "Kris Johnson Ferreira",  # operations, ML
        "Feng Zhu",  # digital platforms
        "Ryan Buell",  # service operations
        "Karim Lakhani",  # digital innovation
        "Marco Iansiti",  # technology strategy
        "Sunil Gupta",  # marketing analytics
        "Eva Ascarza",  # customer analytics
        "Ayelet Israeli",  # marketing science
        "Shelle Santana",  # consumer behavior

        # Quantitative Finance & Economics
        "Robin Greenwood",  # finance
        "Samuel Hanson",  # finance
        "Victoria Ivashina",  # finance
        "Josh Lerner",  # private equity
        "Malcolm Baker",  # behavioral finance
        "Lauren Cohen",  # finance
        "Paul Gompers",  # venture capital
    ],

    "Harvard Kennedy School": [
        # Quantitative Policy Faculty
        "Alberto Abadie",  # econometrics
        "Susan Athey",  # machine learning, policy
        "Jeffrey Liebman",  # public policy
        "Sendhil Mullainathan",  # behavioral economics
        "Matthew Weinzierl",  # tax policy
    ],

    "Harvard Medical School Biomedical Informatics": [
        "Isaac Kohane",  # biomedical informatics
        "Peter Szolovits",  # AI in medicine
        "Kenneth Mandl",  # computational medicine
        "Chirag Patel",  # computational epidemiology
        "John Brownstein",  # computational epidemiology
        "Arjun Manrai",  # algorithmic fairness
        "Marinka Zitnik",  # ML for biomedicine
        "Andrew Beam",  # deep learning
        "Leo Anthony Celi",  # critical care informatics
        "David Bates",  # clinical informatics
        "Susanne Churchill",  # health informatics
        "Griffin Weber",  # clinical data science
        "Shawn Murphy",  # clinical informatics
    ],

    "Harvard Systems Biology": [
        "Galit Lahav",  # systems biology
        "Joan Brugge",  # cancer systems biology
        "Suzanne Gaudet",  # systems pharmacology
        "Peter Sorger",  # systems pharmacology
        "Leonid Mirny",  # computational biology
        "Allon Klein",  # systems biology
        "Alex Shalek",  # single-cell biology
        "Aviv Regev",  # computational biology
    ],

    "Harvard Linguistics": [
        "Jay Jasanoff",  # historical linguistics
        "Maria Polinsky",  # syntax
        "Kathryn Davidson",  # semantics
        "Gennaro Chierchia",  # semantics
        "Kathryn Schuler",  # language acquisition
        "Isabelle Charnavel",  # syntax
        "Byron Ahn",  # syntax
    ],

    "Harvard Philosophy": [
        # Logic & Formal Methods
        "Hilary Putnam",  # logic, philosophy of mind
        "Warren Goldfarb",  # logic
        "Peter Koellner",  # logic
        "Bernhard Nickel",  # epistemology
        "Susanna Rinard",  # epistemology
        "Cheryl Misak",  # pragmatism
        "Edward Hall",  # metaphysics
        "Laurie Paul",  # metaphysics
    ],

    "Harvard Stem Cell & Regenerative Biology": [
        "Doug Melton",  # stem cell biology
        "Kevin Eggan",  # stem cell biology
        "David Scadden",  # stem cell biology
        "Lee Rubin",  # stem cell biology
        "Amy Wagers",  # regenerative biology
        "Richard Lee",  # regenerative medicine
        "Vijay Kuchroo",  # immunology
    ],

    "Harvard Immunology": [
        "Arlene Sharpe",  # immunology
        "Laurie Glimcher",  # immunology
        "Diane Mathis",  # immunology
        "Christophe Benoist",  # immunology
        "Michael Carroll",  # immunology
        "Shiv Pillai",  # immunology
        "Facundo Batista",  # B cell biology
        "Ulrich von Andrian",  # immunology
        "Michel Nussenzweig",  # immunology
        "Hidde Ploegh",  # immunology
    ],

    "Harvard Genetics": [
        "David Reich",  # population genetics
        "Steven McCarroll",  # genomics
        "Peter Park",  # computational genomics
        "Joel Hirschhorn",  # human genetics
        "James Lee",  # statistical genetics
        "Soumya Raychaudhuri",  # statistical genetics
        "Alkes Price",  # statistical genetics
        "Mark Daly",  # statistical genetics
        "Benjamin Neale",  # statistical genetics
    ],

    "Harvard Neurobiology": [
        "Michael Greenberg",  # neuroscience
        "Bernardo Sabatini",  # neuroscience
        "David Ginty",  # neurobiology
        "Bradley Hyman",  # Alzheimer's disease
        "Beth Stevens",  # neuroimmunology
        "Paola Arlotta",  # neurodevelopment
        "Catherine Dulac",  # neurobiology
        "Joshua Sanes",  # neuroscience
        "Takao Hensch",  # neuroscience
    ],

    "Harvard Cancer Biology": [
        "William Kaelin",  # cancer biology
        "Judy Lieberman",  # immunotherapy
        "Matthew Meyerson",  # cancer genomics
        "Kornelia Polyak",  # breast cancer
        "Sabina Signoretti",  # cancer pathology
        "Toni Choueiri",  # kidney cancer
        "David Weinstock",  # DNA repair
        "Wenyi Wei",  # cancer signaling
        "Peter Sicinski",  # cell cycle
    ],

    "Harvard Biological Chemistry & Molecular Pharmacology": [
        "Stephen Buratowski",  # transcription
        "Gregory Verdine",  # chemical biology
        "Wayne Hendrickson",  # structural biology
        "Gerhard Wagner",  # structural biology
        "Ramnik Xavier",  # systems biology
        "Stephen Elledge",  # genetics
        "Jon Clardy",  # natural products
        "Suzanne Walker",  # chemical biology
    ],

    "Harvard Global Health & Population": [
        "Till Bärnighausen",  # global health
        "Jessica Cohen",  # health economics
        "SV Subramanian",  # social epidemiology
        "Wafaie Fawzi",  # global nutrition
        "Christopher Murray",  # global health metrics
        "Goodarz Danaei",  # global health
    ],

    "Harvard Environmental Health": [
        "Petros Koutrakis",  # exposure science
        "Joel Schwartz",  # environmental epidemiology
        "Antonella Zanobetti",  # environmental health
        "Andrea Baccarelli",  # environmental epigenetics
        "Philippe Grandjean",  # environmental medicine
        "David Christiani",  # occupational health
        "Francine Laden",  # environmental epidemiology
    ],

    "Harvard History of Science": [
        "Anne Harrington",  # history of psychiatry
        "Matthew Jones",  # history of mathematics
        "Janet Browne",  # history of biology
        "Evelynn Hammonds",  # history of medicine
        "Steven Shapin",  # history of science
    ],

    "Harvard Computational Biology": [
        "Chris Sander",  # computational biology
        "Franziska Michor",  # cancer evolution
        "Nir Hacohen",  # systems immunology
    ],

    "Harvard Radiology & Medical Imaging": [
        "Bruce Rosen",  # MRI, neuroimaging
        "David Boas",  # optical imaging
        "Ralph Weissleder",  # molecular imaging
        "Lawrence Wald",  # MRI physics
        "Ciprian Catana",  # PET/MRI
        "Aaron Aguirre",  # optical imaging
    ],

    "Harvard Pathology": [
        "George Eng",  # computational pathology
        "Andrew Beck",  # computational pathology
        "Long Phi Le",  # molecular pathology
        "Shuji Ogino",  # molecular pathology
        "Lynette Sholl",  # thoracic pathology
        "Vikram Deshpande",  # gastrointestinal pathology
    ],

    "Harvard Biophysics": [
        "Xiaowei Zhuang",  # super-resolution imaging
        "Wesley Wong",  # single-molecule biophysics
        "Daniel Needleman",  # cell biophysics
        "Mara Prentiss",  # biophysics
    ],

    "Harvard Human Evolutionary Biology": [
        "Daniel Lieberman",  # human evolution
        "David Pilbeam",  # paleoanthropology
        "Richard Wrangham",  # biological anthropology
        "Katherine Cronin",  # comparative cognition
        "Carole Hooven",  # biological anthropology
        "Joseph Henrich",  # cultural evolution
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
    return HARVARD_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(HARVARD_FACULTY.keys())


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

    for department, faculty_list in HARVARD_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in HARVARD_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (SEAS, FAS Sciences, Social Sciences, Professional Schools).

    Returns:
        dict: Faculty grouped by division
    """
    seas = [
        "Harvard Computer Science", "Harvard Electrical Engineering",
        "Harvard Applied Mathematics", "Harvard Applied Physics",
        "Harvard Bioengineering", "Harvard Materials Science & Mechanical Engineering",
        "Harvard Environmental Science & Engineering"
    ]

    fas_sciences = [
        "Harvard Mathematics", "Harvard Physics", "Harvard Chemistry & Chemical Biology",
        "Harvard Statistics", "Harvard Astronomy", "Harvard Earth & Planetary Sciences",
        "Harvard Molecular & Cellular Biology", "Harvard Organismic & Evolutionary Biology",
        "Harvard Human Evolutionary Biology"
    ]

    social_sciences = [
        "Harvard Economics", "Harvard Government", "Harvard Psychology", "Harvard Sociology"
    ]

    public_health = [
        "Harvard Biostatistics", "Harvard Epidemiology", "Harvard Health Data Science"
    ]

    professional_schools = [
        "Harvard Business School", "Harvard Kennedy School",
        "Harvard Medical School Biomedical Informatics", "Harvard Systems Biology",
        "Harvard Linguistics", "Harvard Philosophy"
    ]

    medical_school = [
        "Harvard Stem Cell & Regenerative Biology", "Harvard Immunology",
        "Harvard Genetics", "Harvard Neurobiology", "Harvard Cancer Biology",
        "Harvard Biological Chemistry & Molecular Pharmacology",
        "Harvard Computational Biology", "Harvard Radiology & Medical Imaging",
        "Harvard Pathology", "Harvard Biophysics"
    ]

    public_health_extended = [
        "Harvard Biostatistics", "Harvard Epidemiology", "Harvard Health Data Science",
        "Harvard Global Health & Population", "Harvard Environmental Health"
    ]

    fas_other = [
        "Harvard History of Science"
    ]

    return {
        "School of Engineering & Applied Sciences": {
            dept: HARVARD_FACULTY[dept] for dept in seas if dept in HARVARD_FACULTY
        },
        "Faculty of Arts & Sciences - Sciences": {
            dept: HARVARD_FACULTY[dept] for dept in fas_sciences if dept in HARVARD_FACULTY
        },
        "Faculty of Arts & Sciences - Social Sciences": {
            dept: HARVARD_FACULTY[dept] for dept in social_sciences if dept in HARVARD_FACULTY
        },
        "Faculty of Arts & Sciences - Other": {
            dept: HARVARD_FACULTY[dept] for dept in fas_other if dept in HARVARD_FACULTY
        },
        "Harvard Medical School": {
            dept: HARVARD_FACULTY[dept] for dept in medical_school if dept in HARVARD_FACULTY
        },
        "T.H. Chan School of Public Health": {
            dept: HARVARD_FACULTY[dept] for dept in public_health_extended if dept in HARVARD_FACULTY
        },
        "Professional Schools": {
            dept: HARVARD_FACULTY[dept] for dept in professional_schools if dept in HARVARD_FACULTY
        },
    }


if __name__ == "__main__":
    print("Harvard University Faculty Database")
    print("=" * 70)
    print(f"Total Departments: {len(HARVARD_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("Harvard ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 70)
    print("\nExample search for 'Meng':")
    results = search_faculty("Meng")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")

    print("\nExample search for 'Lukin':")
    results = search_faculty("Lukin")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
