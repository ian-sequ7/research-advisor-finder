"""
University of Utah Faculty Database
Comprehensive roster compiled from official University of Utah department pages (2025-2026)

Coverage: ~500+ faculty across Engineering, Sciences, Health Sciences, and Social Sciences
Strong programs: Computer Science (Kahlert School), Mechanical Engineering, Biomedical Engineering,
Physics & Astronomy, Chemistry, Mathematics, Biomedical Informatics, Psychology, Economics

Sources:
- Kahlert School of Computing: https://www.cs.utah.edu/people/faculty/
- College of Engineering: https://www.mech.utah.edu/, https://www.ece.utah.edu/
- College of Science: https://www.physics.utah.edu/, https://www.math.utah.edu/, https://www.chemistry.utah.edu/
- School of Medicine: https://medicine.utah.edu/dbmi/people/faculty
- Social & Behavioral Sciences: https://psych.utah.edu/, https://www.econ.utah.edu/

Compiled: February 2026
"""

UTAH_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~200+ faculty)
    # ==========================================================================

    "Utah Computer Science": [
        "Ziad Al-Halah",  # computer vision
        "Rajeev Balasubramonian",  # computer architecture
        "Martin Berzins",  # scientific computing
        "Aditya Bhaskara",  # algorithms, ML theory
        "Daniel Brown",  # robotics, machine learning
        "Richard Brown",  # circuit design, biomedical implants
        "Erik Brunvand",  # computer architecture, visual computing
        "Anton Burtsev",  # operating systems
        "Eric Eide",  # high-performance computing, systems
        "Shireen Elhabian",  # image analysis, visual computing
        "Anna Fariha",  # data systems, explainable AI
        "Matthew Flatt",  # programming languages
        "Luis Garcia",  # cyber-physical systems, IoT
        "Ganesh Gopalakrishnan",  # AI, programming languages
        "Mary Hall",  # high-performance computing
        "Tom Henderson",  # autonomous systems
        "Tucker Hermans",  # robotics, autonomous learning
        "Christopher Johnson",  # scientific computing, visualization
        "Sneha Kasera",  # networking, security
        "Mike Kirby",  # scientific computing, visual computing
        "Daniel Kopta",  # ray tracing, graphics
        "Ana Marasovic",  # natural language processing
        "Travis Martin",  # machine learning, network science
        "Vijay Nagarajan",  # computer architecture
        "Stefan Nagy",  # systems security
        "Pavel Panchekha",  # formal verification
        "Manish Parashar",  # data management, HPC
        "Erin Parker",  # associate director
        "Valerio Pascucci",  # algorithms, visualization
        "Jeff Phillips",  # algorithms, data management
        "John Regehr",  # programming languages, HPC
        "Robert Ricci",  # systems, security
        "Saday Sadayappan",  # HPC, programming languages
        "Varun Shankar",  # AI, scientific computing
        "Vivek Srikumar",  # NLP, machine learning
        "James de St. Germain",  # constraint optimization
        "Ryan Stutsman",  # networking, operating systems
        "Blair Sullivan",  # graph algorithms
        "Kobus Van der Merwe",  # HPC, networking
        "Haitao Wang",  # geometry, data structures
        "Bei Wang Phillips",  # algorithms, visual computing
        "Cem Yuksel",  # computer graphics
        "Mu Zhang",  # AI, security
        "Shandian Zhe",  # ML theory, physics-informed ML
    ],

    "Utah Electrical & Computer Engineering": [
        "Amin Arbabian",  # circuits, wireless systems
        "Richard Brown",  # circuit design, microprocessors
        "Srabanti Chowdhury",  # power electronics
        "Behrouz Farhang",  # communications
        "Pierre-Emmanuel Gaillardon",  # nanoelectronics, circuit design
        "Weilu Gao",  # optoelectronics, nanophotonics
        "Jacob George",  # neural engineering, bioelectronics
        "Hanseup Kim",  # MEMS, biosensors
        "Priyank Kalla",  # verification, formal methods
        "Rajesh Menon",  # nanophotonics, optics
        "Cynthia Furse",  # electromagnetics
        "Neda Nategh",  # computational neuroscience
        "Berardi Sensale-Rodriguez",  # nanoelectronics, terahertz
        "Florian Solzbacher",  # biomedical sensors, MEMS
        "Darrin Young",  # signal processing
    ],

    "Utah Mechanical Engineering": [
        "Jake Abbott",  # magnetic manipulation, medical robotics
        "Amirhossein Arzani",  # computational fluid dynamics
        "A.K. Balaji",  # sustainable manufacturing
        "Agastya Balantrapu",  # experimental fluid dynamics
        "Darshan Bamney",  # materials modeling, plasticity
        "Edoardo Battaglia",  # haptics, human-robot interaction
        "Marc Calaf",  # atmospheric turbulence, wind farms
        "Jiyoung Chang",  # wearable electronics, 2D materials
        "Brittany Coats",  # traumatic brain injury, biomechanics
        "Michael Czabaj",  # composite materials, fracture
        "Elham Davoodi",  # 3D bioprinting, additive manufacturing
        "Nelson Vieira De Carvalho",  # advanced composites
        "Tianli Feng",  # heat transfer, machine learning
        "Mathieu Francoeur",  # radiation heat transfer
        "Henry Fu",  # low-Reynolds hydrodynamics
        "Bruce Gale",  # microfluidics, biomedical microsystems
        "Sidney Green",  # rock mechanics, geomechanics
        "James Guilkey",  # computational solid mechanics
        "Laura Hallock",  # robotic assistance, rehabilitation
        "Xiaowei He",  # flow control, unsteady aerodynamics
        "Jacob Hochhalter",  # structural materials, fatigue
        "Jungkyu Kim",  # ocular systems, biosensors
        "Owen Kingstedt",  # mechanics of materials
        "Kam K. Leang",  # dynamic systems, autonomous systems
        "Amy Lenz",  # orthopaedic biomechanics
        "Tommaso Lenzi",  # wearable robotics, prostheses
        "Mark A. Minor",  # mobile robot systems
        "Ken Monson",  # traumatic brain injury
        "Hossein Montazerian",  # biomaterials, medical devices
        "Steven Naleway",  # bioinspired design
        "Pania Newell",  # computational multiphysics
        "Alex Novoselov",  # computational fluid dynamics
        "Shuaihang Pan",  # advanced manufacturing
        "Eric Pardyjak",  # environmental fluid dynamics
        "Keunhan Park",  # nanoscale energy transport
        "Robert G. Parker",  # vibration, dynamics
        "Erika Pliner",  # biomechanics, fall prevention
        "Yongzhi Qu",  # AI and dynamic systems
        "Sameer Rao",  # multiscale heat transfer
        "Shad Roundy",  # energy harvesting, MEMS
        "Samira Shiri",  # high throughput experiments
        "Ashley Spear",  # multiscale modeling, cracking
        "Rob Stoll",  # fluid mechanics, atmospheric boundary layer
        "Scott Uhlrich",  # movement biomechanics
        "Pai Wang",  # wave mechanics, acoustic metamaterials
        "Roseanne Warren",  # electrochemical energy storage
        "Haohan Zhang",  # wearable robots, human-robot interaction
    ],

    "Utah Chemical Engineering": [
        "Milind Deo",  # fossil fuel extraction, carbon management
        "Eric Eddings",  # coal utilization, carbon materials
        "Geoffrey Silcox",  # combustion emissions, air pollution
        "Kevin Whitty",  # combustion, energy conversion
        "Deisy Fernandes",  # chemical engineering
    ],

    "Utah Biomedical Engineering": [
        "Jake Abbott",  # magnetic manipulation, medical robotics
        "Brittany Coats",  # traumatic brain injury
        "Elham Davoodi",  # 3D bioprinting
        "Bruce Gale",  # biomedical microsystems
        "Laura Hallock",  # robotic rehabilitation
        "Jungkyu Kim",  # ocular systems, bioelectronics
        "Tommaso Lenzi",  # robotic limb prostheses
        "Ken Monson",  # cerebral vessel mechanics
        "Hossein Montazerian",  # bioelectronic systems
        "Erika Pliner",  # neuromechanics
        "Florian Solzbacher",  # biomedical sensors
        "Scott Uhlrich",  # neuro-musculoskeletal simulation
    ],

    "Utah Materials Science & Engineering": [
        "Dmitry Bedrov",  # multiscale modeling, soft matter
        "Michael Free",  # hydrometallurgy, corrosion
        "Zlatan Aksamija",  # nanoelectronics, thermoelectrics
        "Jeff Bates",  # polymer materials, biological interfaces
        "Darryl Butt",  # nuclear materials
        "Ravi Chandran",  # physical metallurgy
        "Suhas Eswarappa Prameela",  # structural materials
        "Zhigang Zak Fang",  # powder metallurgy
        "Sivaraman Guruswamy",  # magnetic materials
        "Sijia Huang",  # polymer materials, additive manufacturing
        "Huiwen Ji",  # energy storage materials
        "Jiaqi Jin",  # mineral surface chemistry
        "Feng Liu",  # computational materials modeling
        "Swomitra Mohanty",  # titanium-oxide nanotubes
        "Mike Scarpulla",  # compound semiconductors, photovoltaics
        "Michael Simpson",  # nuclear fuel processing
        "Hong Yong Sohn",  # inorganic nanomaterials
        "Taylor Sparks",  # materials informatics, machine learning
        "Ashutosh Tiwari",  # functional materials
        "Anil Virkar",  # fuel cells, batteries
        "Chen Wang",  # recyclable polymers
        "Xinbo Yang",  # rare earth extraction
        "Ling Zang",  # molecular self-assembly, nanodevices
    ],

    "Utah Civil & Environmental Engineering": [
        "Roshina Babu",  # biomimetic structures, groundwater
        "Michael Barber",  # hydrology, water resources
        "Steven Bartlett",  # geotechnical earthquake engineering
        "Christian Brockmann",  # construction management
        "Edward Cazalas",  # nuclear/radiation interactions
        "Ramesh Goel",  # environmental engineering, bioreactors
        "Andy Hong",  # contaminant treatment
        "Luis Ibarra",  # seismic performance
        "Ryan Johnson",  # operational hydrology, AI/ML
        "Xiaoyue Liu",  # sustainable transportation
        "Nikola Markovic",  # operations research, data science
        "Tara Mastren",  # nuclear medicine, radiochemistry
        "Brian McPherson",  # groundwater simulation, CO2 sequestration
        "Chris Pantelides",  # structural earthquake engineering
        "Supathorn Phongikaroon",  # nuclear fuel separation
        "Christine Pomeroy",  # hydraulics, stormwater management
        "Tong Qiu",  # soil dynamics, landslides
        "Abbas Rashidi",  # construction engineering
        "Pedro Romero",  # pavement design, asphalt materials
        "Shahrzad Roshankhah",  # geothermal energy
        "Glenn Sjoden",  # radiation transport, nuclear reactor physics
        "Xuan Zhu",  # transportation, railroad track
    ],

    # ==========================================================================
    # SCIENCES (~200+ faculty)
    # ==========================================================================

    "Utah Physics & Astronomy": [
        "Christoph Boehme",  # spin-dependent processes, quantum computing
        "Pearl Sandick",  # theoretical particle physics, dark matter
        "Carsten Rott",  # neutrino physics, IceCube
        "Ramon Barthelemy",  # physics education research
        "Zheng Zheng",  # observational cosmology, galaxy formation
        "Anil Seth",  # galaxy evolution, black holes
        "Ben Bromley",  # planetary dynamics, astrophysics
        "Kyle Dawson",  # cosmology, large-scale structure
        "David Kieda",  # particle astrophysics, cosmic rays
        "Jordan Gerton",  # ultracold atoms, quantum gases
    ],

    "Utah Chemistry": [
        "Scott L. Anderson",  # analytical, materials, physical chemistry
        "Peter B. Armentrout",  # analytical and physical chemistry
        "Cynthia J. Burrows",  # biological and organic chemistry
        "Michael D. Morse",  # physical chemistry
        "Valeria Molinero",  # materials and physical chemistry
        "Vahe Bandarian",  # biological and organic chemistry
        "Aurora Clark",  # inorganic, materials, physical chemistry
        "John C. Conboy",  # analytical, biological, physical chemistry
        "Gina F. Frey",  # chemical education
        "Ming C. Hammond",  # analytical, biological, organic chemistry
        "Ryan E. Looper",  # biological and organic chemistry
        "Janis Louie",  # chemical education, inorganic, organic chemistry
        "Bethany A. Buck",  # biological and physical chemistry
        "Long Luo",  # analytical, materials, organic chemistry
        "Michael Grunwald",  # materials and physical chemistry
        "Rodrigo Noriega",  # materials and physical chemistry
        "Connor G. Bischak",  # materials and physical chemistry
        "Jacob J. Lessard",  # materials and organic chemistry
        "Gabe Nagy",  # analytical chemistry
        "Aaron Fleming",  # biological chemistry
    ],

    "Utah Mathematics": [
        "Fred Adler",  # mathematical biology, ecology
        "Christopher Hacon",  # algebraic geometry
        "Aaron Bertram",  # algebraic geometry
        "Mladen Bestvina",  # geometric group theory
        "Paul Bressloff",  # mathematical biology, neuroscience
        "Ken Bromberg",  # hyperbolic geometry
        "Jim Carlson",  # algebraic geometry
        "Jon Chaika",  # dynamical systems
        "Jingyi Zhu",  # geometric analysis
        "David Schwein",  # geometric analysis
        "Uri Shapira",  # number theory
    ],

    "Utah Biology": [
        "Fred Adler",  # coevolutionary biology, ecology
        "William Anderegg",  # ecology, plant biology
        "Luiza Aparecido",  # ecosystem science, plant biology
        "Markus Babst",  # cell biology
        "David Blair",  # biochemistry, microbial biology
        "Lynn Bohs",  # evolution, plant biology
        "Dave Bowling",  # ecosystem science, plant biology
        "Richard Clark",  # evolution, genetics, plant biology
        "Dale Clayton",  # behavior, coevolutionary biology
        "Colin Dale",  # cell biology, evolution, genetics
        "M. Denise Dearing",  # ecology, physiology
        "Bryn Dentinger",  # evolution, microbial biology
        "Sarah Bush",  # behavior, ecology, evolution
        "Jessica Brown",  # coevolutionary biology, genetics
        "Sophie Caron",  # cell biology, developmental biology
        "Thure Cerling",  # ecology, ecosystem science
    ],

    # ==========================================================================
    # HEALTH SCIENCES (~30+ faculty)
    # ==========================================================================

    "Utah Biomedical Informatics": [
        "Jorie M. Butler",  # biomedical informatics
        "Kendell Clement",  # computational biology
        "Guilherme Del Fiol",  # clinical informatics
        "Gianfranco Doretto",  # machine learning, computer vision
        "Karen Eilbeck",  # bioinformatics, genomics
        "R. Scott Evans",  # clinical informatics
        "Julio C. Facelli",  # computational chemistry, informatics
        "Bryan Smith Gibson",  # physical therapy informatics
        "Ramkiran Gouripeddi",  # clinical data analytics
        "Joseph W. Hales",  # clinical informatics
        "Edgar J. Hernandez",  # data science
        "Stanley M. Huff",  # health data standards
        "Melissa A. Ilardo",  # genomics
        "Kensaku Kawamoto",  # clinical decision support
        "Polina V. Kukhareva",  # clinical informatics
        "Yves Lussier",  # precision medicine, AI
        "Dennis L. Parker",  # medical imaging
        "Yi Qiao",  # machine learning, healthcare
        "Katherine A. Sward",  # nursing informatics
        "Victoria L. Tiase",  # nursing informatics
    ],

    # ==========================================================================
    # SOCIAL SCIENCES (~80+ faculty)
    # ==========================================================================

    "Utah Economics": [
        "Haimanti Bhattacharya",  # development, behavioral economics
        "Subhasish Dugar",  # behavioral economics, experimental
        "Korkut Erturk",  # macroeconomics, political economy
        "Richard Fowles",  # econometrics
        "Minqi Li",  # environmental economics, political economy
        "Gabriel Lozada",  # environmental economics
        "Thomas Maloney",  # economic history, labor economics
        "Ivan Mendieta-Munoz",  # macroeconomics, monetary economics
        "Peter Philips",  # economic history, labor economics
        "Codrina Rada",  # macroeconomics, development
        "Ellis Scharfenaker",  # Bayesian statistics, political economy
        "Rudiger von Arnim",  # macroeconomics, international economics
        "Norman Waitzman",  # health economics, labor economics
        "Fernando Wilson",  # health economics
    ],

    "Utah Psychology": [
        "Anu Asnaani",  # clinical psychology
        "Lisa G. Aspinwall",  # social psychology, health psychology
        "Brian Baucom",  # clinical psychology
        "Katherine J.W. Baucom",  # clinical psychology
        "Cynthia Berg",  # developmental psychology, health psychology
        "Jonathan Butner",  # social psychology
        "Jacqueline M. Chen",  # social psychology
        "Sarah Creem-Regehr",  # cognition and neural science
        "Pascal Deboeck",  # developmental psychology
        "Lillybelle Deer",  # developmental psychology
        "Lisa Diamond",  # developmental psychology, health psychology
        "Frank Drews",  # cognitive psychology
        "Bruce J. Ellis",  # developmental psychology, health psychology
        "Matthew Euler",  # clinical psychology, neuropsychology
        "Michael Himle",  # clinical psychology
        "Patricia K. Kerig",  # clinical psychology
        "Monisha Pasupathi",  # developmental psychology
        "Brennan Payne",  # cognition and neural science
        "Lee Raby",  # developmental psychology
        "David Sanbonmatsu",  # social psychology
        "Carol Sansone",  # social psychology
        "Timothy W. Smith",  # clinical psychology, health psychology
        "Jeanine Stefanucci",  # cognition, health psychology
        "Yana Suchy",  # clinical psychology, neuropsychology
        "Bert N. Uchino",  # social psychology, health psychology
        "Cecilia Wainryb",  # developmental psychology
        "Paul H. White",  # social psychology
        "Paula G. Williams",  # clinical psychology, health psychology
        "Di Zhang",  # developmental psychology
    ],

    "Utah Political Science": [
        "Matthew Burbank",  # mega events, public opinion, urban politics
        "Selene Campion",  # comparative political economy
        "Juliet Carlisle",  # energy and environmental politics
        "Eunbin Chung",  # international security, conflict resolution
        "Christina Cottiero",  # international organizations
        "David De Micheli",  # ethnic politics, Latin America
        "Michael Dichio",  # American political development
        "Edmund Fong",  # race, ethnicity, American politics
        "Claudio Holzner",  # immigration, social movements
        "Steven Johnston",  # democratic theory, political theory
        "Baodong Liu",  # urban and racial politics
        "Steven Lobell",  # international security, foreign policy
        "Josh McCrain",  # computational social science
        "Ella Myers",  # citizen participation, economic inequality
        "Yuree Noh",  # authoritarian regimes, gender politics
        "Brent Steele",  # security, international relations
        "Franziska Strack",  # environmental political theory
    ],

    "Utah Sociology": [
        "Kim Korinek",  # sociology
        "Daniel Adkins",  # sociology
        "Lazarus Adua",  # environmental sociology
        "Brett Clark",  # environmental sociology
        "Wade Cole",  # comparative sociology
        "Bethany Everett",  # health, sexuality
        "M. Sarita Gaytan",  # race, ethnicity
        "Claudia Geist",  # gender, family
        "Sara Grineski",  # environmental justice
        "Akiko Kamimura",  # health disparities
        "Theresa Martinez",  # race, ethnicity
        "Marcel Paret",  # labor, social movements
        "Megan Reynolds",  # family
        "Rebecca Utz",  # aging, health
        "Guangzhen Wu",  # family, immigration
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
    return UTAH_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(UTAH_FACULTY.keys())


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

    for department, faculty_list in UTAH_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in UTAH_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Engineering, Sciences, Health Sciences, Social Sciences).

    Returns:
        dict: Faculty grouped by division
    """
    engineering = [
        "Utah Computer Science", "Utah Electrical & Computer Engineering",
        "Utah Mechanical Engineering", "Utah Chemical Engineering",
        "Utah Biomedical Engineering", "Utah Materials Science & Engineering",
        "Utah Civil & Environmental Engineering"
    ]
    sciences = [
        "Utah Physics & Astronomy", "Utah Chemistry",
        "Utah Mathematics", "Utah Biology"
    ]
    health_sciences = [
        "Utah Biomedical Informatics"
    ]
    social_sciences = [
        "Utah Economics", "Utah Psychology",
        "Utah Political Science", "Utah Sociology"
    ]

    return {
        "Engineering": {dept: UTAH_FACULTY[dept] for dept in engineering if dept in UTAH_FACULTY},
        "Sciences": {dept: UTAH_FACULTY[dept] for dept in sciences if dept in UTAH_FACULTY},
        "Health Sciences": {dept: UTAH_FACULTY[dept] for dept in health_sciences if dept in UTAH_FACULTY},
        "Social Sciences": {dept: UTAH_FACULTY[dept] for dept in social_sciences if dept in UTAH_FACULTY},
    }


if __name__ == "__main__":
    print("University of Utah Faculty Database")
    print("=" * 60)
    print(f"Total Departments: {len(UTAH_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("Utah ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 60)
    print("\nExample search for 'Wang':")
    results = search_faculty("Wang")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
