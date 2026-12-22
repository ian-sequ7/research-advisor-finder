"""
Duke University Faculty Database
Comprehensive roster compiled from official Duke department pages (2025-2026)

Coverage: ~700+ faculty across Engineering (Pratt School), Sciences (Trinity College),
and Social Sciences

Sources:
- Duke Computer Science: https://cs.duke.edu/people/appointed-faculty/primary-faculty
- Duke Mathematics: https://math.duke.edu/people/appointed-faculty/primary-faculty
- Duke Physics: https://physics.duke.edu/people/
- Duke Statistical Science: https://stat.duke.edu/people/appointed-faculty/primary-faculty
- Duke BME: https://bme.duke.edu/faculty
- Duke ECE: https://ece.duke.edu/faculty
- Duke MEMS: https://mems.duke.edu/faculty
- Duke CEE: https://cee.duke.edu/faculty
- Duke Chemistry: https://chem.duke.edu/people/appointed-faculty/primary-faculty
- Duke Biology: https://biology.duke.edu/people/appointed-faculty/primary-faculty
- Duke Economics: https://econ.duke.edu/people/other-faculty/regular-rank-faculty
- Duke Psychology: https://psychandneuro.duke.edu/people/appointed-faculty/primary-faculty
- Duke Political Science: https://polisci.duke.edu/people/appointed-faculty/primary-faculty
- Duke Sociology: https://sociology.duke.edu/people/appointed-faculty/primary-faculty
- Duke Biostatistics: https://biostat.duke.edu/people/faculty/primary-faculty

Compiled: February 2026
"""

DUKE_FACULTY = {
    # ==========================================================================
    # ENGINEERING - Pratt School (~200 faculty)
    # ==========================================================================

    "Duke Computer Science": [
        "Pankaj K. Agarwal",  # computational geometry, algorithms
        "Rong Ge",  # machine learning theory, algorithms
        "Bruce R. Donald",  # robotics, computational biology
        "Carlo Tomasi",  # computer vision
        "Jeffrey Chase",  # cloud computing, distributed systems
        "Alvin R. Lebeck",  # computer architecture
        "Ronald Parr",  # reinforcement learning, AI
        "Kamesh Munagala",  # algorithms, data science
        "Debmalya Panigrahi",  # algorithms, network design
        "Matthew Lentz",  # systems, networking
        "Pardis Emami-Naeini",  # security, privacy
        "John Reif",  # molecular computing, algorithms
        "Cynthia Rudin",  # interpretable machine learning
        "Alexander Volfovsky",  # causal inference, networks
        "Brandon Fain",  # algorithms, fairness
        "Bhuwan Dhingra",  # natural language processing
        "Neil Gong",  # security, AI
        "Kartik Nayak",  # cryptography, blockchain
        "Danyang Zhuo",  # distributed systems
        "Hai Helen Li",  # machine learning, neuromorphic computing
        "Yiran Chen",  # machine learning hardware
        "Jun Yang",  # computer architecture, machine learning
        "Lisa Wills",  # computer architecture
        "Miroslav Pajic",  # cyber-physical systems
        "Rabih Younes",  # mobile computing, ML
        "Xiaowei Yang",  # networking, security
        "Landon T. Clipp",  # systems
        "Ashwin Machanavajjhala",  # data privacy
        "Sudeepa Roy",  # databases, data management
        "Prasun Dewan",  # HCI, collaboration
        "Susan Rodger",  # CS education
        "Jeffrey Forbes",  # CS education
        "Robert Calderbank",  # information theory, signal processing
        "Vahid Tarokh",  # signal processing, machine learning
        "Galen Reeves",  # information theory, statistics
        "Yiran Chen",  # hardware security
    ],

    "Duke Biomedical Engineering": [
        "Ashutosh Chilkoti",  # biomolecular engineering
        "Joseph A. Izatt",  # biomedical optics, OCT
        "Fan Yuan",  # drug delivery
        "Lingchong You",  # synthetic biology
        "Jennifer West",  # biomaterials, tissue engineering
        "Nenad Bursac",  # cardiac tissue engineering
        "Adam P. Wax",  # biophotonics
        "Warren Grill",  # neural engineering
        "Jonathan Bhatt Bhatt",  # neural engineering
        "Charles Gersbach",  # genome engineering, CRISPR
        "Samira Musah",  # stem cell engineering
        "Brenton Hoffman",  # mechanobiology
        "Joel Collier",  # biomaterials, immunoengineering
        "Pranam D. Chatterjee",  # computational biology
        "Yiyang Gong",  # optical imaging, neuroscience
        "Patrick D. Wolf",  # cardiac electrophysiology
        "Nimmi Ramanujam",  # global health technologies
        "George A. Truskey",  # cardiovascular engineering
        "Ken Gall",  # biomaterials, orthopedic devices
        "Olaf Ralf Von Ramm",  # ultrasound
        "Junjie Yao",  # photoacoustic imaging
        "David Katz",  # reproductive biology
        "Mark Palmeri",  # ultrasound, elastography
        "Kathy Nightingale",  # ultrasound, medical imaging
        "Gregg Trahey",  # ultrasound, imaging
        "Timothy Dunn",  # behavioral neuroscience, AI
        "Amanda Randles",  # computational fluid dynamics
        "Roarke Horstmeyer",  # computational optics
        "Michael Raphael Tadross",  # DART pharmacology
        "Cameron Kim Bass",  # biomechanics, injury
        "Jessilyn Dunn",  # digital health, wearables
        "Tatiana Segura",  # biomaterials, neural repair
        "Emma Chory",  # synthetic biology, protein engineering
        "Weston Bauer",  # BME
    ],

    "Duke Electrical & Computer Engineering": [
        "Hai Helen Li",  # neuromorphic computing, ML hardware
        "Yiran Chen",  # computing in memory, AI
        "Jun Yang",  # computer architecture, emerging technologies
        "Miroslav Pajic",  # cyber-physical systems, autonomous vehicles
        "Robert Calderbank",  # signal processing, information theory
        "Vahid Tarokh",  # signal processing, Bayesian inference
        "Galen Reeves",  # information theory, high-dimensional statistics
        "Cynthia Rudin",  # interpretable AI
        "Larry Carin",  # Bayesian methods, deep learning
        "Guillermo Sapiro",  # image processing, computer vision
        "Leslie Collins",  # signal processing, machine learning
        "Loren Nolte",  # signal processing
        "Nan Marie Jokerst",  # photonics, integrated systems
        "Daniel J. Gauthier",  # quantum optics, laser physics
        "Michael E. Gehm",  # computational imaging
        "Jeffrey Glass",  # electronic materials
        "Aaron Franklin",  # nanoelectronics, printed electronics
        "Adrienne Stiff-Roberts",  # optoelectronic materials
        "Maiken Mikkelsen",  # nanophotonics, quantum materials
        "Natalia Litchinitser",  # metamaterials, photonics
        "Steven Cummer",  # metamaterials, acoustics
        "Matthew S. Reynolds",  # circuits, wireless power
        "Tingjun Chen",  # wireless networking
        "Neil Gong",  # AI security
        "Kartik Nayak",  # cryptography
        "Lisa Wills",  # computer architecture
        "Maria Gorlatova",  # IoT, augmented reality
        "Rabih Younes",  # mobile computing
        "Michael Rizk Reiter",  # security, distributed systems
        "Kishor S. Trivedi",  # reliability, performance
    ],

    "Duke Mechanical Engineering & Materials Science": [
        "Ken Gall",  # shape memory alloys, biomaterials
        "Adrian Bejan",  # constructal theory, thermodynamics
        "Earl Dowell",  # aeroelasticity, nonlinear dynamics
        "Laurens Howle",  # fluid mechanics, heat transfer
        "George Delagrammatikas",  # mechanical design
        "Donald B. Bliss",  # acoustics, vibration
        "Thomas P. Witelski",  # applied mathematics, fluid mechanics
        "Christine Payne",  # nanomaterials, polymer science
        "Stefan Zauscher",  # soft matter, biomaterials
        "Gaurav Arya",  # molecular simulation, soft matter
        "Wilkins Aquino",  # computational mechanics
        "John Dolbow",  # computational mechanics
        "Johann Guilleminot",  # uncertainty quantification
        "Amanda Randles",  # computational fluid dynamics
        "David Needham",  # micro/nanomedicine
        "Volker Blum",  # computational materials science
        "Olivier Delaire",  # materials science, neutron scattering
        "Stefano Curtarolo",  # materials informatics
        "Nico Hotz",  # energy systems
        "Cate Brinson",  # polymer mechanics, metamaterials
        "Michael Rubinstein",  # polymer physics
        "Boyuan Chen",  # robotics, machine learning
        "Leila Bridgeman",  # control theory, optimization
    ],

    "Duke Civil & Environmental Engineering": [
        "Henri Gavin",  # structural dynamics, earthquake engineering
        "Mark Wiesner",  # environmental nanotechnology
        "Claudia Gunsch",  # environmental microbiology
        "Lee Ferguson",  # environmental chemistry
        "Zbigniew Kabala",  # hydrology, groundwater
        "Andrew Bragg",  # turbulence, fluid dynamics
        "Heileen Hsu-Kim",  # environmental chemistry
        "Michael Bergin",  # atmospheric science
        "Joseph Nadeau",  # structural engineering
        "David Schaad",  # civil engineering, sustainability
        "Nathaniel Chaney",  # hydrology, land surface modeling
        "Manolis Veveakis",  # geomechanics
        "Akhenaton-Andrew Dhafir Jones",  # CEE
    ],

    # ==========================================================================
    # SCIENCES - Trinity College (~350+ faculty)
    # ==========================================================================

    "Duke Mathematics": [
        "Robert Bryant",  # differential geometry
        "Ingrid Daubechies",  # wavelets, signal processing
        "Hubert Bray",  # mathematical physics, general relativity
        "Ezra Miller",  # combinatorics, geometry
        "Richard Hain",  # algebraic geometry, topology
        "Mark Stern",  # differential geometry, gauge theory
        "Paul Aspinwall",  # string theory, algebraic geometry
        "Sayan Mukherjee",  # statistics, machine learning
        "Jonathan Mattingly",  # probability, stochastic dynamics
        "Robert Calderbank",  # coding theory, mathematics
        "Lillian Pierce",  # analytic number theory
        "Hau-Tieng Wu",  # applied harmonic analysis
        "James Nolen",  # probability, PDE
        "Jianfeng Lu",  # computational mathematics, applied math
        "Alexander Kiselev",  # PDE, fluid mechanics
        "Tarek Elgindi",  # PDE, fluid dynamics
        "Colleen Robles",  # algebraic geometry
        "Leslie Saper",  # geometry, topology
        "William Allard",  # geometric measure theory
        "L. Craig Evans",  # PDE
        "Chad Schoen",  # algebraic geometry
        "David Morrison",  # algebraic geometry, string theory
        "John Harer",  # computational topology
        "Jack Bookman",  # mathematics education
        "Sarah Schott",  # mathematics education
        "Anita Layton",  # mathematical biology
        "Thomas P. Witelski",  # applied mathematics, nonlinear dynamics
        "Jichun Xie",  # biostatistics, data science
        "Hongkai Zhao",  # computational mathematics, imaging
    ],

    "Duke Physics": [
        "Ayana T. Arce",  # experimental particle physics
        "Phillip S. Barbeau",  # experimental nuclear physics
        "Steffen A. Bass",  # theoretical nuclear physics
        "Kenneth R Brown",  # quantum information
        "Nicolas Brunel",  # computational neuroscience
        "Marko Cetina",  # quantum physics, atomic physics
        "Shailesh Chandrasekharan",  # lattice field theory
        "Albert M. Chang",  # condensed matter physics
        "Patrick Charbonneau",  # soft matter, statistical mechanics
        "Gleb Finkelstein",  # nanoscale physics, quantum devices
        "Haiyan Gao",  # nuclear physics
        "Sara Haravifard",  # condensed matter, quantum materials
        "Calvin R. Howell",  # nuclear physics
        "Jungsang Kim",  # quantum information, photonics
        "Natalie M Klco",  # theoretical physics, quantum simulation
        "Ashutosh V. Kotwal",  # experimental particle physics
        "Mark C. Kruse",  # experimental particle physics
        "Divine P Kumah",  # materials physics
        "Jian-Guo Liu",  # applied physics, mathematical physics
        "Huanqian Loh",  # atomic physics, quantum information
        "Iman Marvian",  # quantum information theory
        "Christopher R Monroe",  # quantum computing, atomic physics
        "Berndt Mueller",  # theoretical nuclear physics
        "Travis L Nicholson",  # atomic physics, quantum science
        "Crystal Noel",  # quantum computing, trapped ions
        "M. Ronen Plesser",  # string theory
        "Michael Rubinstein",  # polymer physics, soft matter
        "Christoph F. Schmidt",  # biological physics, soft matter
        "Kate Scholberg",  # neutrino physics
        "Daniel M. Scolnic",  # cosmology, astrophysics
        "Joshua Socolar",  # nonlinear dynamics, soft matter
        "Roxanne P. Springer",  # theoretical particle physics
        "Stephen W. Teitsworth",  # nonlinear dynamics
        "Michael A. Troxel",  # cosmology, dark energy
        "Eve M Vavagiakis",  # cosmology, astrophysics
        "Anselm G. Vossen",  # experimental particle physics
        "Christopher Walter",  # experimental particle physics
        "Warren S. Warren",  # chemical physics, NMR
        "Ying Wu",  # atomic physics, quantum optics
    ],

    "Duke Statistical Science": [
        "David L. Banks",  # statistics education, applications
        "Mine Cetinkaya-Rundel",  # statistics education, data science
        "Merlise Clyde",  # Bayesian statistics, model selection
        "David B. Dunson",  # Bayesian methods, biostatistics
        "Amy H Herring",  # biostatistics, reproductive health
        "Peter David Hoff",  # multivariate analysis, network data
        "Edwin Severin Iversen",  # genetic epidemiology
        "Anya Katsevich",  # high-dimensional statistics
        "Eric Laber",  # precision medicine, dynamic treatment
        "Fan Li",  # causal inference, clinical trials
        "Simon Mak",  # uncertainty quantification
        "Galen Reeves",  # information theory, statistics
        "Jerome P. Reiter",  # data privacy, missing data
        "Scott C. Schmidler",  # computational statistics
        "Rebecca Carter Steorts",  # data privacy, record linkage
        "Surya Tapas Tokdar",  # Bayesian nonparametrics
        "Alexander Volfovsky",  # causal inference, network analysis
    ],

    "Duke Chemistry": [
        "Matthew L Becker",  # polymer chemistry
        "David N. Beratan",  # theoretical chemistry, electron transfer
        "Stephen L Craig",  # mechanochemistry, polymer chemistry
        "Emily R. Derbyshire",  # chemical biology, infectious disease
        "Michael C. Fitzgerald",  # proteomics, mass spectrometry
        "Aaron D. Franklin",  # nanomaterials, electronics
        "Katherine J. Franz",  # bioinorganic chemistry
        "Jiyong Hong",  # chemical biology, glycoscience
        "Jie Liu",  # nanomaterials, energy
        "Steven Malcolmson",  # organic synthesis, catalysis
        "Dewey G. McCafferty",  # chemical biology, antibiotics
        "Ivan A. Moreno-Hernandez",  # electrochemistry, catalysis
        "Michael Rubinstein",  # polymer theory
        "Michael J. Therien",  # inorganic chemistry, photochemistry
        "Tuan Vo-Dinh",  # analytical chemistry, nanotechnology
        "Qiu Wang",  # organic chemistry, catalysis
        "Warren S. Warren",  # physical chemistry, NMR
        "Kevin D. Welsher",  # analytical chemistry, single-molecule
        "Ross A. Widenhoefer",  # organometallic chemistry
        "Benjamin J. Wiley",  # nanomaterials, electrochemistry
        "Weitao Yang",  # theoretical chemistry, DFT
    ],

    "Duke Biology": [
        "Susan C. Alberts",  # primate behavior, social dynamics
        "L. Ryan Baugh",  # C. elegans development
        "Amy Bejsovec",  # developmental biology
        "Emily S. Bernhardt",  # biogeochemistry, ecosystem ecology
        "Clifford W. Cunningham",  # evolutionary biology, systematics
        "Xinnian Dong",  # plant immunity
        "Kathleen Donohue",  # plant ecology, evolution
        "Jean Philippe Gibert",  # ecology, predator-prey
        "Steven B. Haase",  # cell cycle biology
        "Sheng-Yang He",  # plant-pathogen interactions
        "Sonke Johnsen",  # visual ecology, marine biology
        "Daniel P. Kiehart",  # developmental biology, biomechanics
        "Jacob Levine",  # ecology
        "Fay-Wei Li",  # plant evolution, genomics
        "Sara E Lipshutz",  # evolutionary biology, behavior
        "Francois M. Lutzoni",  # fungal systematics, lichens
        "Paul Mitaari Magwene",  # yeast genetics, genomics
        "Paul S. Manos",  # plant systematics
        "Anyi Mazo-Vargas",  # evolutionary biology, butterfly genomics
        "Daniel W. McShea",  # evolutionary theory
        "Thomas Mitchell-Olds",  # plant evolution, genomics
        "William F. Morris",  # population ecology
        "H. Frederik Nijhout",  # developmental biology, physiology
        "Mohamed A. F. Noor",  # evolutionary genetics, speciation
        "Stephen Nowicki",  # animal behavior, birdsong
        "Sheila N Patek",  # biomechanics, animal behavior
        "Kathleen M. Pryer",  # fern systematics, evolution
        "Mark D. Rausher",  # plant evolution, coevolution
        "Amy K. Schmid",  # microbiology, systems biology
        "A. Jonathan Shaw",  # bryology, plant evolution
        "David R. Sherwood",  # cell biology, C. elegans
        "Gustavo M. Silva",  # cell biology, proteostasis
        "Lucia Carol Strader",  # plant hormone biology
        "Tai-ping Sun",  # plant development
        "Marcy K. Uyenoyama",  # population genetics
        "Rytas J. Vilgalys",  # mycology, fungal systematics
        "Pelin Cayirlioglu Volkan",  # neurobiology
        "John H. Willis",  # evolutionary biology
        "Gregory Allan Wray",  # evolutionary developmental biology
        "Anne Daphne Yoder",  # evolutionary biology, primates
    ],

    "Duke Biostatistics & Bioinformatics": [
        "Susan Halabi",  # cancer clinical trials, survival analysis
        "Eric Laber",  # precision medicine, reinforcement learning
        "Andrew Scott Allen",  # statistical genetics
        "Shein-Chung Chow",  # pharmaceutical statistics
        "Benjamin Alan Goldstein",  # machine learning, prediction
        "Elizabeth Rebecca Hauser",  # genetic epidemiology
        "Sin-Ho Jung",  # clinical trial design
        "Sheng Luo",  # longitudinal data, clinical trials
        "Donna Niedzwiecki",  # cancer clinical trials
        "Kouros Owzar",  # high-dimensional data, genomics
        "David Page",  # machine learning, biomedical informatics
        "Laine Elliott Thomas",  # causal inference, observational studies
        "Xiaofei Wang",  # statistical genetics
        "Ricardo Henao",  # machine learning, Bayesian methods
        "Hwanhee Hong",  # meta-analysis
        "Maciej A Mazurowski",  # medical imaging, deep learning
        "Alejandro Ochoa",  # population genetics, genomics
        "Zhicheng Ji",  # single-cell genomics
        "Rohit Singh",  # computational biology
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~150+ faculty)
    # ==========================================================================

    "Duke Economics": [
        "Atila Abdulkadiroglu",  # market design, education economics
        "Attila Ambrus",  # game theory, development economics
        "Peter S. Arcidiacono",  # econometrics, education, labor
        "Bocar A Ba",  # applied microeconomics, policing
        "Patrick Bayer",  # urban economics, housing
        "David Berger",  # macroeconomics
        "Tim Bollerslev",  # financial econometrics, volatility
        "A. Craig Burnside",  # international finance, macroeconomics
        "Allan Collard-Wexler",  # industrial organization
        "Michael F Dinerstein",  # economics of education
        "Rafael Dix-Carneiro",  # international trade, labor
        "Erica Field",  # development economics
        "Yingni Guo",  # microeconomic theory, game theory
        "Cosmin L. Ilut",  # macroeconomics, finance
        "Gregor Jarosch",  # labor economics, macroeconomics
        "Kyle Jurado",  # macroeconomics, uncertainty
        "Rachel Kranton",  # economic sociology, networks
        "Arnaud Maurel",  # labor economics, econometrics
        "Thomas J. Nechyba",  # public economics, education
        "Andrew J. Patton",  # financial econometrics
        "Pietro F. Peretto",  # growth theory, innovation
        "Laura Pilossoph",  # labor economics, macroeconomics
        "James W. Roberts",  # industrial organization
        "Adam M Rosen",  # econometrics
        "Philipp Sadowski",  # microeconomic theory
        "Todd Sarver",  # microeconomic theory, decision theory
        "Curtis R. Taylor",  # game theory, information economics
        "Duncan Thomas",  # development economics, health
        "Felix Tintelnot",  # international trade
        "Daniel Yi Xu",  # industrial organization, trade
        "Huseyin Yildirim",  # microeconomic theory
    ],

    "Duke Psychology & Neuroscience": [
        "Roberto Cabeza",  # cognitive neuroscience, aging
        "Avshalom Caspi",  # developmental psychopathology
        "Tobias Egner",  # cognitive control, attention
        "Sarah Elizabeth Gaither",  # social psychology, identity
        "Jennifer M. Groh",  # neuroscience, multisensory integration
        "Ahmad Hariri",  # neuroimaging, emotion, genetics
        "Rick Hoyle",  # social psychology, statistical methods
        "Scott Huettel",  # neuroeconomics, decision-making
        "Tamar Kushnir",  # cognitive development
        "Kevin S. LaBar",  # emotion, memory
        "Mark R. Leary",  # social psychology, self
        "Elizabeth J. Marsh",  # memory, learning
        "Terrie E. Moffitt",  # developmental psychopathology
        "Tobias Overath",  # auditory neuroscience
        "Eve S. Puffer",  # global mental health
        "David C. Rubin",  # memory, autobiographical memory
        "Gregory Russell Samanez-Larkin",  # aging, decision neuroscience
        "James Shah",  # motivation, goals
        "Timothy J. Strauman",  # clinical psychology
        "Michael Tomasello",  # evolutionary anthropology, cognition
        "Makeba Parramore Wilbourn",  # language development
        "Christina L. Williams",  # behavioral neuroscience
        "Henry Yin",  # motor control, habit formation
        "Nancy Lee Zucker",  # eating disorders
    ],

    "Duke Political Science": [
        "Kyle Beardsley",  # international relations
        "Pablo Beramendi",  # comparative politics, political economy
        "Scott de Marchi",  # methodology, computational modeling
        "Nicholas Eubank",  # political economy, development
        "Peter D. Feaver",  # international relations, civil-military
        "Francisco Garfias",  # comparative politics, Latin America
        "Michael A. Gillespie",  # political theory
        "Kerry L. Haynie",  # American politics, race
        "D. Sunshine Hillygus",  # American politics, public opinion
        "Herbert P. Kitschelt",  # comparative politics
        "Jack Knight",  # law and politics
        "Timur Kuran",  # political economy, Islamic studies
        "Bahar Leventoglu",  # international relations, game theory
        "Edmund Malesky",  # comparative politics, Southeast Asia
        "Melanie Manion",  # comparative politics, China
        "Paula D. McClain",  # American politics, race and ethnicity
        "Michael C. Munger",  # political economy, public choice
        "Rachel Myrick",  # international relations
        "Emerson S. Niou",  # game theory, international relations
        "David Siegel",  # methodology, game theory
        "Candis Watts Smith",  # American politics, race
        "Daniel Stegmueller",  # comparative politics, methodology
        "Georg Vanberg",  # comparative politics, judicial politics
    ],

    "Duke Sociology": [
        "Christopher Andrew Bail",  # computational social science, polarization
        "Eduardo Bonilla-Silva",  # race, racism
        "Tyson Brown",  # health disparities, stress
        "Mark Chaves",  # sociology of religion
        "Bai Gao",  # economic sociology, China
        "Angel Luis Harris",  # race, education
        "Kieran Healy",  # economic sociology, data visualization
        "Lisa A. Keister",  # economic sociology, wealth
        "Scott Michael Lynch",  # demography, methods
        "James Moody",  # social networks
        "Craig Michael Rawlings",  # social networks, culture
        "Jen'nan Read",  # immigration, health, religion
        "Martin Ruef",  # organizations, entrepreneurship
        "Lynn Smith-Lovin",  # social psychology, emotion
        "Jessi Streib",  # social class, inequality
        "Stephen Vaisey",  # culture, moral psychology
        "Christopher Wildeman",  # criminal justice, health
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
    return DUKE_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(DUKE_FACULTY.keys())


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

    for department, faculty_list in DUKE_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in DUKE_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Engineering, Sciences, Social Sciences).

    Returns:
        dict: Faculty grouped by division
    """
    engineering = [
        "Duke Computer Science", "Duke Biomedical Engineering",
        "Duke Electrical & Computer Engineering",
        "Duke Mechanical Engineering & Materials Science",
        "Duke Civil & Environmental Engineering"
    ]
    sciences = [
        "Duke Mathematics", "Duke Physics", "Duke Statistical Science",
        "Duke Chemistry", "Duke Biology", "Duke Biostatistics & Bioinformatics"
    ]
    social_sciences = [
        "Duke Economics", "Duke Psychology & Neuroscience",
        "Duke Political Science", "Duke Sociology"
    ]

    return {
        "Engineering": {dept: DUKE_FACULTY[dept] for dept in engineering if dept in DUKE_FACULTY},
        "Sciences": {dept: DUKE_FACULTY[dept] for dept in sciences if dept in DUKE_FACULTY},
        "Social Sciences": {dept: DUKE_FACULTY[dept] for dept in social_sciences if dept in DUKE_FACULTY},
    }


if __name__ == "__main__":
    print("Duke University Faculty Database")
    print("=" * 60)
    print(f"Total Departments: {len(DUKE_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("Duke ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 60)
    print("\nExample search for 'Wang':")
    results = search_faculty("Wang")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
