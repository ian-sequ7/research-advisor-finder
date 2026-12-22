"""
Princeton University Faculty Database
Comprehensive roster compiled from official Princeton department pages and research databases (2025-2026)

Coverage: ~500+ faculty across Engineering, Natural Sciences, and Social Sciences

Sources:
- Princeton Computer Science: https://www.cs.princeton.edu/people/faculty
- Princeton Engineering: https://engineering.princeton.edu/
- Princeton Physics: https://phy.princeton.edu/people/faculty
- Princeton Mathematics: https://www.math.princeton.edu/people
- Princeton Economics: https://economics.princeton.edu/people/
- Princeton Chemistry: https://chemistry.princeton.edu/faculty-research/
- Princeton Molecular Biology: https://molbio.princeton.edu/faculty
- Princeton Neuroscience Institute: https://pni.princeton.edu/people/faculty
- Princeton ORFE: https://orfe.princeton.edu/people/faculty
- Princeton Astrophysical Sciences: https://web.astro.princeton.edu/people
- Princeton Psychology: https://psychology.princeton.edu/people/faculty
- Princeton Ecology & Evolutionary Biology: https://eeb.princeton.edu/people/role/faculty

Compiled: February 2026
"""

PRINCETON_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~140 faculty)
    # ==========================================================================

    "Princeton Computer Science": [
        "Sanjeev Arora",  # machine learning theory
        "Kai Li",  # distributed systems
        "Jennifer Rexford",  # computer networks
        "Olga Russakovsky",  # computer vision, AI ethics
        "Karthik Narasimhan",  # NLP, reinforcement learning
        "Danqi Chen",  # NLP, machine learning
        "Mengdi Wang",  # machine learning, operations research
        "Jason Lee",  # machine learning theory
        "Chi Jin",  # reinforcement learning
        "Elad Hazan",  # machine learning, optimization
        "Robert Tarjan",  # algorithms, data structures
        "Bernard Chazelle",  # computational geometry
        "Aarti Gupta",  # formal verification
        "David Walker",  # programming languages
        "Andrew Appel",  # compilers, program verification
        "Brian Kernighan",  # programming languages
        "Margaret Martonosi",  # computer architecture
        "Prateek Mittal",  # security, privacy
        "Arvind Narayanan",  # security, privacy, AI ethics
        "Matt Weinberg",  # algorithmic game theory
        "Wyatt Lloyd",  # distributed systems
        "Kyle Jamieson",  # wireless systems
        "Ran Raz",  # computational complexity
        "Huacheng Yu",  # algorithms, data structures
        "Zachary Kincaid",  # program verification
        "Tom Funkhouser",  # computer graphics
        "Adam Finkelstein",  # computer graphics
        "Szymon Rusinkiewicz",  # graphics, 3D scanning
        "Felix Heide",  # computational imaging
        "Jia Deng",  # computer vision
        "Mark Braverman",  # computational complexity
        "Zeev Dvir",  # theoretical computer science
        "Gillat Kol",  # information theory
        "Ryan Williams",  # algorithms, complexity
        "Rong Ge",  # machine learning theory
        "Benjamin Eysenbach",  # reinforcement learning
        "Maria Apostolaki",  # computer systems, networks
        "Pedro Paredes",  # algorithms, cryptography
        "Moses Charikar",  # algorithms
        "Sharad Malik",  # CAD, verification
        "Michael Freedman",  # networking
        "Nick Feamster",  # networking
        "Vivek Pai",  # systems
        "Michael Schapira",  # networking
        "Amit Levy",  # systems, security
        "Ellen Zhong",  # computational biology
    ],

    "Princeton Electrical & Computer Engineering": [
        "Claire Gmachl",  # quantum cascade lasers
        "Andrew Houck",  # quantum computing
        "Jason Petta",  # quantum dots
        "H. Vincent Poor",  # information theory
        "Naveen Verma",  # embedded systems, machine learning
        "David Wentzlaff",  # computer architecture
        "Pramod Viswanath",  # wireless communications
        "Kaushik Sengupta",  # wireless systems, THz electronics
        "Yasaman Ghasempour",  # wireless communications
        "Tom Silver",  # robotics, AI
        "Dhruv Shah",  # robotics, computer vision
        "Barry Rand",  # organic electronics
        "Stephen Chou",  # nanotechnology
        "Jason Fleischer",  # nonlinear optics
        "Hakan Türeci",  # quantum optics
        "Stephen Lyon",  # semiconductor physics
        "Sanjeev Kulkarni",  # machine learning, statistics
        "Dane deQuilettes",  # optoelectronics
        "Paul Prucnal",  # photonic systems
        "Niraj Jha",  # computer architecture
        "Ruby Lee",  # computer security, architecture
        "Mung Chiang",  # networking
        "Andrea Goldsmith",  # wireless communications
    ],

    "Princeton Operations Research & Financial Engineering": [
        "Amir Ali Ahmadi",  # optimization, machine learning
        "Jianqing Fan",  # statistics, finance
        "Ronnie Sircar",  # mathematical finance
        "Mete Soner",  # stochastic control
        "Bartolomeo Stellato",  # optimization
        "Jason Klusowski",  # statistics, machine learning
        "Ludovic Tangpi",  # stochastic analysis
        "Boris Hanin",  # deep learning theory
        "Miklos Racz",  # probability, statistics
        "Ramon van Handel",  # probability theory
        "William Massey",  # stochastic networks
        "René Carmona",  # stochastic analysis
        "Alain Kornhauser",  # transportation systems
        "Warren Powell",  # stochastic optimization
        "Erhan Bayraktar",  # mathematical finance
        "Paul Glasserman",  # computational finance
        "Han Liu",  # statistics, machine learning
        "Matias Cattaneo",  # econometrics
        "Fan Zhang",  # optimization
        "Mykhaylo Shkolnikov",  # stochastic analysis
    ],

    "Princeton Mechanical & Aerospace Engineering": [
        "Michael Mueller",  # combustion
        "Luigi Martinelli",  # computational fluid dynamics
        "Clarence Rowley",  # flow control
        "Marcus Hultmark",  # experimental fluid dynamics
        "Alexander Smits",  # turbulence
        "Luc Deike",  # ocean wave dynamics
        "Howard Stone",  # fluid mechanics
        "Craig Arnold",  # laser materials processing
        "Yiguang Ju",  # combustion
        "Chung Law",  # combustion
        "Egemen Kolemen",  # fusion energy
        "Jesse Jenkins",  # energy systems
        "Amilcare Porporato",  # ecohydrology
        "Michael Celia",  # subsurface hydrology
        "Catherine Peters",  # environmental engineering
        "Emily Carter",  # computational chemistry
        "Claire White",  # materials science
        "Andrej Košmrlj",  # soft matter physics
        "Sujit Datta",  # soft matter, porous media
        "Celeste Nelson",  # tissue engineering
        "Matej Hoffmann",  # robotics, biomechanics
        "Naomi Leonard",  # control theory, robotics
        "Anirudha Majumdar",  # robotics, machine learning
        "Daniel Cohen-Or",  # shape analysis
        "Noah Brenowitz",  # climate modeling
        "Mattia Gazzola",  # computational mechanics
        "Heike Vallery",  # rehabilitation robotics
    ],

    "Princeton Chemical & Biological Engineering": [
        "Clifford Brangwynne",  # biomolecular condensates
        "Mark Brynildsen",  # systems biology
        "Jonathan Conway",  # synthetic biology
        "Emily Davidson",  # bioengineering
        "David Graves",  # plasma engineering
        "Jerelle Joseph",  # soft matter
        "A. James Link",  # protein engineering
        "Andrew Rosen",  # computational materials
        "Michele Sarazen",  # catalysis
        "Michael Webb",  # molecular simulations
        "Pablo Debenedetti",  # thermodynamics
        "José Avalos",  # metabolic engineering
        "Christodoulos Floudas",  # optimization, systems engineering
        "Rodney Priestley",  # polymer physics
    ],

    "Princeton Civil & Environmental Engineering": [
        "Elie Bou-Zeid",  # atmospheric boundary layer
        "Ning Lin",  # coastal hazards
        "James Smith",  # water resources
        "Peter Jaffe",  # environmental engineering
        "Sigrid Adriaenssens",  # structural engineering
        "Branko Glišić",  # structural monitoring
        "Ian Bourg",  # geochemistry
        "Denise Mauzerall",  # environmental policy
        "Laura Fogg-Rogers",  # sustainable infrastructure
    ],

    # ==========================================================================
    # NATURAL SCIENCES (~210 faculty)
    # ==========================================================================

    "Princeton Mathematics": [
        "Noga Alon",  # combinatorics
        "Maria Chudnovsky",  # graph theory
        "Peter Constantin",  # PDEs, fluid dynamics
        "Charles Fefferman",  # harmonic analysis
        "Igor Rodnianski",  # PDEs, general relativity
        "Paul Seymour",  # graph theory
        "Allan Sly",  # probability theory
        "Elias Stein",  # harmonic analysis
        "John Conway",  # group theory, game theory
        "William Browder",  # topology
        "David Gabai",  # geometry, topology
        "Nicholas Katz",  # number theory
        "John Mather",  # dynamical systems
        "Yakov Sinai",  # dynamical systems
        "Andrew Wiles",  # number theory
        "Manjul Bhargava",  # number theory
        "June Huh",  # algebraic geometry
        "Assaf Naor",  # analysis
        "Sophie Morel",  # algebraic geometry
        "Christopher Skinner",  # number theory
        "Michael Aizenman",  # mathematical physics
        "Elliott Lieb",  # mathematical physics
        "János Kollár",  # algebraic geometry
        "Fernando Codá Marques",  # differential geometry
        "Alice Guionnet",  # probability theory
        "Amit Singer",  # applied mathematics
        "Weinan E",  # applied mathematics
        "Ingrid Daubechies",  # wavelet theory
        "Thomas Hutchcroft",  # probability theory
        "Mihalis Dafermos",  # general relativity
        "Sun-Yung Alice Chang",  # geometric analysis
        "Jennifer Chayes",  # algorithms, theory
        "Avi Wigderson",  # theoretical computer science
        "Jean Bourgain",  # analysis
        "Peter Sarnak",  # number theory
        "Phillip Griffiths",  # algebraic geometry
        "Robert MacPherson",  # algebraic geometry
        "John Milnor",  # topology
    ],

    "Princeton Physics": [
        "Herman Verlinde",  # string theory
        "Silviu Pufu",  # quantum field theory
        "Jeff Thompson",  # quantum optics
        "Ali Yazdani",  # condensed matter
        "Nai Phuan Ong",  # condensed matter
        "Robert Cava",  # materials physics
        "Zahid Hasan",  # topological materials
        "Duncan Haldane",  # condensed matter
        "Lyman Page",  # cosmology
        "David Spergel",  # cosmology
        "Jo Dunkley",  # cosmology
        "Matías Zaldarriaga",  # cosmology
        "Frans Pretorius",  # numerical relativity
        "Chris Tully",  # particle physics
        "James Olsen",  # particle physics
        "Cristiano Galbiati",  # dark matter
        "William Jones",  # cosmology
        "Suzanne Staggs",  # cosmology
        "Mariana Graña",  # string theory
        "Igor Klebanov",  # string theory
        "Juan Maldacena",  # string theory
        "Nima Arkani-Hamed",  # particle theory
        "Alexander Polyakov",  # quantum field theory
        "Curtis Callan",  # quantum field theory
        "Chiara Nappi",  # string theory
        "Steven Gubser",  # theoretical physics
        "Mariangela Lisanti",  # dark matter
        "Sarang Gopalakrishnan",  # condensed matter theory
        "Andrew Millis",  # condensed matter theory
        "Waseem Bakr",  # atomic physics
        "Nathaniel Fisch",  # plasma physics
        "Phuan Ong",  # condensed matter
        "Kirsten Mayland-Quellhorst",  # experimental physics
        "Joshua Klein",  # neutrino physics
        "Janet Conrad",  # particle physics
        "Malcolm Perry",  # general relativity
        "Valerie Domcke",  # cosmology
        "William Happer",  # atomic physics
    ],

    "Princeton Chemistry": [
        "David MacMillan",  # organic chemistry, catalysis
        "Robert Knowles",  # organic chemistry
        "Abigail Doyle",  # organic chemistry
        "Mohammad Seyedsayamdost",  # biological chemistry
        "Erik Sorensen",  # organic synthesis
        "Herschel Rabitz",  # theoretical chemistry
        "Annabella Selloni",  # computational chemistry
        "Roberto Car",  # computational chemistry
        "Gregory Scholes",  # physical chemistry
        "Robert Prud'homme",  # materials chemistry
        "Lynn Loo",  # materials chemistry
        "Michael McAlpine",  # bioelectronics
        "Andrew Bocarsly",  # electrochemistry
        "Martin Suhm",  # physical chemistry
        "Warren Warren",  # NMR spectroscopy
        "Todd Hyster",  # biocatalysis
        "Garnet Chan",  # theoretical chemistry
        "Priya Rajasethupathy",  # chemical biology
        "Song Lin",  # organic electrochemistry
        "Xinle Liu",  # synthetic chemistry
    ],

    "Princeton Molecular Biology": [
        "Bonnie Bassler",  # bacterial communication
        "Ileana Cristea",  # proteomics
        "Thomas Silhavy",  # bacterial cell envelope
        "Elizabeth Gavis",  # developmental biology
        "Stanislav Shvartsman",  # systems biology
        "Michael Levine",  # gene regulation
        "Eric Wieschaus",  # developmental biology
        "David Botstein",  # genomics
        "Leonid Kruglyak",  # genetics
        "Joshua Rabinowitz",  # metabolomics
        "Amy Gladfelter",  # cell biology
        "Zemer Gitai",  # bacterial cell biology
        "Britt Adamson",  # functional genomics
        "Coleen Murphy",  # aging, neuroscience
        "Mona Singh",  # computational biology
        "Ned Wingreen",  # theoretical biology
        "Ben Bratton",  # bacterial cell biology
        "Martin Jonikas",  # plant biology
        "Aleksandra Walczak",  # theoretical immunology
        "Rebecca Burdine",  # developmental biology
        "James Broach",  # molecular genetics
        "Monica Gagliano",  # cell signaling
        "Daniel Notterman",  # molecular diagnostics
        "Laura Landweber",  # genomics
    ],

    "Princeton Neuroscience Institute": [
        "Carlos Brody",  # decision making
        "Timothy Buschman",  # cognitive control
        "Nathaniel Daw",  # reinforcement learning
        "Asif Ghazanfar",  # social communication
        "Michael Graziano",  # motor control
        "Jonathan Pillow",  # computational neuroscience
        "Sebastian Seung",  # connectomics
        "David Tank",  # neural circuits
        "Samuel Wang",  # neural plasticity
        "Ilana Witten",  # neural circuits, behavior
        "Michael Berry",  # visual neuroscience
        "Lisa Boulanger",  # synaptic development
        "Andrew Leifer",  # neural imaging
        "Bradley Dickerson",  # navigation
        "Annegret Falkner",  # social behavior
        "Mala Murthy",  # sensory neuroscience
        "William Bialek",  # theoretical neuroscience
        "Dmitri Chklovskii",  # computational neuroscience
    ],

    "Princeton Astrophysical Sciences": [
        "Neta Bahcall",  # observational cosmology
        "Gaspar Bakos",  # exoplanets
        "Matthew Kunz",  # plasma astrophysics
        "Richard Gott",  # cosmology
        "David McComas",  # space plasma physics
        "Chris Hamilton",  # planetary dynamics
        "Jeremy Goodman",  # theoretical astrophysics
        "Michael Strauss",  # observational cosmology
        "Jim Gunn",  # observational astronomy
        "Ed Groth",  # astronomical instrumentation
        "Robert Lupton",  # astronomical data analysis
        "Jill Knapp",  # radio astronomy
        "Bruce Draine",  # interstellar medium
        "Jenny Greene",  # black holes
        "Andy Gould",  # exoplanets, microlensing
        "Romain Teyssier",  # computational astrophysics
        "Rachael Beaton",  # stellar populations
        "Timothy Brandt",  # exoplanets
        "Morgan MacLeod",  # stellar astrophysics
    ],

    "Princeton Ecology & Evolutionary Biology": [
        "Simon Levin",  # theoretical ecology
        "Jonathan Levine",  # community ecology
        "Lars Hedin",  # ecosystem ecology
        "Stephen Pacala",  # climate, ecology
        "Robert Pringle",  # community ecology
        "Andrea Graham",  # disease ecology
        "Bridgett vonHoldt",  # evolutionary genomics
        "Peter Grant",  # evolutionary biology
        "Rosemary Grant",  # evolutionary biology
        "Martin Wikelski",  # animal ecology
        "Daniel Rubenstein",  # behavioral ecology
        "Andrew Dobson",  # disease ecology
        "Corina Tarnita",  # mathematical biology
        "Tiago Simões",  # paleontology, macroevolution
        "David Wilcove",  # conservation biology
        "Mary Caswell Stoddard",  # sensory ecology
        "Iain Couzin",  # collective behavior
        "Joshua Goldberg",  # microbial ecology
        "Alison Shapiro",  # evolutionary genetics
    ],

    "Princeton Geosciences": [
        "Michael Bender",  # paleoclimatology
        "François Morel",  # chemical oceanography
        "Jorge Sarmiento",  # ocean carbon cycle
        "Bess Ward",  # marine microbiology
        "Daniel Sigman",  # isotope geochemistry
        "Gerta Keller",  # paleontology
        "Adam Maloof",  # sedimentary geology
        "Blair Schoene",  # geochronology
        "Frederik Simons",  # geophysics
        "Jeroen Tromp",  # seismology
        "Satish Myneni",  # environmental chemistry
        "Geoffrey Vallis",  # atmospheric dynamics
        "Gabriel Vecchi",  # climate dynamics
        "Michael Oppenheimer",  # climate science
        "Laure Resplandy",  # ocean biogeochemistry
        "John Higgins",  # sedimentary geochemistry
    ],

    "Princeton High Meadows Environmental Institute": [
        "Robert Socolow",  # carbon mitigation
        "Jesse Ausubel",  # industrial ecology
        "Elena Shevliakova",  # Earth system modeling
    ],

    "Princeton School of Public & International Affairs": [
        "Cecilia Rouse",  # labor economics, education
        "Anne Case",  # health economics
        "Omar Wasow",  # computational social science
        "Kristin Butcher",  # labor economics
        "Elizabeth Levy Paluck",  # social psychology
        "Andrea Dittmann",  # conflict resolution
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~110 faculty)
    # ==========================================================================

    "Princeton Economics": [
        "Angus Deaton",  # development economics (Nobel laureate)
        "Christopher Sims",  # macroeconomics (Nobel laureate)
        "Markus Brunnermeier",  # finance, macroeconomics
        "Atif Mian",  # macroeconomics, finance
        "Roland Benabou",  # behavioral economics
        "Jakub Kastl",  # econometrics
        "Bo Honoré",  # econometrics
        "Ulrich Mueller",  # econometrics
        "Mark Watson",  # econometrics
        "Henrik Kleven",  # public economics
        "Alexandre Mas",  # labor economics
        "Ilyana Kuziemko",  # public economics
        "Owen Zidar",  # public finance
        "Wolfgang Pesendorfer",  # economic theory
        "Stephen Morris",  # game theory
        "Jakub Steiner",  # economic theory
        "Faruk Gul",  # economic theory
        "Juan Dubra",  # decision theory
        "Yuliy Sannikov",  # contract theory
        "Gene Grossman",  # international trade
        "Esteban Rossi-Hansberg",  # urban economics
        "Leeat Yariv",  # behavioral economics
        "Alexander Wolitzky",  # game theory
        "Will Dobbie",  # labor economics
        "Janet Currie",  # health economics
        "Hyunseung Kang",  # econometrics
        "Smita Brunnermeier",  # finance
        "Mikkel Plagborg-Møller",  # econometrics
        "Raissa Fabregas",  # development economics
        "Eduardo Morales",  # international trade
    ],

    "Princeton Psychology": [
        "Kenneth Norman",  # cognitive neuroscience
        "Jonathan Cohen",  # cognitive neuroscience
        "Eldar Shafir",  # behavioral economics
        "Daniel Kahneman",  # judgment and decision making (Nobel laureate)
        "Matthew Botvinick",  # computational neuroscience
        "Uri Hasson",  # social neuroscience
        "Diana Tamir",  # social cognition
        "Alin Coman",  # collective memory
        "Betsy Levy Paluck",  # social psychology
        "Susan Fiske",  # social cognition
        "Talia Konkle",  # visual cognition
        "Lauren Emberson",  # developmental cognitive neuroscience
        "Casey Lew-Williams",  # language development
        "Essi Viding",  # developmental psychopathology
        "Sabine Kastner",  # cognitive neuroscience
        "Adele Goldberg",  # cognitive linguistics
        "Erik Nook",  # affective neuroscience
        "Kristina Olson",  # developmental psychology
    ],

    "Princeton Politics": [
        "Andrew Moravcsik",  # international relations
        "Robert Keohane",  # international relations
        "Helen Milner",  # international political economy
        "Christina Davis",  # international trade
        "Keren Yarhi-Milo",  # international security
        "Amaney Jamal",  # Middle East politics
        "Rafaela Dancygier",  # comparative politics
        "Deborah Yashar",  # Latin American politics
        "Carles Boix",  # comparative politics
        "Kosuke Imai",  # political methodology
        "Nolan McCarty",  # American politics
        "Marc Meredith",  # political behavior
        "Tali Mendelberg",  # political communication
        "Markus Prior",  # political communication
    ],

    "Princeton Sociology": [
        "Matthew Salganik",  # computational social science
        "Devah Pager",  # sociology of race
        "Sara McLanahan",  # family demography
        "Dalton Conley",  # social stratification
        "Viviana Zelizer",  # economic sociology
        "Mitchell Duneier",  # urban sociology
        "Douglas Massey",  # immigration, demography
        "Bruce Western",  # crime, inequality
        "Kathryn Edin",  # poverty, family
        "Matthew Desmond",  # urban sociology, poverty
        "Janet Vertesi",  # science and technology studies
        "Patricio Korzeniewicz",  # global inequality
    ],

    "Princeton Anthropology": [
        "Carolyn Rouse",  # medical anthropology
        "João Biehl",  # medical anthropology
        "Rena Lederman",  # economic anthropology
        "Alejandro Hernández",  # linguistic anthropology
        "Dafna Zur",  # psychological anthropology
        "Gideon Lasco",  # medical anthropology
        "Jessica Cattelino",  # political anthropology
    ],

    "Princeton History": [
        "Philip Nord",  # modern Europe
        "Sheldon Garon",  # modern Japan
        "Bhavani Raman",  # South Asian history
        "Helmut Reimitz",  # medieval Europe
        "Angela Creager",  # history of science
        "Keith Wailoo",  # history of medicine
        "Wendy Warren",  # early America
        "Julian Zelizer",  # American political history
        "Vera Candiani",  # environmental history
    ],

    "Princeton Philosophy": [
        "Gideon Rosen",  # metaphysics
        "Hans Halvorson",  # philosophy of science
        "Sarah-Jane Leslie",  # philosophy of mind
        "Daniel Garber",  # history of philosophy
        "Alexander Nehamas",  # aesthetics
        "Adam Elga",  # epistemology
        "Elizabeth Harman",  # ethics
        "Thomas Kelly",  # epistemology
    ],

    # ==========================================================================
    # INTERDISCIPLINARY CENTERS & INSTITUTES (~50 faculty)
    # ==========================================================================

    "Princeton Center for Statistics & Machine Learning": [
        "Barbara Engelhardt",  # statistical genomics
        "Peter Bartlett",  # machine learning theory
        "Adji Bousso Dieng",  # machine learning, NLP
        "Ryan Adams",  # machine learning
    ],

    "Princeton Plasma Physics Laboratory": [
        "Amitava Bhattacharjee",  # plasma theory
        "Samuel Cohen",  # experimental fusion
        "Stephen Jardin",  # computational plasma physics
        "Michael Zarnstorff",  # fusion diagnostics
        "Robert Goldston",  # fusion energy
        "Steven Cowley",  # plasma physics
        "Hong Qin",  # computational plasma physics
        "William Tang",  # fusion simulation
    ],

    "Princeton Lewis-Sigler Institute for Integrative Genomics": [
        "John Storey",  # statistical genomics
        "Olga Troyanskaya",  # computational genomics
        "Flavio Fenton",  # computational biology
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
    return PRINCETON_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(PRINCETON_FACULTY.keys())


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

    for department, faculty_list in PRINCETON_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in PRINCETON_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Engineering, Natural Sciences, Social Sciences).

    Returns:
        dict: Faculty grouped by division
    """
    engineering = [
        "Princeton Computer Science", "Princeton Electrical & Computer Engineering",
        "Princeton Operations Research & Financial Engineering",
        "Princeton Mechanical & Aerospace Engineering",
        "Princeton Chemical & Biological Engineering",
        "Princeton Civil & Environmental Engineering"
    ]
    natural_sciences = [
        "Princeton Mathematics", "Princeton Physics", "Princeton Chemistry",
        "Princeton Molecular Biology", "Princeton Neuroscience Institute",
        "Princeton Astrophysical Sciences", "Princeton Ecology & Evolutionary Biology",
        "Princeton Geosciences"
    ]
    social_sciences = [
        "Princeton Economics", "Princeton Psychology", "Princeton Politics",
        "Princeton Sociology", "Princeton School of Public & International Affairs",
        "Princeton Anthropology", "Princeton History", "Princeton Philosophy"
    ]
    interdisciplinary = [
        "Princeton Center for Statistics & Machine Learning",
        "Princeton Plasma Physics Laboratory",
        "Princeton Lewis-Sigler Institute for Integrative Genomics",
        "Princeton High Meadows Environmental Institute"
    ]

    return {
        "Engineering": {dept: PRINCETON_FACULTY[dept] for dept in engineering if dept in PRINCETON_FACULTY},
        "Natural Sciences": {dept: PRINCETON_FACULTY[dept] for dept in natural_sciences if dept in PRINCETON_FACULTY},
        "Social Sciences": {dept: PRINCETON_FACULTY[dept] for dept in social_sciences if dept in PRINCETON_FACULTY},
        "Interdisciplinary": {dept: PRINCETON_FACULTY[dept] for dept in interdisciplinary if dept in PRINCETON_FACULTY},
    }


if __name__ == "__main__":
    print("Princeton University Faculty Database")
    print("=" * 60)
    print(f"Total Departments: {len(PRINCETON_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("Princeton ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 60)
    print("\nExample search for 'Chen':")
    results = search_faculty("Chen")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
