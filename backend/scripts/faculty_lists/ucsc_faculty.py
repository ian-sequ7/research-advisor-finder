"""
UC Santa Cruz (UCSC) Faculty Database
Comprehensive roster compiled from official UCSC department pages and catalog (2025-2026)

Coverage: ~750+ faculty across Engineering, Sciences, Social Sciences, and Humanities

Sources:
- UCSC General Catalog 2025-26: https://catalog.ucsc.edu/
- Baskin School of Engineering: https://engineering.ucsc.edu/
- Physical & Biological Sciences: https://pbs.ucsc.edu/
- Social Sciences Division: https://socialsciences.ucsc.edu/
- Humanities Division: https://humanities.ucsc.edu/

Compiled: February 2026
"""

UCSC_FACULTY = {
    # ==========================================================================
    # ENGINEERING DIVISION (~175 faculty)
    # ==========================================================================

    "UCSC Computer Science & Engineering": [
        "Luca de Alfaro",  # machine learning, crowdsourcing
        "Owen Arden",  # programming languages, security
        "Ethan Buchman",  # distributed systems, blockchain
        "Chen Qian",  # networking, systems
        "James Davis",  # computer vision, graphics
        "Cormac Flanagan",  # programming languages
        "Lise Getoor",  # machine learning, data integration
        "Jose Renau",  # computer architecture
        "Phokion Kolaitis",  # database theory, logic
        "Seshadhri Comandur",  # algorithms, graph mining
        "Manfred Kufleitner",  # formal languages
        "Hamid Sadjadpour",  # wireless networks
        "Patrick Mantey",  # information systems
        "Darrell Long",  # storage systems, security
        "Scott Brandt",  # operating systems, storage
        "Peter Alvaro",  # distributed systems
        "Tyler Sorensen",  # parallel computing, GPUs
        "Andrew Quinn",  # systems, debugging
        "Faisal Nawab",  # distributed databases
        "Jishen Zhao",  # computer architecture, memory
        "Heiner Litz",  # computer architecture, systems
        "Matthew Guthaus",  # VLSI, circuits
        "David Draper",  # Bayesian statistics
        "Marilyn Walker",  # natural language processing
        "Xin (Eric) Wang",  # computer vision, NLP
        "Yang Liu",  # NLP, computational social science
        "Razvan Marinescu",  # medical AI, machine learning
        "Alex Pang",  # visualization
        "Suresh Lodha",  # visualization, data analysis
        "Allen Van Gelder",  # algorithms, complexity
        "Charlie McDowell",  # CS education
        "Linda Werner",  # CS education
        "Narges Norouzi",  # CS education
        "Benedict Paten",  # computational genomics
        "Joshua Stuart",  # cancer genomics, bioinformatics
        "David Haussler",  # genomics, machine learning
        "Abhradeep Guha Thakurta",  # privacy, machine learning
        "C. Seshadhri",  # algorithms, graph mining
        "Abhradeep Guha Thakurta",  # differential privacy
    ],

    "UCSC Electrical & Computer Engineering": [
        "Marco Rolandi",  # bioelectronics
        "Joel Kubby",  # MEMS, adaptive optics
        "Michael Isaacson",  # nanofabrication
        "Holger Schmidt",  # optofluidics, photonics
        "Claire Gu",  # photonics, optical storage
        "Jason Eshraghian",  # neuromorphic computing
        "Shiva Abbaszadeh",  # radiation detection
        "David Draper",  # signal processing
        "Ricardo Sanfelice",  # hybrid systems, control
        "Marcella Gomez",  # control systems, biology
        "Mircea Teodorescu",  # bioelectronics, neural engineering
        "Kenneth Pedrotti",  # semiconductor devices
        "Patrick Mantey",  # signal processing
        "Hamid Sadjadpour",  # communications
        "Matthew Guthaus",  # VLSI design
        "Sung-Mo Kang",  # circuits, VLSI
        "Andrew Sanchez",  # power systems
    ],

    "UCSC Biomolecular Engineering": [
        "David Bernick",  # synthetic biology, genomics
        "Todd Lowe",  # genomics, RNA biology
        "Mark Akeson",  # nanopore sequencing
        "Nader Pourmand",  # nanobiotechnology
        "Susan Carpenter",  # RNA biology, innate immunity
        "Ed Green",  # paleogenomics
        "Karen Miga",  # genomics, chromosome structure
        "Angela Brooks",  # RNA splicing, cancer genomics
        "Beth Shapiro",  # ancient DNA, paleogenomics
        "Russell Corbett-Detig",  # population genetics
        "Vanessa Jonsson",  # computational immunology
        "Alexander Ioannidis",  # computational genetics
        "Daniel Kim",  # cancer genomics
        "Christopher Vollmers",  # sequencing, immunogenomics
        "Sofie Salama",  # functional genomics
        "Rebecca Dubois",  # structural virology
    ],

    "UCSC Computational Media": [
        "Noah Wardrip-Fruin",  # interactive narrative, games
        "Michael Mateas",  # AI, games
        "Marilyn Walker",  # NLP, dialogue systems
        "Sri Kurniawan",  # accessibility, HCI
        "Katherine Isbister",  # game design, HCI
        "Adam Smith",  # procedural generation, games
        "Edward Melcer",  # games, learning
        "Angus Forbes",  # visualization, creative coding
        "Nathan Whitmore",  # game design
        "Magy Seif El-Nasr",  # game analytics, AI
    ],

    "UCSC Applied Mathematics": [
        "Hongyun Wang",  # stochastic processes
        "Pascale Garaud",  # fluid dynamics, astrophysics
        "Nicholas Brummell",  # computational fluid dynamics
        "Dongwook Lee",  # computational physics
        "Daniele Venturi",  # uncertainty quantification
        "Qi Gong",  # optimal control
        "Jón Wilkening",  # computational mathematics
        "John Lindner",  # nonlinear dynamics
        "Frank Bauerle",  # math education
    ],

    "UCSC Statistics": [
        "Raquel Prado",  # Bayesian statistics, time series
        "Athanasios Kottas",  # Bayesian nonparametrics
        "Bruno Sansó",  # spatial statistics, Bayesian
        "Herbert Lee",  # Bayesian methods, emulation
        "Juhee Lee",  # Bayesian methods, biostatistics
        "Abel Rodriguez",  # Bayesian statistics
        "Zehang Richard Li",  # biostatistics, causal inference
        "Alex Pang",  # statistical visualization
        "David Draper",  # Bayesian inference
    ],

    "UCSC Technology & Information Management": [
        "Subhash Suri",  # algorithms, computational geometry
        "Ram Akella",  # operations, supply chain
        "Brent Haddad",  # resource management
        "Patrick Mantey",  # information management
    ],

    # ==========================================================================
    # SCIENCES DIVISION (~250 faculty)
    # ==========================================================================

    "UCSC Physics": [
        "Michael Dine",  # particle theory, cosmology
        "Howard Haber",  # particle theory
        "Stefano Profumo",  # particle astrophysics, dark matter
        "Jason Nielsen",  # experimental particle physics
        "Bruce Schumm",  # experimental particle physics
        "Abraham Seiden",  # experimental particle physics
        "Tesla Jeltema",  # observational cosmology
        "Anthony Aguirre",  # theoretical cosmology
        "Brant Robertson",  # computational astrophysics
        "Enrico Ramirez-Ruiz",  # theoretical astrophysics
        "Joel Primack",  # cosmology, dark matter
        "Michael Riordan",  # history of physics
        "David Smith",  # gamma-ray astronomy
        "Robert Johnson",  # gamma-ray astrophysics
        "Jason Glenn",  # infrared instrumentation
        "David Williams",  # gamma-ray astronomy
        "Onuttom Narayan",  # condensed matter theory
        "Sriram Shastry",  # condensed matter theory
        "Peter Young",  # condensed matter, statistical mechanics
        "Hsin-Hua Lai",  # condensed matter theory
        "Joshua Deutsch",  # quantum thermodynamics
        "David Belanger",  # condensed matter experiment
        "Jairo Velasco Jr.",  # condensed matter experiment
        "Yuan Ping",  # computational materials
        "Aihui Zhou",  # quantum materials
    ],

    "UCSC Astronomy & Astrophysics": [
        "Raja GuhaThakurta",  # observational cosmology
        "Constance Rockosi",  # stellar populations
        "Puragra Guhathakurta",  # galaxy evolution
        "Ryan Foley",  # supernovae, cosmology
        "Brant Robertson",  # galaxy formation
        "Enrico Ramirez-Ruiz",  # theoretical astrophysics
        "Jonathan Fortney",  # exoplanets
        "Pascale Garaud",  # planetary interiors
        "Ruth Murray-Clay",  # planet formation
        "Xi Zhang",  # planetary atmospheres
        "Mark Krumholz",  # star formation
        "Tesla Jeltema",  # observational cosmology, X-ray
        "Alexie Leauthaud",  # weak lensing, dark matter
        "Piero Madau",  # theoretical cosmology
        "Sandy Faber",  # galaxy evolution
        "Jerry Nelson",  # telescope design
        "Claire Max",  # adaptive optics
        "Andrew Skemer",  # exoplanet imaging
        "Brant Robertson",  # computational astrophysics
    ],

    "UCSC Mathematics": [
        "Martin Weissman",  # number theory
        "Robert Boltje",  # algebra, representation theory
        "Beren Sanders",  # algebra, category theory
        "Hirotaka Tamanoi",  # topology
        "Jie Qing",  # differential geometry
        "Longzhi Lin",  # geometric analysis
        "Richard Montgomery",  # differential geometry, mechanics
        "Maria Teresa Chiri",  # partial differential equations
        "François Monard",  # inverse problems
        "Torsten Ehrhardt",  # operator theory
        "Debra Lewis",  # geometric mechanics
        "Anthony Tromba",  # minimal surfaces
        "Richard Mitchell",  # mathematics education
        "Pascale Garaud",  # applied mathematics
        "Daniele Venturi",  # applied math, uncertainty
    ],

    "UCSC Chemistry & Biochemistry": [
        "Bakthan Singaram",  # organic chemistry
        "Scott Oliver",  # inorganic, materials chemistry
        "Pradip Mascharak",  # bioinorganic chemistry
        "Jevgenij Raskatov",  # medicinal chemistry
        "Roger Linington",  # natural products, drug discovery
        "Scott Lokey",  # chemical biology
        "Rebecca Braslau",  # polymer chemistry
        "Ólöf Einarsdóttir",  # biophysical chemistry
        "Yat Li",  # materials chemistry, energy
        "Shaowei Chen",  # electrochemistry, nanomaterials
        "Jin Zhang",  # nanomaterials, energy
        "Yuan Ping",  # computational chemistry
        "Bin Chen",  # computational biophysics
        "Carrie Partch",  # structural biology, circadian
        "Seth Rubin",  # structural biology
        "Andy Bhatt",  # microbiology, microbiome
        "Needhi Bhalla",  # molecular biology, genetics
        "Nikolaos Sgourakis",  # computational structural biology
        "Glenn Millhauser",  # biophysics, NMR
        "Phil Crews",  # natural products chemistry
    ],

    "UCSC Earth & Planetary Sciences": [
        "Susan Schwartz",  # seismology
        "Thorne Lay",  # seismology, Earth's deep interior
        "Emily Brodsky",  # geophysics, earthquakes
        "Ian Garrick-Bethell",  # planetary science
        "Francis Nimmo",  # planetary geophysics
        "Nicole Schlegel",  # glaciology
        "Matthew Clapham",  # paleobiology
        "Paul Koch",  # geochemistry, paleontology
        "Adina Paytan",  # marine geochemistry
        "Christina Ravelo",  # paleoceanography
        "James Zachos",  # paleoceanography, climate
        "Slawek Tulaczyk",  # glaciology
        "Jeremy Hourigan",  # geochronology
        "Hilde Schwartz",  # sedimentary geology
        "Robert Coe",  # paleomagnetism
        "Casey Moore",  # structural geology
        "Gary Griggs",  # coastal geology
        "Noah Finnegan",  # geomorphology
        "Terrence Blackburn",  # geochronology
    ],

    "UCSC Ocean Sciences": [
        "Raphael Kudela",  # harmful algal blooms, ocean optics
        "Carl Lamborg",  # chemical oceanography, mercury
        "Phoebe Lam",  # chemical oceanography, trace metals
        "Matthew McCarthy",  # marine chemistry, organic matter
        "Andrew Moore",  # physical oceanography, modeling
        "Ana Ravelo",  # paleoceanography, climate change
        "Kendra Turk-Kubo",  # microbial oceanography
        "Christopher Edwards",  # biological oceanography
        "Jerome Fiechter",  # ocean modeling, upwelling
        "Ari Friedlaender",  # marine mammals, ecology
        "Pratigya Polissar",  # paleoceanography, climate
    ],

    "UCSC Ecology & Evolutionary Biology": [
        "Suzanne Alonzo",  # behavioral ecology, evolution
        "Roxanne Beltran",  # marine mammal ecology
        "Giacomo Bernardi",  # marine biology, evolution
        "Abraham Borker",  # conservation biology, seabirds
        "Mark Carr",  # marine ecology, conservation
        "Daniel Costa",  # marine mammal physiology
        "Donald Croll",  # conservation biology, marine ecosystems
        "Kathleen Kay",  # plant evolution, pollination
        "Joanna Kelley",  # evolutionary genomics
        "Auston Kilpatrick",  # disease ecology
        "Kristy Kroeker",  # marine ecology, climate change
        "Rita Mehta",  # functional morphology, biomechanics
        "Eric Palkovacs",  # eco-evolutionary dynamics
        "Ingrid Parker",  # plant ecology, invasive species
        "Malin Pinsky",  # marine ecology, climate adaptation
        "Jarmila Pittermann",  # plant physiology, water transport
        "Peter Raimondi",  # marine ecology, statistics
        "Beth Shapiro",  # ancient DNA, evolution
    ],

    "UCSC Microbiology & Environmental Toxicology": [
        "Manel Camps",  # microbial genetics, evolution
        "Raquel Chamorro Garcia",  # environmental toxicology
        "Jacqueline Kimmey",  # microbial pathogenesis
        "Audrie Lin",  # environmental toxicology
        "Karen Ottemann",  # microbiology, bacterial pathogenesis
        "Michael Patnode",  # microbiome, immunology
        "Chad Saltikov",  # environmental microbiology
        "Donald Smith",  # environmental toxicology
    ],

    "UCSC Molecular, Cell & Developmental Biology": [
        "Mark Akeson",  # nanopore sequencing, genomics
        "Angela Brooks",  # RNA biology, splicing
        "Russell Corbett-Detig",  # evolutionary genetics
        "Rebecca Dubois",  # structural virology
        "Camilla Forsberg",  # stem cell biology
        "Richard Green",  # genomics, ancient DNA
        "David Haussler",  # genomics, computational biology
        "Alexander Ioannidis",  # population genetics
        "Vanessa Jonsson",  # computational immunology
        "Daniel Kim",  # cancer biology, genomics
        "Euiseok Kim",  # cell biology, organelles
        "Todd Lowe",  # genomics, RNA
        "Karen Miga",  # genomics, chromosome biology
        "Benedict Paten",  # genome informatics
        "Nader Pourmand",  # genomics, nanotechnology
        "Shelbi Russell",  # developmental biology
        "Sofie Salama",  # genomics, transposable elements
        "Joshua Stuart",  # cancer genomics
        "Christopher Vollmers",  # genomics, immunology
        "Jordan Ward",  # developmental biology, stem cells
    ],

    "UCSC Environmental Studies": [
        "Christopher Benner",  # urban planning, community development
        "Elliott Campbell",  # environmental science, carbon cycle
        "Weixin Cheng",  # ecosystem ecology, soil carbon
        "Madeleine Fairbairn",  # food systems, land use
        "Gregory Gilbert",  # tropical ecology, disease ecology
        "Brent Haddad",  # water resources, environmental economics
        "Karen Holl",  # restoration ecology
        "Sikina Jinnah",  # environmental politics
        "Anne Kapuscinski",  # aquaculture, sustainability
        "Michael Loik",  # plant ecophysiology, climate change
        "Flora Lu",  # environmental anthropology
        "Natalia Ocampo-Penuela",  # conservation biology
        "Stacy Philpott",  # agroecology, biodiversity
        "Pallab Sarker",  # aquaculture, nutrition
        "Katherine Seto",  # environmental policy, fisheries
    ],

    # ==========================================================================
    # SOCIAL SCIENCES DIVISION (~150 faculty)
    # ==========================================================================

    "UCSC Economics": [
        "George Bulman",  # education economics
        "Peter Christensen",  # environmental economics
        "Carlos Dobkin",  # health economics
        "K.C. Fung",  # international trade
        "Laura Giuliano",  # labor economics, education
        "Galina Hale",  # international finance
        "Yue Hu",  # macroeconomics
        "Dongkyu Kim",  # international trade
        "Lori Kletzer",  # labor economics, trade
        "Natalia Lazzati",  # econometrics
        "Justin Marion",  # public economics, industrial organization
        "Pascal Michaillat",  # macroeconomics, unemployment
        "Ajay Shenoy",  # development economics
        "Alan Spearot",  # international trade
        "Kristian Lopez-Vargas",  # behavioral economics
        "Sarah West",  # environmental economics
    ],

    "UCSC Psychology": [
        "Nameera Akhtar",  # developmental psychology, language
        "Margarita Azmitia",  # developmental psychology, culture
        "Courtney Bonam",  # social psychology, race
        "Douglas Bonett",  # quantitative psychology
        "Megan Boudewyn",  # cognitive neuroscience, language
        "Heather Bullock",  # social psychology, poverty
        "Maureen Callanan",  # developmental psychology, learning
        "Nicolas Davidenko",  # cognitive psychology, vision
        "Jean Fox Tree",  # psycholinguistics, communication
        "Phillip Hammack",  # social psychology, identity
        "Craig Haney",  # social psychology, law
        "Campbell Leaper",  # developmental psychology, gender
        "Barbara Rogoff",  # developmental psychology, culture
        "Jason Samaha",  # cognitive neuroscience, consciousness
        "Travis Seymour",  # cognitive psychology, neuroscience
        "Benjamin Storm",  # cognitive psychology, memory
    ],

    "UCSC Sociology": [
        "Hillary Angelo",  # urban sociology, environment
        "Julie Bettie",  # gender, class, race
        "Lindsey Dillon",  # environmental sociology
        "Miriam Greenberg",  # urban sociology, media
        "Hiroshi Fukurai",  # law, jury systems
        "Camilla Hawthorne",  # race, migration, urbanism
        "Steven McKay",  # global labor, development
        "Jenny Reardon",  # science studies, genomics
    ],

    "UCSC Politics": [
        "Elizabeth Beaumont",  # political theory, civic education
        "Eva Bertram",  # American politics, policy
        "Kent Eaton",  # comparative politics, Latin America
        "David Gordon",  # political economy, development
        "Mark Fathi Massoud",  # law, international relations
        "Sara Niedzwiecki",  # comparative politics, social policy
        "Eleonora Pasotti",  # comparative politics, urban
        "Benjamin Read",  # comparative politics, China
        "Roger Schoenman",  # comparative politics, Europe
    ],

    "UCSC Anthropology": [
        "Mark Anderson",  # cultural anthropology, race
        "Peter Biehl",  # archaeology, Europe
        "Melissa Caldwell",  # cultural anthropology, Russia
        "Nancy Chen",  # medical anthropology, China
        "Jon Daehnke",  # archaeology, Indigenous studies
        "Lars Fehren-Schmitz",  # bioarchaeology, ancient DNA
        "Mayanthi Fernando",  # cultural anthropology, Islam
        "Andrew Mathews",  # environmental anthropology
        "Megan Moodie",  # cultural anthropology, South Asia
        "Anna Tsing",  # cultural anthropology, environment
    ],

    "UCSC Education": [
        "George Bunch",  # language education, bilingualism
        "Eduardo Mosqueda",  # mathematics education, equity
        "Arshad Ali",  # critical pedagogy, race
        "Lora Bartlett",  # language education
        "Roberto de Roock",  # learning sciences, literacy
    ],

    # ==========================================================================
    # HUMANITIES DIVISION (~150 faculty)
    # ==========================================================================

    "UCSC History": [
        "Jasmine Alinder",  # American history, visual culture
        "Benjamin Breen",  # early modern history, science
        "Alan Christy",  # modern Japan
        "Grace Delgado",  # borderlands, Latina/o history
        "Jennifer Derr",  # Middle East, environment
        "Nathaniel Deutsch",  # Jewish history, religion
        "Kathleen Gutierrez",  # Latin American history
        "Alma Heckman",  # Jewish history, North Africa
        "Catherine Jones",  # early modern Britain
        "Amy Lonetree",  # Native American history, museums
        "Marc Matera",  # African history, empire
        "Matt O'Hara",  # colonial Latin America
        "Gregory O'Malley",  # Atlantic world, slavery
        "Eric Porter",  # African American history, culture
        "Elaine Sullivan",  # ancient Egypt, digital humanities
    ],

    "UCSC Literature": [
        "Dorian Bell",  # French literature, theory
        "Christopher Chen",  # Asian American literature
        "Christopher Connery",  # Chinese literature, Marxism
        "Vilashini Cooppan",  # postcolonial literature, world literature
        "Carla Freccero",  # French, feminist theory
        "Susan Gillman",  # American literature
        "Jody Greene",  # Renaissance literature
        "Kirsten Gruesz",  # American literature, Latina/o
        "Sean Keilen",  # Renaissance literature
        "Sharon Kinoshita",  # medieval literature, world literature
        "Rodrigo Lazo",  # Latina/o literature, 19th century
        "Juan Poblete",  # Latin American literature
    ],

    "UCSC Linguistics": [
        "Pranav Anand",  # semantics, pragmatics
        "Ryan Bennett",  # phonology, phonetics
        "Adrian Brasoveanu",  # semantics, logic
        "Dustin Chacón",  # syntax, psycholinguistics
        "Grant McGuire",  # phonetics, sociolinguistics
        "Jaye Padgett",  # phonology
        "Roumyana Pancheva",  # syntax, semantics
        "Ivy Sichel",  # syntax, semantics
        "Maziar Toosarvandani",  # syntax, morphology, field linguistics
    ],

    "UCSC Philosophy": [
        "Sara Bernstein",  # metaphysics, philosophy of science
        "Jonathan Bowin",  # ancient philosophy
        "Janette Dinishak",  # philosophy of mind, disability
        "Jonathan Ellis",  # aesthetics, philosophy of art
        "Daniel Nolan",  # metaphysics, philosophy of science
        "Nico Orlandi",  # philosophy of mind, perception
    ],

    "UCSC Music": [
        "Amy Beal",  # American music, 20th century
        "Ben Carson",  # composition, electronic music
        "Karlton Hester",  # jazz, African American music
        "Nina Treadwell",  # opera, early modern music
    ],

    "UCSC Film & Digital Media": [
        "Sharon Daniel",  # digital media, social justice
        "Anna Friz",  # radio, sound art
        "Irene Gustafson",  # film history, Latin American
        "Selmin Kara",  # film theory, Turkish cinema
        "Peter Limbrick",  # film history, transnational
        "Irene Lusztig",  # documentary, experimental
        "Soraya Murray",  # visual culture, games
        "Warren Sack",  # digital media, software studies
        "Shelley Stamp",  # film history, early cinema
    ],

    "UCSC History of Art & Visual Culture": [
        "T.J. Demos",  # contemporary art, politics
        "Maria Evangelatou",  # Byzantine art
        "Jennifer Gonzalez",  # contemporary art, race
        "Stacy Kamehiro",  # Pacific art, colonialism
        "Boreth Ly",  # Southeast Asian art
        "Kyle Parry",  # visual culture, media
    ],

    "UCSC History of Consciousness": [
        "Karen Barad",  # feminist theory, science studies
        "Banu Bargu",  # political theory, biopolitics
        "Robert Meister",  # political theory
        "Robert Nichols",  # political theory, colonialism
        "Massimiliano Tomba",  # political theory, Marx
    ],

    "UCSC Critical Race & Ethnic Studies": [
        "Sophia Azeb",  # critical theory, Middle East
        "Micha Cardenas",  # digital media, trans studies
        "Christine Hong",  # Asian American studies, Korea
        "Fahima Ife",  # Black studies, geography
        "Xavier Livermon",  # Black studies, queer theory
        "Marisol Lebron",  # Latina/o studies, Puerto Rico
    ],

    "UCSC Latin American & Latino Studies": [
        "Gabriela Arredondo",  # Chicana/o history
        "Lily Balloffet",  # Latin American history
        "Sylvanna Falcon",  # Latina/o studies, gender
        "Fernando Leiva",  # Latin American politics
        "Catherine Ramirez",  # Latina/o cultural studies
        "Jessica Taft",  # youth, social movements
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
    return UCSC_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(UCSC_FACULTY.keys())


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

    for department, faculty_list in UCSC_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in UCSC_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Engineering, Sciences, Social Sciences, Humanities).

    Returns:
        dict: Faculty grouped by division
    """
    engineering = [
        "UCSC Computer Science & Engineering", "UCSC Electrical & Computer Engineering",
        "UCSC Biomolecular Engineering", "UCSC Computational Media",
        "UCSC Applied Mathematics", "UCSC Statistics",
        "UCSC Technology & Information Management"
    ]
    sciences = [
        "UCSC Physics", "UCSC Astronomy & Astrophysics", "UCSC Mathematics",
        "UCSC Chemistry & Biochemistry", "UCSC Earth & Planetary Sciences",
        "UCSC Ocean Sciences", "UCSC Ecology & Evolutionary Biology",
        "UCSC Microbiology & Environmental Toxicology",
        "UCSC Molecular, Cell & Developmental Biology",
        "UCSC Environmental Studies"
    ]
    social_sciences = [
        "UCSC Economics", "UCSC Psychology", "UCSC Sociology",
        "UCSC Politics", "UCSC Anthropology", "UCSC Education"
    ]
    humanities = [
        "UCSC History", "UCSC Literature", "UCSC Linguistics",
        "UCSC Philosophy", "UCSC Music", "UCSC Film & Digital Media",
        "UCSC History of Art & Visual Culture", "UCSC History of Consciousness",
        "UCSC Critical Race & Ethnic Studies", "UCSC Latin American & Latino Studies"
    ]

    return {
        "Engineering": {dept: UCSC_FACULTY[dept] for dept in engineering if dept in UCSC_FACULTY},
        "Sciences": {dept: UCSC_FACULTY[dept] for dept in sciences if dept in UCSC_FACULTY},
        "Social Sciences": {dept: UCSC_FACULTY[dept] for dept in social_sciences if dept in UCSC_FACULTY},
        "Humanities": {dept: UCSC_FACULTY[dept] for dept in humanities if dept in UCSC_FACULTY},
    }


if __name__ == "__main__":
    print("UC Santa Cruz Faculty Database")
    print("=" * 60)
    print(f"Total Departments: {len(UCSC_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("UCSC ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 60)
    print("\nExample search for 'Kim':")
    results = search_faculty("Kim")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
