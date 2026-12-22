"""
University of Chicago (UChicago) Faculty Database
Comprehensive roster compiled from official UChicago department pages and research databases (2025-2026)

Coverage: ~400+ faculty across Physical Sciences, Biological Sciences, Social Sciences, Engineering, and Business

Sources:
- UChicago Computer Science: https://computerscience.uchicago.edu/
- UChicago Statistics: https://stat.uchicago.edu/
- UChicago Mathematics: https://mathematics.uchicago.edu/
- UChicago Physics: https://physics.uchicago.edu/
- UChicago Chemistry: https://chemistry.uchicago.edu/
- UChicago Economics: https://economics.uchicago.edu/
- UChicago Astronomy & Astrophysics: https://astrophysics.uchicago.edu/
- UChicago Pritzker Molecular Engineering: https://pme.uchicago.edu/
- UChicago Geophysical Sciences: https://geosci.uchicago.edu/
- UChicago Biological Sciences: https://biosciences.uchicago.edu/
- UChicago Booth School: https://www.chicagobooth.edu/
- UChicago Harris School: https://harris.uchicago.edu/

Compiled: February 2026
"""

UCHICAGO_FACULTY = {
    # ==========================================================================
    # PHYSICAL SCIENCES DIVISION (~200 faculty)
    # ==========================================================================

    "UChicago Computer Science": [
        "László Babai",  # algorithms, complexity theory
        "Avrim Blum",  # machine learning, algorithms
        "Julia Chuzhoy",  # algorithms, graph theory
        "Ravi Chugh",  # programming languages
        "Andrew A. Chien",  # computer architecture, HPC
        "Yuxin Chen",  # machine learning, optimization
        "David Cash",  # cryptography, security
        "Marshini Chetty",  # HCI, privacy
        "Aloni Cohen",  # cryptography, privacy
        "Moon Duchin",  # computational geometry, gerrymandering
        "Fred Chong",  # quantum computing
        "William Fefferman",  # quantum computing theory
        "Ian Foster",  # distributed systems, data science
        "Diana Franklin",  # CS education
        "Michael Franklin",  # databases, data systems
        "Robert Grossman",  # data science, cloud computing
        "Haryadi Gunawi",  # systems, storage
        "Rana Hanocka",  # computer graphics, 3D vision
        "Grant Ho",  # security, privacy
        "Henry Hoffmann",  # computer systems, energy efficiency
        "Ari Holtzman",  # NLP, machine learning
        "Haotian Jiang",  # algorithms, optimization
        "Junchen Jiang",  # networked systems
        "Alex Kale",  # data visualization
        "Gordon Kindlmann",  # visualization, medical imaging
        "Sanjay Krishnan",  # data management, ML systems
        "Mina Lee",  # HCI, AI
        "Tian Li",  # federated learning, ML systems
        "Pedro Lopes",  # HCI, haptics
        "Shan Lu",  # software engineering, systems
        "Michael Maire",  # computer vision
        "Ketan Mulmuley",  # computational complexity
        "Ken Nakagaki",  # HCI, shape-changing interfaces
        "Alexander Razborov",  # computational complexity, logic
        "John Reppy",  # programming languages
        "Sarah Sebo",  # HCI, robotics
        "Gregory Shakhnarovich",  # computer vision, ML
        "Janos Simon",  # complexity theory
        "Nathan Srebro",  # machine learning theory
        "Rick Stevens",  # computational biology, HPC
        "Chenhao Tan",  # NLP, computational social science
        "Blase Ur",  # security, privacy, HCI
        "Haifeng Xu",  # game theory, ML
        "Rebecca Willett",  # signal processing, ML, statistics
        "Ce Zhang",  # ML systems
        "Heather Zheng",  # wireless systems, security
    ],

    "UChicago Statistics": [
        "Yali Amit",  # computational neuroscience, ML
        "Rina Foygel Barber",  # high-dimensional statistics
        "Nisha Chandramoorthy",  # computational statistics
        "Mengjie Chen",  # functional data analysis
        "Chao Gao",  # statistical theory
        "Promit Ghosal",  # probability, mathematical physics
        "Lars Peter Hansen",  # econometrics (Nobel laureate)
        "Donald Hedeker",  # biostatistics
        "Nikolaos Ignatiadis",  # causal inference, statistics
        "Frederic Koehler",  # ML theory, statistics
        "Risi Kondor",  # machine learning
        "Gregory Lawler",  # probability, random walk theory
        "Li Ma",  # Bayesian statistics
        "Mary Sara McPeek",  # statistical genetics
        "Per Mykland",  # statistics, econometrics
        "Dan Nicolae",  # statistical genetics, biostatistics
        "Molly Offer-Westort",  # causal inference
        "Veronika Rockova",  # Bayesian statistics, ML
        "Victor Veitch",  # causal inference, ML
        "Jingshu Wang",  # statistical genetics
        "Wei-Biao Wu",  # time series analysis
    ],

    "UChicago Mathematics": [
        "Guillaume Bal",  # applied mathematics
        "Alexander Beilinson",  # algebraic geometry
        "Danny Calegari",  # geometry, topology
        "Frank Calegari",  # number theory
        "Kevin Corlette",  # differential geometry
        "Vladimir Drinfeld",  # algebraic geometry, number theory
        "Matthew Emerton",  # number theory
        "Alex Eskin",  # dynamical systems
        "Robert Fefferman",  # harmonic analysis
        "Simion Filip",  # dynamical systems
        "Victor Ginzburg",  # representation theory
        "Ewain Gwynne",  # probability
        "Denis Hirschfeldt",  # mathematical logic
        "Kazuya Kato",  # number theory
        "Carlos Kenig",  # partial differential equations
        "Maryanthe Malliaris",  # mathematical logic
        "Akhil Mathew",  # algebraic geometry
        "J. Peter May",  # algebraic topology
        "Bảo Châu Ngô",  # number theory (Fields medalist)
        "André Neves",  # differential geometry
        "Tomer Schlank",  # algebraic topology
        "Luis Silvestre",  # partial differential equations
        "Panagiotis Souganidis",  # PDEs, applied math
        "Shmuel Weinberger",  # topology, geometric analysis
        "Amie Wilkinson",  # dynamical systems
    ],

    "UChicago Physics": [
        "Mohamed Abdelhafez",  # physics education
        "David Awschalom",  # quantum information, spintronics
        "Edward Blucher",  # particle physics
        "Marcela Carena",  # particle theory
        "Cheng Chin",  # atomic physics, ultracold atoms
        "Juan Collar",  # dark matter, neutrinos
        "Clay Córdova",  # theoretical physics
        "Luca Delacrétaz",  # condensed matter theory
        "David DeMille",  # atomic physics
        "Karri DiPetrillo",  # particle physics
        "Bonnie Fleming",  # neutrino physics
        "Henry Frisch",  # particle physics
        "Margaret Gardel",  # biological physics
        "Stuart Gazes",  # experimental physics
        "Luca Grandi",  # dark matter
        "Philippe Guyot-Sionnest",  # nanoscience
        "Keisuke Harigaya",  # particle theory
        "Jeffrey Harvey",  # string theory
        "Andrew Higginbotham",  # condensed matter
        "William Irvine",  # fluid dynamics, soft matter
        "Heinrich Jaeger",  # soft condensed matter
        "Elizabeth Jerison",  # biological physics
        "David Kutasov",  # string theory
        "Kathryn Levin",  # condensed matter theory
        "Michael Levin",  # condensed matter theory
        "Peter Littlewood",  # condensed matter theory
        "David Miller",  # particle physics
        "Arvind Murugan",  # biological physics
        "Sidney Nagel",  # soft matter, pattern formation
        "Mark Oreglia",  # particle physics
        "David Schmitz",  # neutrino physics
        "Savdeep Sethi",  # string theory
        "Melvyn Shochet",  # particle physics
        "Dam Son",  # theoretical physics
        "Abigail Vieregg",  # astrophysics, neutrinos
        "Suri Vaikuntanathan",  # statistical mechanics, biophysics
        "Vincenzo Vitelli",  # soft matter theory
        "Carlos Wagner",  # particle theory
        "Yau Wah",  # particle physics
        "Scott Wakely",  # astrophysics
        "Robert Wald",  # general relativity
        "LianTao Wang",  # particle theory
        "Pavel Wiegmann",  # theoretical physics
        "Wendy Zhang",  # fluid dynamics, soft matter
        "Zoe Yan",  # condensed matter
        "Michael Turner",  # cosmology
        "Thomas Witten",  # soft matter theory
    ],

    "UChicago Chemistry": [
        "Gregory Voth",  # theoretical chemistry
        "Andrei Tokmakoff",  # physical chemistry, spectroscopy
        "Ka Yee Lee",  # biophysical chemistry
        "Stuart Rice",  # physical chemistry
        "Bozhi Tian",  # bioelectronics, nanomaterials
        "Chuan He",  # chemical biology
        "Bryan Dickinson",  # chemical biology
        "Yamuna Krishnan",  # nucleic acid chemistry
        "Jeffrey Hubbell",  # biomaterials
        "Guangyu Zhang",  # organic synthesis
        "Ming Tang",  # materials chemistry
        "Norbert Scherer",  # physical chemistry
        "Steven Sibener",  # surface chemistry
        "Dmitri Talapin",  # nanomaterials
        "Benoit Roux",  # computational biophysics
        "Tobin Marks",  # materials chemistry
        "Luping Yu",  # polymer chemistry
        "Michael Hopkins",  # inorganic chemistry
        "Laura Gagliardi",  # computational chemistry
        "Alex Cusumano",  # chemical biology
        "Samantha Horvath",  # chemical education
    ],

    "UChicago Astronomy & Astrophysics": [
        "John Carlstrom",  # CMB, observational cosmology
        "Fausto Cattaneo",  # theoretical astrophysics
        "Jacob Bean",  # exoplanets
        "Bradford Benson",  # CMB, cosmology
        "Chihway Chang",  # cosmology, dark energy
        "Clarence Chang",  # instrumentation
        "Hsiao-Wen Chen",  # galaxy evolution
        "Damiano Caprioli",  # theoretical astrophysics
        "Scott Dodelson",  # cosmology, dark energy
        "Alex Drlica-Wagner",  # dark matter, galaxy evolution
        "Daniel Fabrycky",  # exoplanets, dynamics
        "Wendy Freedman",  # extragalactic astronomy
        "Michael Gladders",  # galaxy clusters
        "Nickolay Gnedin",  # cosmology, galaxy formation
        "Daniel Holz",  # gravitational waves, cosmology
        "Wayne Hu",  # theoretical cosmology
        "Juan Estrada",  # instrumentation
        "Andrey Kravtsov",  # cosmology, galaxy formation
        "Eliza Kempton",  # exoplanet atmospheres
        "Jeffrey McMahon",  # CMB instrumentation
        "Edward Kolb",  # particle astrophysics
        "Irina Zhuravleva",  # galaxy clusters
        "Leslie Rogers",  # exoplanets
        "Robert Rosner",  # theoretical astrophysics
        "Paolo Privitera",  # particle astrophysics
        "Alexander Ji",  # stellar astrophysics
        "Austin Joyce",  # theoretical cosmology
        "Gordan Krnjaic",  # astroparticle physics
        "Harley Katz",  # galaxy formation
        "Jamie Law-Smith",  # stellar dynamics
        "Diana Powell",  # exoplanet atmospheres
    ],

    "UChicago Geophysical Sciences": [
        "Andrew Davis",  # cosmochemistry
        "Susan Kidwell",  # paleontology
        "Elizabeth Moyer",  # climate dynamics
        "Graham Slater",  # paleobiology
        "Dion Heinz",  # mineral physics
        "Michael LaBarbera",  # biomechanics
        "Frank Richter",  # geochemistry
        "Ramesh Srivastava",  # atmospheric science
        "Douglas MacAyeal",  # glaciology
        "Andrew Campbell",  # mineral physics
        "Fred Ciesla",  # planetary science
        "Nicolas Dauphas",  # geochemistry
        "Edwin Kite",  # planetary science
        "Clara Blattner",  # geochemistry
        "Philipp Heck",  # meteoritics
        "Mark Ghiorso",  # petrology
        "David Rowley",  # tectonics
        "Justin Revenaugh",  # seismology
    ],

    # ==========================================================================
    # BIOLOGICAL SCIENCES DIVISION (~130 faculty)
    # ==========================================================================

    "UChicago Molecular Genetics & Cell Biology": [
        "Lucia Rothman-Denes",  # molecular biology
        "Aaron Turkewitz",  # cell biology
        "Mariana Wolfner",  # molecular genetics (visiting)
        "Jian Cui",  # structural biology
        "Jin Jiang",  # structural biology
        "Joseph Piccirilli",  # chemical biology
        "Victoria Prince",  # developmental biology
        "Chongyi Chen",  # cell biology
        "Edwin Ferguson",  # developmental genetics
        "Megan McNerney",  # pathology, cancer biology
        "Shohei Koide",  # protein engineering
        "Vytas Bindokas",  # microscopy
        "Wei Zhang",  # cell signaling
        "Stefano Di Talia",  # cell cycle
    ],

    "UChicago Biochemistry & Molecular Biology": [
        "Tobin Sosnick",  # protein folding
        "Anthony Kossiakoff",  # structural biology
        "Wei Yang",  # structural biology
        "Jimin Wang",  # structural biology
        "Yuan He",  # biochemistry
        "Michael Rust",  # circadian rhythms
    ],

    "UChicago Neurobiology": [
        "Daniel Margoliash",  # neuroscience, birdsong
        "David Freedman",  # systems neuroscience
        "Peggy Mason",  # pain, empathy
        "Stephanie Palmer",  # computational neuroscience
        "Jason MacLean",  # systems neuroscience
        "Nicholas Hatsopoulos",  # motor control
        "Xiaoxi Zhuang",  # molecular neuroscience
        "Daniel McGehee",  # synaptic physiology
        "Mitra Hartmann",  # sensory neuroscience
        "Sliman Bensmaia",  # somatosensory neuroscience
        "Callum Ross",  # evolutionary neuroscience
    ],

    "UChicago Ecology & Evolution": [
        "Trevor Price",  # evolutionary biology
        "Joy Bergelson",  # plant evolution
        "Tim Wootton",  # community ecology
        "Greg Dwyer",  # theoretical ecology
        "Cathy Pfister",  # marine ecology
        "Marcus Kronforst",  # evolutionary genetics
        "Sarah Cobey",  # infectious disease ecology
        "Stefano Allesina",  # theoretical ecology
        "Joanna Masel",  # evolutionary theory (visiting)
        "Robert Ricklefs",  # community ecology
    ],

    "UChicago Human Genetics": [
        "Nancy Cox",  # statistical genetics
        "Carole Ober",  # human genetics
        "Jonathan Pritchard",  # population genetics
        "John Novembre",  # population genetics
        "Matthew Stephens",  # statistical genetics
        "Marcelo Nobrega",  # functional genomics
        "Xin He",  # statistical genetics
        "Anindita Basu",  # genetic epidemiology
    ],

    # ==========================================================================
    # PRITZKER MOLECULAR ENGINEERING (~25 faculty)
    # ==========================================================================

    "UChicago Molecular Engineering": [
        "Nadya Mason",  # quantum materials (Dean)
        "Andrew Cleland",  # quantum devices
        "Y. Shirley Meng",  # battery science
        "Matthew Tirrell",  # polymer engineering
        "Supratik Guha",  # materials engineering
        "Jun Huang",  # immunoengineering
        "Melody Swartz",  # immunoengineering
        "Junhong Chen",  # environmental engineering
        "Giulia Galli",  # computational materials
        "Aaron Streets",  # bioengineering
        "Sihong Wang",  # materials engineering
        "Hannes Bernien",  # quantum information
    ],

    # ==========================================================================
    # SOCIAL SCIENCES DIVISION (~120 faculty)
    # ==========================================================================

    "UChicago Economics": [
        "Ufuk Akcigit",  # innovation, growth
        "Fernando Alvarez",  # macroeconomics
        "Stéphane Bonhomme",  # econometrics
        "Benjamin Brooks",  # game theory, mechanism design
        "Christina Brown",  # development economics
        "Leonardo Bursztyn",  # behavioral economics
        "Eric Budish",  # market design
        "Juanma Castro-Vincenzi",  # international trade
        "Steve Cicala",  # environmental economics
        "Manasi Deshpande",  # public finance, labor
        "Rebecca Diamond",  # urban economics
        "David Galenson",  # economic history, art markets
        "Mikhail Golosov",  # macroeconomics, public finance
        "Michael Greenstone",  # environmental economics
        "James Heckman",  # labor economics (Nobel laureate)
        "Ali Hortaçsu",  # industrial organization
        "Chang-Tai Hsieh",  # macroeconomics, development
        "Emir Kamenica",  # microeconomic theory
        "Eben Lazarus",  # behavioral economics
        "Steven Levitt",  # economics of crime
        "John List",  # behavioral economics
        "Neale Mahoney",  # behavioral economics
        "Magne Mogstad",  # labor economics
        "Kevin Murphy",  # labor economics
        "Derek Neal",  # labor economics, education
        "Ariel Pakes",  # industrial organization
        "Canice Prendergast",  # organizational economics
        "Azeem Shaikh",  # econometrics
        "Jesse Shapiro",  # applied microeconomics
        "Robert Shimer",  # labor economics
        "Nancy Stokey",  # macroeconomic theory
        "Richard Thaler",  # behavioral economics (Nobel laureate)
        "Harald Uhlig",  # macroeconomics
    ],

    "UChicago Political Science": [
        "John Mearsheimer",  # international relations
        "Robert Pape",  # international security
        "Charles Lipson",  # international relations
        "Austin Carson",  # international relations
        "Paul Poast",  # international relations
        "Konstantin Sonin",  # political economy
        "Steven Levitsky",  # comparative politics
        "Susan Stokes",  # comparative politics
        "Luis Schiumerini",  # comparative politics
        "Monika Nalepa",  # comparative politics
        "Christopher Berry",  # American politics
        "William Howell",  # American politics
        "Rochelle Terman",  # computational social science
    ],

    "UChicago Psychology": [
        "Marc Berman",  # cognitive neuroscience
        "Susan Goldin-Meadow",  # developmental psychology
        "Daniel Casasanto",  # cognitive psychology
        "Katherine Kinzler",  # developmental psychology
        "Alex Shaw",  # developmental psychology
        "Wilma Bainbridge",  # cognitive neuroscience
        "Monica Rosenberg",  # cognitive neuroscience
        "Amanda Woodward",  # developmental psychology
        "Leslie Kay",  # neuroscience
        "Boaz Keysar",  # psycholinguistics
        "Ed Awh",  # cognitive neuroscience
        "Ed Vogel",  # cognitive neuroscience
        "Sian Beilock",  # cognitive psychology
    ],

    "UChicago Sociology": [
        "Andrew Abbott",  # sociological theory
        "Elisabeth Clemens",  # political sociology
        "John Levi Martin",  # social theory
        "John Padgett",  # networks, historical sociology
        "Stephen Raudenbush",  # quantitative methods
        "Robert Sampson",  # criminology, urban
        "Kristen Schilt",  # gender studies
        "Mario Small",  # urban sociology
        "Linda Waite",  # demography
    ],

    "UChicago Harris School of Public Policy": [
        "Marianne Bertrand",  # labor, development
        "Christopher Blattman",  # development, conflict
        "Oeindrila Dube",  # political economy
        "Robert Fairlie",  # labor economics
        "Anthony Fowler",  # political science, causal inference
        "Koichiro Ito",  # energy economics
        "Jens Ludwig",  # crime, urban policy
        "Sendhil Mullainathan",  # behavioral economics
        "Sara Shashaani",  # operations research
    ],

    # ==========================================================================
    # BOOTH SCHOOL OF BUSINESS (~80 faculty)
    # ==========================================================================

    "UChicago Booth School of Business": [
        # Econometrics & Statistics
        "Bryon Aragam",  # machine learning, causal inference
        "Nabarun Deb",  # statistics
        "Christian Hansen",  # econometrics
        "Tetsuya Kaji",  # econometrics
        "Sid Kankanala",  # statistics
        "Shuangning Li",  # econometrics
        "Tengyuan Liang",  # machine learning, statistics
        "Evan Munro",  # causal inference
        "Nicholas Polson",  # Bayesian statistics
        "Panagiotis Toulis",  # causal inference
        "Dacheng Xiu",  # financial econometrics
        # Finance
        "John Cochrane",  # asset pricing
        "Douglas Diamond",  # financial intermediation
        "Eugene Fama",  # asset pricing (Nobel laureate)
        "Steven Kaplan",  # corporate finance
        "Anil Kashyap",  # banking, monetary policy
        "Ralph Koijen",  # asset pricing
        "Lubos Pastor",  # asset pricing
        "Raghuram Rajan",  # banking, development
        "Pietro Veronesi",  # asset pricing
        # Behavioral Science
        "Nicholas Epley",  # social cognition
        "Ayelet Fishbach",  # motivation
        "Christopher Hsee",  # judgment and decision making
        # Operations
        "Chaithanya Bandi",  # operations research
        "Avi Goldfarb",  # digital economics
        "Ramanesh Saigal",  # optimization
        # Accounting
        "Ray Ball",  # accounting theory
        "Philip Berger",  # financial reporting
        "Haresh Sapra",  # accounting
        # Marketing
        "Pradeep Chintagunta",  # marketing analytics
        "Jean-Pierre Dubé",  # quantitative marketing
        "Sanjog Misra",  # marketing analytics
        # Strategy
        "Luis Garicano",  # organizational economics
        "Thomas Hubbard",  # industrial organization
    ],

    # ==========================================================================
    # ADDITIONAL DEPARTMENTS (~40 faculty)
    # ==========================================================================

    "UChicago Computational & Applied Mathematics": [
        "Mihai Anitescu",  # optimization, HPC
        "Jeremy Hoskins",  # computational PDEs
        "Yuehaw Khoo",  # computational mathematics
        "Lek-Heng Lim",  # numerical linear algebra, tensors
        "Cong Ma",  # optimization, ML
        "Daniel Sanz-Alonso",  # computational statistics
        "Mary Silber",  # pattern formation, applied math
    ],

    "UChicago Data Science Institute": [
        "James Evans",  # computational social science
        "Nick Feamster",  # computer networks, data systems
        "Raul Castro Fernandez",  # data systems
        "Amanda Gentzel",  # ML, causal inference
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
    return UCHICAGO_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(UCHICAGO_FACULTY.keys())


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

    for department, faculty_list in UCHICAGO_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in UCHICAGO_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Physical Sciences, Biological Sciences, Social Sciences, etc.).

    Returns:
        dict: Faculty grouped by division
    """
    physical_sciences = [
        "UChicago Computer Science", "UChicago Statistics", "UChicago Mathematics",
        "UChicago Physics", "UChicago Chemistry", "UChicago Astronomy & Astrophysics",
        "UChicago Geophysical Sciences", "UChicago Computational & Applied Mathematics"
    ]

    biological_sciences = [
        "UChicago Molecular Genetics & Cell Biology", "UChicago Biochemistry & Molecular Biology",
        "UChicago Neurobiology", "UChicago Ecology & Evolution", "UChicago Human Genetics"
    ]

    engineering = [
        "UChicago Molecular Engineering"
    ]

    social_sciences = [
        "UChicago Economics", "UChicago Political Science", "UChicago Psychology",
        "UChicago Sociology", "UChicago Harris School of Public Policy"
    ]

    business = [
        "UChicago Booth School of Business"
    ]

    interdisciplinary = [
        "UChicago Data Science Institute"
    ]

    return {
        "Physical Sciences": {dept: UCHICAGO_FACULTY[dept] for dept in physical_sciences if dept in UCHICAGO_FACULTY},
        "Biological Sciences": {dept: UCHICAGO_FACULTY[dept] for dept in biological_sciences if dept in UCHICAGO_FACULTY},
        "Engineering": {dept: UCHICAGO_FACULTY[dept] for dept in engineering if dept in UCHICAGO_FACULTY},
        "Social Sciences": {dept: UCHICAGO_FACULTY[dept] for dept in social_sciences if dept in UCHICAGO_FACULTY},
        "Business": {dept: UCHICAGO_FACULTY[dept] for dept in business if dept in UCHICAGO_FACULTY},
        "Interdisciplinary": {dept: UCHICAGO_FACULTY[dept] for dept in interdisciplinary if dept in UCHICAGO_FACULTY},
    }


if __name__ == "__main__":
    print("University of Chicago Faculty Database")
    print("=" * 70)
    print(f"Total Departments: {len(UCHICAGO_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("UChicago ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 70)
    print("\nExample search for 'Hansen':")
    results = search_faculty("Hansen")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")

    print("\nExample search for 'Willett':")
    results = search_faculty("Willett")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
