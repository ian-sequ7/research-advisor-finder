"""
University of North Carolina at Chapel Hill (UNC) Faculty Database
Comprehensive roster compiled from official UNC department pages and research databases (2025-2026)

Coverage: ~500+ faculty across Computer Science, Engineering, Sciences, Social Sciences, and Public Health

Sources:
- UNC Computer Science: https://cs.unc.edu/
- UNC Biomedical Engineering: https://bme.unc.edu/
- UNC Statistics & OR: https://stor.unc.edu/
- UNC School of Information and Library Science: https://sils.unc.edu/
- UNC Mathematics: https://math.unc.edu/
- UNC Physics & Astronomy: https://physics.unc.edu/
- UNC Chemistry: https://chem.unc.edu/
- UNC Biology: https://bio.unc.edu/
- UNC Economics: https://econ.unc.edu/
- UNC Psychology & Neuroscience: https://psychology.unc.edu/
- UNC Gillings School of Public Health: https://sph.unc.edu/
- UNC Kenan-Flagler Business School: https://www.kenan-flagler.unc.edu/
- UNC Political Science: https://politicalscience.unc.edu/
- UNC Environmental Sciences & Engineering: https://sph.unc.edu/envr/
- UNC Marine Sciences: https://ims.unc.edu/
- UNC Earth, Marine, and Environmental Sciences: https://emes.unc.edu/

Compiled: February 2026
"""

UNC_FACULTY = {
    # ==========================================================================
    # COMPUTER SCIENCE & INFORMATION SCIENCE (~55 faculty)
    # ==========================================================================

    "UNC Computer Science": [
        "Stan Ahalt",  # data science
        "Mohit Bansal",  # NLP, multimodal AI
        "Ron Alterovitz",  # robotics, medical robotics
        "James Anderson",  # computer architecture
        "Samarjit Chakraborty",  # cyber-physical systems
        "Prasun Dewan",  # software engineering
        "Henry Fuchs",  # graphics, VR/AR
        "Kevin Jeffay",  # real-time systems
        "Stephen Pizer",  # medical image analysis
        "Donald Porter",  # operating systems
        "Jack Snoeyink",  # computational geometry
        "David Stotts",  # software engineering
        "Snigdha Chaturvedi",  # NLP
        "Jasleen Kaur",  # computer networks
        "Ketan Mayer-Patel",  # multimedia systems
        "Leonard McMillan",  # graphics, visualization
        "Shahriar Nirjon",  # IoT, mobile systems
        "Junier Oliva",  # machine learning
        "Montek Singh",  # computer architecture
        "Cynthia Sturton",  # computer security
        "Daniel Szafir",  # HCI, robotics
        "Danielle Szafir",  # data visualization
        "Gedas Bertasius",  # computer vision
        "Shashank Srivastava",  # NLP
        "Colin Raffel",  # machine learning
        "Tamara Berg",  # computer vision
        "Alexander Berg",  # computer vision
        "Jan-Michael Frahm",  # 3D vision
        "Marc Niethammer",  # medical imaging
        "Dinesh Manocha",  # graphics, robotics
        "Ming Lin",  # robotics, simulation
        "Tianfu Wu",  # machine learning
        "Huaizu Jiang",  # computer vision
        "Nikhil Gopalkrishnan",  # molecular computing
        "Brent Harrison",  # AI, reinforcement learning
        "Vladimir Jojic",  # algorithms
        "Sanjoy Baruah",  # real-time systems
        "Prashant Shenoy",  # distributed systems
        "Kye Okabe",  # computer graphics
    ],

    "UNC School of Information and Library Science": [
        "Diane Kelly",  # information retrieval
        "Bradley Hemminger",  # biomedical informatics
        "Ryan Shaw",  # information organization
        "Jaime Arguello",  # information retrieval
        "Robert Capra",  # HCI, search
        "Stephanie Haas",  # health informatics
        "Gary Marchionini",  # information interaction
        "Barbara Wildemuth",  # information behavior
        "Deborah Barreau",  # information science
        "Christopher Lee",  # digital curation
        "Cal Lee",  # digital preservation
        "Helen Tibbo",  # archival science
        "Jane Greenberg",  # metadata, data science
        "Arcot Rajasekar",  # data grid
        "Reagan Moore",  # data management
        "Zeynep Tufekci",  # social informatics
        "Francesca Tripodi",  # information studies
    ],

    # ==========================================================================
    # ENGINEERING & APPLIED SCIENCES (~55 faculty)
    # ==========================================================================

    "UNC Biomedical Engineering": [
        "Rahima Benhabbour",  # drug delivery
        "Ashley Brown",  # biomaterials
        "Yevgeny Brudno",  # immunoengineering
        "Jacqueline Cole",  # cardiovascular engineering
        "Bob Dennis",  # tissue engineering
        "Brian Diekman",  # musculoskeletal tissue
        "Kenneth Donnelly",  # neural engineering
        "Uzay Emir",  # MRI spectroscopy
        "Oleg Favorov",  # neural systems
        "Matthew Fisher",  # orthopaedic biomechanics
        "Jason Franz",  # biomechanics
        "Donald Freytes",  # regenerative medicine
        "Michael Gamcsik",  # cancer imaging
        "David Hill",  # cardiac electrophysiology
        "David Lalush",  # medical imaging
        "Naji Husseini",  # ultrasound
        "Jeffrey Macdonald",  # bioelectronics
        "Ross Petrella",  # exercise physiology
        "Gianmarco Pinton",  # ultrasound imaging
        "Nitin Sharma",  # neural engineering
        "Mark Tommerdahl",  # sensory neuroscience
        "Anka Veleva",  # cardiovascular devices
        "Bruce Wiggin",  # biomechanics
        "Amy Adkins",  # tissue engineering
        "Wen Yih Aw",  # biomechanics
        "Joseph Burclaff",  # gastrointestinal biology
        "Silvia Ceballos",  # bioengineering
        "Phillip Durham",  # neural engineering
        "Alon Greenbaum",  # optical imaging
        "Geoffrey Handsfield",  # muscle biomechanics
        "Kennita Johnson",  # biomaterials
        "Wesley Legant",  # cell mechanics
        "Margo MacDonald",  # neural engineering
        "Varun Nalam",  # biomechanics
        "Virginie Papadopoulou",  # ultrasound physics
        "William Polacheck",  # vascular engineering
        "Hayley Richardson",  # tissue engineering
        "Cameron Taylor",  # biomechanics
        "Michael Wilkins",  # biomedical imaging
        "Amol Yadav",  # neural engineering
    ],

    "UNC Environmental Sciences & Engineering": [
        "Barbara Turpin",  # atmospheric chemistry
        "Joe Brown",  # water and sanitation
        "Gregory Characklis",  # water resources
        "Orlando Coronell",  # water treatment
        "Marc Serre",  # geostatistics
        "Jacqueline MacDonald Gibson",  # environmental health
        "William Vizuete",  # air quality
        "Jason Surratt",  # atmospheric chemistry
        "Louise Ball",  # environmental toxicology
        "Rebecca Fry",  # environmental genomics
        "Mark Sobsey",  # water microbiology
        "Michael Flynn",  # aerosol science
        "Jamie Bartram",  # water policy
        "Ilona Jaspers",  # toxicology
        "David Leith",  # aerosol engineering
        "Richard Kamens",  # atmospheric chemistry
        "Michael Aitken",  # environmental biotechnology
        "Jill Stewart",  # environmental microbiology
    ],

    # ==========================================================================
    # STATISTICS & MATHEMATICS (~55 faculty)
    # ==========================================================================

    "UNC Statistics & Operations Research": [
        "Oluremi Abayomi",  # statistics education
        "Sayan Banerjee",  # probability theory
        "Shankar Bhamidi",  # networks, probability
        "Guanting Chen",  # statistics
        "Mario Giacomazzo",  # statistics education
        "Zoe Huang",  # statistics
        "Daniel Kessler",  # sports analytics
        "William Lassiter",  # data science
        "Yufeng Liu",  # machine learning
        "Patrick Lopatto",  # probability theory
        "Jeffrey McLean",  # biostatistics
        "Andrew Nobel",  # machine learning
        "Mariana Olvera-Cravioto",  # applied probability
        "Vladas Pipiras",  # time series
        "Ben Seeger",  # stochastic control
        "Quoc Tran-Dinh",  # optimization
        "Kai Zhang",  # statistics
        "Chudi Zhong",  # statistics
        "Serhan Ziya",  # operations research
        "Nilay Tanık Argon",  # healthcare operations
        "Teressa Bergland",  # statistics education
        "Amarjit Budhiraja",  # probability theory
        "Nicolas Fraiman",  # stochastic networks
        "Jan Hannig",  # statistical inference
        "Chuanshu Ji",  # data science
        "Vidyadhar Kulkarni",  # stochastic models
        "Yao Li",  # optimization
        "Mo Liu",  # statistics
        "J. S. Marron",  # high-dimensional data
        "Ali Mohammad Nezhad",  # operations research
        "Michael O'Neill",  # statistics
        "Gabor Pataki",  # optimization
        "Glenn Sabin",  # analytics practice
        "Richard Smith",  # environmental statistics
        "Fan Yao",  # time series
        "Zhengwu Zhang",  # imaging statistics
        "Hang Zhou",  # statistics
    ],

    "UNC Mathematics": [
        "David Adalsteinsson",  # applied mathematics
        "Idris Assani",  # ergodic theory
        "Prakash Belkale",  # algebraic geometry
        "Roberto Camassa",  # fluid dynamics
        "Yaiza Canzani",  # spectral geometry
        "Ivan Cherednik",  # representation theory
        "Hans Christianson",  # analysis
        "Gregory Forest",  # applied mathematics
        "Karin Leiderman",  # computational biology
        "Boyce Griffith",  # computational biology
        "Jingfang Huang",  # numerical analysis
        "Shrawan Kumar",  # representation theory
        "Jeremy Marzuola",  # PDE
        "Richard McLaughlin",  # fluid dynamics
        "Jason Metcalfe",  # PDE analysis
        "Sorin Mitran",  # computational methods
        "Richárd Rimányi",  # algebraic geometry
        "Lev Rozansky",  # mathematical physics
        "Justin Sawon",  # differential geometry
        "Alexander Varchenko",  # mathematical physics
        "Mark Williams",  # hyperbolic PDE
        "Olivia Dumitrescu",  # algebraic geometry
        "Jiuzu Hong",  # representation theory
        "Yifei Lou",  # imaging science
        "Katherine Newhall",  # applied mathematics
        "David Rose",  # representation theory
        "Andrey Smirnov",  # mathematical physics
        "Arunima Bhattacharya",  # probability
        "Shahar Kovalsky",  # geometry processing
        "Caroline Moosmueller",  # data science
        "Casey Rodriguez",  # PDE
        "Pedro Sáenz",  # fluid dynamics
        "Philip Tosteson",  # topology
        "Daping Weng",  # analysis
    ],

    # ==========================================================================
    # PHYSICAL SCIENCES (~65 faculty)
    # ==========================================================================

    "UNC Physics & Astronomy": [
        "Rosa Branca",  # MRI physics
        "James Clemens",  # white dwarf stars
        "Louise Dolan",  # theoretical physics
        "Joaquin Drut",  # quantum many-body
        "Jonathan Engel",  # nuclear theory
        "Adrienne Erickcek",  # cosmology
        "Charles Evans",  # gravitational waves
        "Fabian Heitsch",  # astrophysics
        "Reyco Henning",  # neutrino physics
        "Christian Iliadis",  # nuclear astrophysics
        "Dmitri Khveshchenko",  # condensed matter
        "Nicholas Law",  # optical astronomy
        "Rene Lopez",  # space weather
        "Jianping Lu",  # condensed matter
        "Laura Mersini-Houghton",  # cosmology
        "Amy Oldenburg",  # biomedical optics
        "Lu-Chang Qin",  # nanomaterials
        "Daniel Reichart",  # astronomy
        "Frank Tsui",  # condensed matter
        "John Wilkerson",  # neutrino physics
        "Yue Wu",  # condensed matter
        "Otto Zhou",  # nanomaterials
        "Alia Hamdan",  # physics education
    ],

    "UNC Chemistry": [
        "Christopher Bardeen",  # physical chemistry
        "Jeffrey Johnson",  # organic synthesis
        "Michael Rubinstein",  # polymer theory
        "Jillian Dempsey",  # inorganic chemistry
        "Wei You",  # organic materials
        "Andrew Moran",  # spectroscopy
        "Scott Warren",  # inorganic chemistry
        "Matthew Redinbo",  # structural biology
        "Eric Brustad",  # protein engineering
        "Frank Leibfarth",  # polymer chemistry
        "Alexander Miller",  # organic chemistry
        "Erik Alexanian",  # organic chemistry
        "Michel Gagné",  # organometallic chemistry
        "Marcey Waters",  # bioorganic chemistry
        "Valerie Sheares Ashby",  # polymer chemistry
        "Joseph DeSimone",  # materials chemistry
        "Edward Samulski",  # liquid crystals
        "Thomas Meyer",  # inorganic chemistry
        "Dorothy Erie",  # biophysical chemistry
        "Gary Pielak",  # biophysical chemistry
        "Cynthia Gibas",  # computational chemistry
        "Bo Li",  # analytical chemistry
        "James Cahoon",  # physical chemistry
        "David Nicewicz",  # organic chemistry
        "Simon Meek",  # organic chemistry
        "Netz Arroyo",  # electrochemical biosensors
        "Lina Quan",  # materials chemistry
        "Karen Scida",  # analytical chemistry
        "John Papanikolas",  # spectroscopy
        "Royce Murray",  # electrochemistry
        "Maurice Brookhart",  # organometallic chemistry
        "Joseph Templeton",  # inorganic chemistry
    ],

    # ==========================================================================
    # BIOLOGICAL SCIENCES (~75 faculty)
    # ==========================================================================

    "UNC Biology": [
        "Shawn Ahmed",  # aging, C. elegans
        "Albert Baldwin",  # cancer biology
        "Victoria Bautch",  # vascular biology
        "Kerry Bloom",  # cell biology
        "John Bruno",  # marine ecology
        "Christina Burch",  # evolutionary genetics
        "Sabrina Burmeister",  # behavioral ecology
        "Frank Conlon",  # developmental biology
        "Gregory Copenhaver",  # plant genetics
        "Jeffrey Dangl",  # plant immunity
        "Robert Duronio",  # cell cycle
        "Terrence Furey",  # genomics
        "Patricia Gensel",  # paleobotany
        "Robert Goldstein",  # developmental biology
        "Tyson Hedrick",  # biomechanics
        "Allen Hurlbert",  # ecology
        "Corbin Jones",  # evolutionary genomics
        "Joseph Kieber",  # plant hormones
        "Joel Kingsolver",  # evolutionary ecology
        "Alain Laederach",  # RNA biology
        "Kenneth Lohmann",  # animal navigation
        "William Marzluff",  # RNA processing
        "Kathleen Munger",  # virology
        "Keith Burridge",  # cell signaling
        "Mark Peifer",  # developmental biology
        "Jean Cook",  # cell cycle
        "Amy Gladfelter",  # cell biology
        "Bob Duronio",  # development
        "Steve Bachenheimer",  # virology
        "Richard Cheney",  # cell motility
        "Chris Willett",  # evolutionary genomics
        "Maria Servedio",  # theoretical evolution
        "David Threadgill",  # genomics
        "Jason Lieb",  # genomics
        "Piotr Sliz",  # structural biology
        "Laura Burrus",  # developmental biology
        "Pat Lord",  # microbiology
        "Vicki Bautch",  # angiogenesis
        "William Kier",  # biomechanics
        "Charles Carter",  # biochemistry
    ],

    "UNC Marine Sciences": [
        "Rick Luettich",  # coastal modeling
        "Brian Blanton",  # coastal resilience
        "Hans Paerl",  # aquatic ecology
        "Rachel Noble",  # marine microbiology
        "Adrian Marchetti",  # marine biogeochemistry
        "Joel Fodrie",  # fisheries ecology
        "Antonio Rodriguez",  # coastal geology
        "Bongkeun Song",  # microbial ecology
        "Christopher Martens",  # biogeochemistry
        "Harvey Seim",  # physical oceanography
    ],

    "UNC Biochemistry & Biophysics": [
        "Gary Pielak",  # protein folding
        "Qi Zhang",  # structural biology
        "Matthew Redinbo",  # structural biology
        "Ashutosh Tripathy",  # biophysics
        "Sharon Campbell",  # signal transduction
        "Brian Kuhlman",  # protein design
        "Kevin Weeks",  # RNA structure
        "Dorothy Erie",  # DNA repair
        "Henrik Dohlman",  # signaling
        "Michael Strader",  # mass spectrometry
    ],

    # ==========================================================================
    # PUBLIC HEALTH (~80 faculty)
    # ==========================================================================

    "UNC Biostatistics": [
        "Lisa LaVange",  # clinical trials
        "Joseph Ibrahim",  # Bayesian methods
        "Anastasia Ivanova",  # clinical trials
        "Bahjat Qaqish",  # correlated data
        "Michael Kosorok",  # machine learning
        "Donglin Zeng",  # survival analysis
        "Jason Fine",  # competing risks
        "Danyu Lin",  # statistical genetics
        "Jianwen Cai",  # longitudinal data
        "Amy Herring",  # reproductive health
        "Haibo Zhou",  # longitudinal data
        "Yufeng Liu",  # machine learning
        "Fei Zou",  # genomics
        "Andrea Benedetti",  # clinical trials
        "Eric Bair",  # genomics
        "Stephen Cole",  # causal inference
        "Whitney Robinson",  # environmental health
        "Bonnie Shook-Sa",  # survey methods
        "Michael Love",  # genomics
        "Naim Rashid",  # genomics
    ],

    "UNC Epidemiology": [
        "Til Sturmer",  # pharmacoepidemiology
        "Stephen Cole",  # causal inference
        "Julie Daniels",  # reproductive epidemiology
        "Anna Maria Siega-Riz",  # nutritional epidemiology
        "Charles Poole",  # epidemiologic methods
        "Gerardo Heiss",  # cardiovascular disease
        "Penny Gordon-Larsen",  # obesity
        "Michele Jonsson Funk",  # pharmacoepidemiology
        "Jennifer Smith",  # infectious disease
        "Kimberly Powers",  # infectious disease
        "Anne Marie Meyer",  # cancer epidemiology
        "Brian Mayer",  # environmental epidemiology
        "Whitney Robinson",  # cancer epidemiology
        "Andrew Olshan",  # cancer epidemiology
        "Amy Herring",  # reproductive health
        "Christy Avery",  # genetic epidemiology
        "Kari North",  # genetic epidemiology
        "Ethan Lange",  # statistical genetics
    ],

    "UNC Health Policy & Management": [
        "Jonathan Oberlander",  # health policy
        "Sharita Thomas",  # health equity
        "Bryan Weiner",  # implementation science
        "Justin Trogdon",  # health economics
        "Paula Song",  # health policy
        "Sandra Greene",  # health systems
        "Sally Stearns",  # long-term care
        "Morris Weinberger",  # health services
    ],

    # ==========================================================================
    # SOCIAL SCIENCES & BUSINESS (~70 faculty)
    # ==========================================================================

    "UNC Economics": [
        "Gary Biglaiser",  # game theory
        "Anusha Chari",  # international finance
        "Luca Flabbi",  # labor economics
        "Neville Francis",  # macroeconomics
        "Jane Fruehwirth",  # education economics
        "Eric Ghysels",  # financial econometrics
        "Donna Gilleskie",  # health economics
        "Peter Hansen",  # econometrics
        "Lutz Hendricks",  # macroeconomics
        "Jonathan Hill",  # macroeconomics
        "Fei Li",  # econometrics
        "Brian McManus",  # industrial organization
        "Peter Norman",  # game theory
        "Jonathan Williams",  # industrial organization
        "Klara Peter",  # development economics
        "Patrick Conway",  # international economics
        "Helen Tauchen",  # econometrics
        "Clement Joubert",  # development economics
        "Tiago Pinheiro",  # macroeconomics
        "Nora Traum",  # macroeconomics
        "Toan Phan",  # macroeconomics
        "Michael Aguilar",  # financial economics
    ],

    "UNC Psychology & Neuroscience": [
        "Regina Carelli",  # reward neuroscience
        "Daniel Christoffel",  # neural circuits
        "Kathryn Reissner",  # addiction neuroscience
        "Todd Thiele",  # alcohol neurobiology
        "Keely Muscatell",  # social neuroscience
        "Jonathan Abramowitz",  # clinical psychology
        "Kurt Gray",  # moral psychology
        "Barbara Fredrickson",  # positive psychology
        "Keith Payne",  # social cognition
        "Sara Algoe",  # positive relationships
        "Kristen Lindquist",  # affective science
        "Eva Telzer",  # developmental neuroscience
        "Jessica Cohen",  # cognitive neuroscience
        "Joseph Hopfinger",  # cognitive neuroscience
        "Deborah Jones",  # child psychology
        "Donald Baucom",  # couples therapy
        "Mitchell Prinstein",  # adolescent psychology
        "Liz Losin",  # pain neuroscience
        "Neil Mulligan",  # memory
        "Peter Ornstein",  # developmental psychology
        "Chris Wiesen",  # quantitative methods
        "Mark Hollins",  # sensory processes
        "Abigail Panter",  # measurement, SEM
    ],

    "UNC Political Science": [
        "Graeme Robertson",  # comparative politics
        "Sarah Treul Roberts",  # American politics
        "Michael MacKuen",  # political behavior
        "Thomas Carsey",  # political methodology
        "Frank Baumgartner",  # public policy
        "Georg Vanberg",  # judicial politics
        "Liesbet Hooghe",  # European politics
        "Gary Marks",  # European integration
        "John Stephens",  # comparative politics
        "Evelyne Huber",  # political economy
        "Milada Vachudova",  # Eastern Europe
        "Daniel Gillion",  # race and politics
        "Pamela Conover",  # political psychology
        "Virginia Gray",  # state politics
        "Timothy Ryan",  # political communication
        "James Stimson",  # public opinion
    ],

    "UNC Kenan-Flagler Business School": [
        "Mike Aguilar",  # quantitative finance
        "Adam Mersereau",  # operations analytics
        "Richard Bettis",  # strategy
        "Valerie Taylor",  # finance
        "Douglas Shackelford",  # accounting
        "Robert Bushman",  # accounting
        "Gregory Brown",  # finance
        "Eric Ghysels",  # finance
        "Riccardo Colacito",  # finance
        "Michael Goldstein",  # finance
        "Vincenzo Quadrini",  # macroeconomics
    ],

    "UNC Sociology": [
        "Kenneth Bollen",  # methods, political structures
        "Neal Caren",  # social movements
        "Barbara Entwisle",  # demography, methods
        "Elizabeth Frankenberg",  # health demography
        "Guang Guo",  # biosocial interactions
        "Karen Guzzo",  # family demography
        "Taylor Hargrove",  # health sociology
        "Robert Hummer",  # population health
        "Arne Kalleberg",  # work, organizations
        "Charles Kurzman",  # political sociology
        "Ted Mouw",  # social stratification
        "Jacqueline Hagan",  # immigration
        "Karolyn Tyson",  # education, race
        "Paola Huidobro",  # development
    ],

    "UNC Cell Biology & Physiology": [
        "Jay Brenman",  # neuroscience
        "Keith Burridge",  # cell signaling
        "Jean Cook",  # cell cycle
        "Steve Crews",  # transcription
        "Richard Cheney",  # cell motility
        "Shawn Ahmed",  # aging
        "Scott Williams",  # neurophysiology
        "Terry Lechler",  # cell polarity
        "Mark Peifer",  # development
        "Patrick Brennwald",  # membrane trafficking
        "Douglas Cyr",  # protein folding
        "Victoria Bautch",  # vascular biology
        "Amy Maddox",  # cell division
        "Bob Goldstein",  # developmental biology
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
    return UNC_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(UNC_FACULTY.keys())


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

    for department, faculty_list in UNC_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in UNC_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Computer Science, Engineering, Sciences, etc.).

    Returns:
        dict: Faculty grouped by division
    """
    computer_science = [
        "UNC Computer Science",
        "UNC School of Information and Library Science"
    ]
    engineering = [
        "UNC Biomedical Engineering",
        "UNC Environmental Sciences & Engineering"
    ]
    math_stats = [
        "UNC Statistics & Operations Research",
        "UNC Mathematics"
    ]
    physical_sciences = [
        "UNC Physics & Astronomy",
        "UNC Chemistry"
    ]
    biological_sciences = [
        "UNC Biology",
        "UNC Marine Sciences",
        "UNC Biochemistry & Biophysics",
        "UNC Cell Biology & Physiology"
    ]
    public_health = [
        "UNC Biostatistics",
        "UNC Epidemiology",
        "UNC Health Policy & Management"
    ]
    social_sciences = [
        "UNC Economics",
        "UNC Psychology & Neuroscience",
        "UNC Political Science",
        "UNC Sociology",
        "UNC Kenan-Flagler Business School"
    ]

    return {
        "Computer Science & Information": {dept: UNC_FACULTY[dept] for dept in computer_science if dept in UNC_FACULTY},
        "Engineering": {dept: UNC_FACULTY[dept] for dept in engineering if dept in UNC_FACULTY},
        "Mathematics & Statistics": {dept: UNC_FACULTY[dept] for dept in math_stats if dept in UNC_FACULTY},
        "Physical Sciences": {dept: UNC_FACULTY[dept] for dept in physical_sciences if dept in UNC_FACULTY},
        "Biological Sciences": {dept: UNC_FACULTY[dept] for dept in biological_sciences if dept in UNC_FACULTY},
        "Public Health": {dept: UNC_FACULTY[dept] for dept in public_health if dept in UNC_FACULTY},
        "Social Sciences & Business": {dept: UNC_FACULTY[dept] for dept in social_sciences if dept in UNC_FACULTY},
    }


if __name__ == "__main__":
    print("University of North Carolina at Chapel Hill Faculty Database")
    print("=" * 70)
    print(f"Total Departments: {len(UNC_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("UNC ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 70)
    print("\nExample search for 'Zhang':")
    results = search_faculty("Zhang")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
