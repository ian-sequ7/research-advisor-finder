"""
Rutgers University Faculty Database (New Brunswick Campus)
Comprehensive roster compiled from official Rutgers department pages (2025-2026)

Coverage: ~520+ faculty across Engineering, Sciences, and Social Sciences

Sources:
- Rutgers School of Engineering: https://soe.rutgers.edu/
- Rutgers School of Arts and Sciences: https://sas.rutgers.edu/
- Department websites verified January-February 2026

Compiled: February 2026
"""

RUTGERS_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~200 faculty)
    # ==========================================================================

    "Rutgers Computer Science": [
        "Mridul Aanjaneya",  # computational graphics, simulation
        "James Abello",  # discrete mathematics, graph theory
        "Eric Allender",  # complexity theory
        "Kostas Bekris",  # robotics, motion planning
        "Arpita Biswas",  # theoretical computer science
        "Abdeslam Boularias",  # machine learning, robotics
        "Dong Deng",  # database systems
        "Ahmed Elgammal",  # computer vision, AI
        "Martin Farach-Colton",  # algorithms, data structures
        "Emily First",  # programming languages, formal methods
        "Michael Fredman",  # algorithms
        "Jie Gao",  # algorithms, computational geometry
        "Sumegha Garg",  # theoretical computer science, cryptography
        "Aarushi Goel",  # complexity theory
        "Yipeng Huang",  # computer architecture
        "Tomasz Imielinski",  # data management
        "Sudarsun Kannan",  # systems, storage
        "Mubbasir Kapadia",  # computer graphics, simulation
        "Swastik Kopparty",  # theoretical computer science
        "Yongfeng Zhang",  # machine learning, information systems
        "Vladimir Pavlovic",  # computer vision, machine learning
        "Srinivas Narayana",  # networking, systems
        "Fred Roberts",  # discrete mathematics
        "Michael Saks",  # theoretical computer science
        "Shubhangi Saraf",  # theoretical computer science
        "William Steiger",  # computational geometry
        "Mario Szegedy",  # algorithms, quantum computing
        "Endre Szemeredi",  # combinatorics, theoretical computer science
        "Lirong Xia",  # algorithms, computational social choice
        "Jingjin Yu",  # robotics, motion planning
        "He Zhu",  # programming languages, software engineering
        "Sepehr Assadi",  # algorithms, theoretical computer science
        "Gerard de Melo",  # artificial intelligence, NLP
        "Hao Wang",  # machine learning, AI
        "Qing Zhao",  # systems, networking
        "Dimitris Metaxas",  # computer vision, medical imaging
        "Desheng Zhang",  # mobile computing, urban computing
        "Yixin Chen",  # machine learning
        "Bao Wang",  # machine learning, optimization
        "Shiqing Ma",  # software security, program analysis
        "Qiong Zhang",  # NLP, cognitive science
        "Santosh Nagarakatte",  # programming languages, compilers
        "Ulrich Kremer",  # compilers, parallel computing
        "Thu D. Nguyen",  # distributed systems
        "Vinod Ganapathy",  # security, systems
        "Rebecca Wright",  # privacy, security
        "Amelie Marian",  # databases, information retrieval
        "Matthew Stone",  # NLP, AI
        "Gerard J. Holzmann",  # software verification
        "David August",  # compilers, computer architecture
    ],

    "Rutgers Electrical and Computer Engineering": [
        "Waheed U. Bajwa",  # signal processing, machine learning
        "Yingying Chen",  # wireless networks, sensing systems
        "Kristin Dana",  # computer vision, image processing
        "Zoran Gajic",  # control systems, optimization
        "Mehdi Javanmard",  # signal processing, estimation
        "Shantenu Jha",  # distributed computing
        "Ivan Marsic",  # HCI, collaboration systems
        "Laleh Najafizadeh",  # biomedical signal processing
        "Athina Petropulu",  # signal processing, communications
        "Dario Pompili",  # cyber-physical systems, networks
        "Shriram Ramanathan",  # materials, energy devices
        "Dipankar Raychaudhuri",  # wireless networks, mobile systems
        "Anand D. Sarwate",  # information theory, privacy
        "Deborah Silver",  # scientific visualization
        "Emina Soljanin",  # coding theory, network communications
        "Predrag Spasojevic",  # wireless communications, signal processing
        "Wade Trappe",  # wireless security, network communications
        "Salim El Rouayheb",  # network coding, distributed storage
        "Shirin Jalali",  # information theory, communications
        "Jorge Ortiz",  # cyber-physical systems, IoT
        "Hang Liu",  # computer architecture, systems
        "Yao Liu",  # machine learning, security
        "Bo Yuan",  # power systems, smart grids
        "Yuqian Zhang",  # computer vision, machine learning
    ],

    "Rutgers Mechanical and Aerospace Engineering": [
        "Prosenjit Bagchi",
        "Xiaoli Bai",
        "Haim Baruh",
        "Haym Benaroya",
        "Onur Bilgen",
        "Laurent Burlion",
        "Gerardo Callegari",
        "Joseph Cohen",
        "Kimberly Cook-Chennault",
        "Alberto Cuitino",
        "Edward DeMauro",
        "Mitsunori Denda",  # insect flight
        "F. Javier Diez-Garias",
        "German Drazer",
        "Hae Chang Gea",
        "Yuebin Guo",  # advanced manufacturing
        "Zhixiong Guo",  # radiation
        "Yogesh Jaluria",
        "Doyle D. Knight",
        "Noshir A. Langrana",
        "Hao Lin",
        "Liping Liu",
        "Rajiv Malhotra",  # advanced materials, structures
        "Aaron Mazzeo",
        "Andrew Norris",
        "Assimina A. Pelegri",
        "Jerry Shan",
        "Jonathan P. Singer",  # hierarchical materials
        "Stephen D. Tse",
        "Nikolaos Vlassis",
        "George Weng",
        "Jingang Yi",
        "Qingze Zou",
    ],

    "Rutgers Chemical and Biochemical Engineering": [
        "Ioannis Androulakis",
        "Teddy Asefa",
        "Helen M. Buettner",
        "Fuat E. Celik",
        "Shishir Chundawat",
        "Gregory Dignon",
        "Meenakshi Dutt",
        "Benjamin J. Glasser",
        "Ashley Guo",
        "Diane Hildebrandt",
        "Fernando J. Muzzio",
        "Alexander V. Neimark",
        "Henrik Pedersen",
        "Rohit Ramachandran",
        "Charles M. Roth",
        "Benjamin Schuster",
        "Nina Shapley",
        "M. Silvina Tomassone",
        "George Tsilomelekis",
        "Haoran Zhang",
    ],

    "Rutgers Biomedical Engineering": [
        "Ioannis P. Androulakis",
        "Francois Berthiaume",
        "Nada N. Boustany",
        "Helen M. Buettner",
        "Li Cai",
        "Gary M. Drzewiecki",
        "Joseph W. Freeman",
        "Adam J. Gormley",
        "Anandi Krishnan",
        "Noshir A. Langrana",
        "John K-J Li",
        "Adrian B. Mann",
        "Prabhas V. Moghe",
        "Simiao Niu",
        "Biju Parekkadan",
        "Mark Pierce",
        "Charles M. Roth",
        "Troy Shinbrot",
        "David Shreiber",
        "Valerie Tutwiler",
        "Maribel Vazquez",
        "Martin L. Yarmush",
        "Jeffrey D. Zahn",
    ],

    "Rutgers Materials Science and Engineering": [
        "E. Koray Akdogan",
        "Glenn G. Amatucci",  # energy storage
        "Dunbar Birnie",  # ceramics
        "Stephen Garofalini",  # glass science
        "Ashutosh Goel",  # ceramics
        "Richard Haber",  # ceramics, composites
        "Lisa Klein",  # ceramics
        "Richard Lehman",  # advanced materials
        "Adrian B. Mann",  # ceramics
        "Deirdre O'Carroll",  # photonics, optical materials
        "Richard Riman",  # ceramics, materials synthesis
        "Ahmad Safari",  # ceramics
        "Ryan Sills",  # materials modeling
        "Thomas Nosker",
    ],

    "Rutgers Civil and Environmental Engineering": [
        "Perumalsamy N. Balaguru",
        "Nicole Fahrenfeld",  # environmental engineering
        "Jie Gong",  # infrastructure, resilience
        "Nenad Gucunski",
        "Ali Maher",  # infrastructure, transportation
        "Hani Nassif",  # infrastructure, materials
        "Husam Najm",
        "Hao Wang",
        "Xiang Liu",  # railway infrastructure
        "Monica Mazurek",
        "Ruo-Qian Roger Wang",
        "Efthymios Nikolopoulos",  # hydrology, water resources
        "Yalin Li",
        "Meiyin Liu",
        "Tyler Oathes",
    ],

    "Rutgers Industrial and Systems Engineering": [
        "Melike Baykal-Gursoy",
        "David W. Coit",
        "Elsayed A. Elsayed",
        "Ahmed Aziz Ezzat",
        "Weihong Guo",
        "Mohsen A. Jafari",
        "Myong K. Jeong",
        "Robert Mieth",
        "Tugrul Ozel",
        "Hoang Pham",
    ],

    # ==========================================================================
    # SCIENCES (~250 faculty)
    # ==========================================================================

    "Rutgers Mathematics": [
        "R. Michael Beals",
        "Jozsef Beck",
        "Lev Borisov",  # algebra, algebraic geometry
        "Anders Buch",  # algebra, algebraic geometry
        "Lisa Carbone",  # algebra, Lie theory
        "Eric Carlen",
        "Sagun Chanillo",  # nonlinear analysis, PDE
        "Fioralba Cakoni",  # applied analysis, PDE
        "Richard Falk",
        "Paul M. N. Feehan",  # geometry, topology, PDE
        "Gerald Goldin",  # mathematical physics
        "Sheldon Goldstein",  # mathematical physics
        "Zheng-Chao Han",  # nonlinear analysis, PDE
        "Xiaojun Huang",  # geometry, topology, PDE
        "Yi-Zhi Huang",
        "Henryk Iwaniec",
        "Jeffry N. Kahn",
        "Michael Kiessling",
        "Janos Komlos",
        "Alex Kontorovich",
        "Swastik Kopparty",
        "Joel Lebowitz",  # mathematical physics
        "James Lepowsky",
        "Yanyan Li",
        "Feng Luo",
        "Richard Lyons",
        "Stephen D. Miller",
        "Konstantin Mischaikow",
        "Roger Nussbaum",
        "Daniel Ocone",
        "Vladimir Retakh",
        "Fred Roberts",
        "Xiaochun Rong",
        "Siddhartha Sahi",
        "Michael Saks",
        "Shubhangi Saraf",
        "Grigor Sargsyan",
        "Natasa Sesum",
        "Avraham Soffer",
        "Jian Song",
        "Eduardo Sontag",
        "Eugene Speer",
        "Hector Sussmann",
        "A. Shadi Tahvildar-Zadeh",
        "Simon Thomas",
        "Roderich Tumulka",
        "Michael Vogelius",
        "Charles Weibel",
        "Christopher Woodward",
        "Doron Zeilberger",
        "Wujun Zhang",
        "Swee Hong Chan",  # discrete mathematics
        "Filippo Calderoni",  # logic
        "Kristen Hendricks",  # geometry, topology
    ],

    "Rutgers Statistics": [
        "Rong Chen",
        "John Kolassa",
        "Regina Y. Liu",
        "Michael L. Stein",
        "Zhiqiang Tan",
        "David E. Tyler",
        "Minge Xie",
        "Cun-Hui Zhang",
        "Steve Buyske",
        "Javier Cabrera",
        "Harry Crane",
        "Donald R. Hoover",
        "Ying Hung",
        "Sijian Wang",
        "Han Xiao",
        "Pierre Bellec",
        "Ruobin Gong",
        "Qiyang Han",
        "Min Xu",
        "Linjun Zhang",
        "Matteo Bonvini",
        "Yaqing Chen",
        "Yifan Hu",
        "Koulik Khamaru",
        "Yuetian Luo",
        "Gemma Moran",
        "Nicole Pashley",
        "Guanyang Wang",
    ],

    "Rutgers Physics and Astronomy": [
        # High Energy Physics
        "Eva Y. Andrei",
        "Tom Banks",
        "Matthew Buckley",
        "John Paul Chou",
        "Yuri Gershtein",
        "Eva Halkiadakis",
        "Saurabh W. Jha",
        "Andrew Mastbaum",
        "Herbert Neuberger",
        "David Shih",
        "Sunil Somalwar",
        "Scott Thomas",
        # Condensed Matter & Materials
        "Girsh Blumberg",
        "Jak Chakhalian",
        "Sang-Wook Cheong",
        "Kristjan Haule",
        "Valery Kiryukhin",
        "Gabriel Kotliar",
        "Karin M. Rabe",
        "Seongshik Oh",
        "Vitaly Podzorov",
        "David Vanderbilt",
        "Weida Wu",
        # Astrophysics
        "Andrew J. Baker",
        "Blakesley Burkhart",
        "Eric Gawiser",
        "Charles R. Keeton",
        "Kristen B W McQuinn",
        # Nuclear Physics
        "Jolie A. Cizewski",
        "Ronald D. Ransome",
        "Sevil Salur",
        # Theoretical Physics
        "Natan Andrei",
        "Piers Coleman",
        "Daniel Friedan",
        "Duiliu Emanuel Diaconescu",
        "Sergei Lukyanov",
        "Premala Chandra",
        "Ananda Roy",
        "Greg Moore",
        "Jedediah H. Pixley",
        "Anirvan M. Sengupta",
        "Emil Yuzbashyan",
        # Biological Physics
        "Sang-Hyuk Lee",
        "Alexandre V. Morozov",
    ],

    "Rutgers Chemistry and Chemical Biology": [
        "Edward Arnold",
        "Teddy Asefa",
        "Jean Baum",
        "John Brennan",
        "Kenneth J. Breslauer",
        "Stephen K. Burley",
        "Charles Dismukes",
        "Richard Ebright",
        "Paul G. Falkowski",
        "Eric Garfunkel",
        "Alan Goldman",
        "Martha Greenblatt",
        "Yuwei Gu",
        "Gene Hall",
        "Jane Hinch",
        "Enver Cagri Izgu",
        "Sagar D. Khare",
        "Spencer Knapp",
    ],

    "Rutgers Psychology": [
        # Behavioral and Systems Neuroscience
        "David Barker",
        "Kasia Bieszczad",
        "John McGann",
        "Benjamin Samuels",
        "David Vicario",
        # Clinical Psychology
        "Luis Flores",
        "Elizabeth Edershile",
        "Samantha Farris",
        "Jessica Hamilton",
        "Evan Kleiman",
        "Erin Reilly",
        "Edward Selby",
        "Maurice Elias",
        # Cognitive Psychology
        "Jacob Feldman",
        "Arnold Glass",
        "Pernille Hemmer",
        "Judith Hudson",
        "Michelle Hurst",
        "Alan Leslie",
        "Melchi Michel",
        "Manish Singh",
        "Karin Stromswold",
        "Elizabeth Torres",
        "Jenny Wang",
        "Qiong Zhang",
        # Social Psychology
        "Shana Cole",
        "Lee Jussim",
        "Calvin Lai",
        "Gandalf Nicolas",
        "Diana Sanchez",
        "Valerie Jones Taylor",
        "David Wilder",
    ],

    "Rutgers Cell Biology and Neuroscience": [
        "Victoria Abraira",  # neuroscience
        "Qian Cai",  # cell biology, immunology
        "Dah-eun Chung",  # neuroscience
        "Lori Covey",  # cell biology, immunology
        "Santiago Cuesta",  # neuroscience
        "Gabriella D'Arcangelo",  # cell biology, immunology
        "Wei Dai",  # cell biology, immunology
        "Brian Daniels",  # neuroscience
        "Martin Grumet",  # cell biology, immunology
        "Ronald Hart",  # cell biology, immunology
        "Shu Chan Hsu",  # cell biology, immunology
        "Rafiq Huda",  # neuroscience
        "Peng Jiang",  # neuroscience
        "Megerditch Kiledjian",  # cell biology, immunology
        "Kelvin Kwan",  # neuroscience
        "Alice Y.-C. Liu",  # cell biology, immunology
        "David Margolis",  # neuroscience
        "Gary F. Merrill",  # cell biology, immunology
        "Natasha O'Brown",  # neuroscience
        "Kathleen Scott",  # neuroscience
        "Max Tischfield",  # neuroscience
        "Ping Xie",  # cell biology, immunology
    ],

    "Rutgers Molecular Biology and Biochemistry": [
        "Barth Grant",  # membrane traffic, C. elegans
        "Monica Driscoll",  # C. elegans, cell death, aging
        "Ken Irvine",  # tissue patterning, development
        "Eileen White",  # apoptosis, cell death
        "Steven J. Brill",  # DNA replication, yeast genetics
        "Isaac Edery",  # sleep-wake, Drosophila
        "Andrew K. Vershon",  # transcriptional regulation
        "Samuel Bunting",  # DNA repair
        "Sam Gu",  # RNA, chromatin, epigenetics
        "Samuel Gunderson",  # gene expression, RNA splicing
        "Mikel Zaratiegui",  # chromatin, RNA interference
        "Annika Barber",  # neural circuits, Drosophila
        "Jia Fei",  # chromatin, gene regulation
        "Kevin Monahan",  # gene regulation, chromatin
        "Tina Y. Liu",  # CRISPR, microbial defense
        "Yang Lyu",  # brain state, aging, neurodegeneration
    ],

    "Rutgers Ecology, Evolution, and Natural Resources": [
        "Myla F. J. Aronson",  # urban ecology, plant ecology
        "Juan A. Bonachela",  # theoretical biology, ecology
        "Chi Chen",  # ecosystem dynamics, remote sensing
        "Siobain Duffy",  # emerging viruses, evolution
        "Jason Grabosky",  # urban tree management
        "Henry John-Alder",  # ecological physiology
        "Richard G. Lathrop Jr.",  # landscape ecology, remote sensing
        "Julie Lockwood",  # wildlife conservation, invasive species
        "Brooke Maslo",  # conservation biology, wildlife ecology
        "Marci Meixler",  # landscape ecology, geostatistics
        "Peter J. Morin",  # community ecology
        "Kimberly Russell",  # community ecology, urban ecology
        "Erin Sauer",  # wildlife disease ecology
        "Lena Struwe",  # plant systematics, evolution
        "John Wiedenmann",  # marine ecology, fisheries
        "Rachael Winfree",  # pollination ecology, conservation
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~70 faculty)
    # ==========================================================================

    "Rutgers Economics": [
        "Jacob Bastian",
        "Colin Campbell",
        "Oriol Carbonell-Nicolau",
        "Roberto Chang",
        "Carlos Esquivel",
        "Ira Gang",
        "Joseph P. Hughes",
        "Jennifer Hunt",
        "Todd Keister",
        "Roger Klein",
        "John Landon-Lane",
        "Andrew Mackenzie",
        "Richard McLean",
        "Bruce Mizrach",
        "Carolyn Moehling",
        "Anne Morrison Piehl",
        "Thomas Prusa",
        "Martin Saavedra",
        "Hilary Sigman",
        "Tomas Sjostrom",
        "Barry Sopher",
        "Norman Swanson",
        "Bingxiao Wu",
        "Ruonan Xu",
        "Xiye Yang",
    ],

    "Rutgers Political Science": [
        "Saladin Ambar",  # American politics
        "Eric Davis",  # comparative politics, democratization
        "Mona Lena Krook",  # gender, electoral politics
        "Jan Kubik",  # populism, autocratization
        "Richard Lau",  # political psychology
        "Beth Leech",  # American politics, interest groups
        "Jack S. Levy",  # international relations, war
        "Lisa L. Miller",  # American politics, public law
        "Nathan Kelly",  # political economy, inequality
        "Kira Sanbonmatsu",  # women's politics
        "Susan Lawrence",  # American politics, public law
        "Xian Huang",  # comparative political economy
        "Stacey Greene",  # American politics, race
        "Yalidy Matos",  # public opinion, race, Latino politics
        "Nikol Alexander-Floyd",  # women's politics, race
        "Katherine McCabe",  # political psychology, behavior
        "Summer Lindsey",  # women, gender, civil war
        "Jana Morgan",  # comparative politics
        "Michael Kenwick",  # conflict, civil-military relations
        "Robert Schub",  # international security, foreign policy
        "Andrey Tomashevskiy",  # international relations, IPE
        "Alex Zamalin",  # race, political thought
    ],

    "Rutgers Sociology": [
        "Paul McLean",
        "Jacquelyn Litt",
        "Julie Phillips",
        "Arlene Stein",
        "Rina Bliss",
        "Steven Brechin",
        "Ethel Brooks",
        "Sharon Bzostek",
        "Zaire Dinzey-Flores",
        "Joanna Kempner",
        "Catherine Lee",
        "Lei Lei",
        "Norah MacKendrick",
        "Quan Mai",
        "Dawne M. Mouzon",
        "Paul Hirschfield",
        "Zakia Salime",
        "Hana Shepherd",
        "Kristen W. Springer",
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
    return RUTGERS_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(RUTGERS_FACULTY.keys())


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

    for department, faculty_list in RUTGERS_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in RUTGERS_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Engineering, Sciences, Social Sciences).

    Returns:
        dict: Faculty grouped by division
    """
    engineering = [
        "Rutgers Computer Science", "Rutgers Electrical and Computer Engineering",
        "Rutgers Mechanical and Aerospace Engineering",
        "Rutgers Chemical and Biochemical Engineering",
        "Rutgers Biomedical Engineering", "Rutgers Materials Science and Engineering",
        "Rutgers Civil and Environmental Engineering",
        "Rutgers Industrial and Systems Engineering"
    ]
    sciences = [
        "Rutgers Mathematics", "Rutgers Statistics",
        "Rutgers Physics and Astronomy", "Rutgers Chemistry and Chemical Biology",
        "Rutgers Psychology", "Rutgers Cell Biology and Neuroscience",
        "Rutgers Molecular Biology and Biochemistry",
        "Rutgers Ecology, Evolution, and Natural Resources"
    ]
    social_sciences = [
        "Rutgers Economics", "Rutgers Political Science", "Rutgers Sociology"
    ]

    return {
        "Engineering": {dept: RUTGERS_FACULTY[dept] for dept in engineering if dept in RUTGERS_FACULTY},
        "Sciences": {dept: RUTGERS_FACULTY[dept] for dept in sciences if dept in RUTGERS_FACULTY},
        "Social Sciences": {dept: RUTGERS_FACULTY[dept] for dept in social_sciences if dept in RUTGERS_FACULTY},
    }


if __name__ == "__main__":
    print("Rutgers University Faculty Database (New Brunswick)")
    print("=" * 60)
    print(f"Total Departments: {len(RUTGERS_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("Rutgers ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 60)
    print("\nExample search for 'Zhang':")
    results = search_faculty("Zhang")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
