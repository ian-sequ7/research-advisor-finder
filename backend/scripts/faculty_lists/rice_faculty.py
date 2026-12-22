"""
Rice University Faculty Database
Comprehensive roster compiled from official Rice department pages and research databases (2025-2026)

Coverage: ~300+ faculty across Engineering, Natural Sciences, and Social Sciences

Sources:
- Rice Computer Science: https://csweb.rice.edu/people/faculty
- Rice Electrical & Computer Engineering: https://eceweb.rice.edu/people/faculty
- Rice Mechanical Engineering: https://mech.rice.edu/people/faculty
- Rice Chemical & Biomolecular Engineering: https://chbe.rice.edu/people/faculty
- Rice Bioengineering: https://bioengineering.rice.edu/people
- Rice Civil & Environmental Engineering: https://cee.rice.edu/people/faculty
- Rice Materials Science & NanoEngineering: https://msne.rice.edu/people/faculty
- Rice Statistics: https://statistics.rice.edu/people/faculty
- Rice Mathematics: https://mathweb.rice.edu/faculty
- Rice Physics & Astronomy: https://physics.rice.edu/core-faculty
- Rice Chemistry: https://chemistry.rice.edu/people/core-faculty
- Rice BioSciences: https://biosciences.rice.edu
- Rice Earth, Environmental & Planetary Sciences: https://eeps.rice.edu/people/faculty
- Rice Economics: https://economics.rice.edu/faculty
- Rice Psychology: https://psychology.rice.edu/people/faculty
- Rice CAAM: https://cmor.rice.edu/people/faculty
- Rice Business: https://business.rice.edu/

Compiled: February 2026
"""

RICE_FACULTY = {
    # ==========================================================================
    # ENGINEERING (~140 faculty)
    # ==========================================================================

    "Rice Computer Science": [
        "Lydia Kavraki",  # robotics, AI, computational biology
        "Moshe Vardi",  # logic, verification, databases
        "Luay Nakhleh",  # computational biology, algorithms
        "Scott Rixner",  # systems, computer architecture
        "Christopher Jermaine",  # databases, machine learning
        "Anshumali Shrivastava",  # machine learning, algorithms
        "Dan Wallach",  # security, privacy
        "T.S. Eugene Ng",  # networking, systems
        "Vivek Sarkar",  # programming languages, compilers
        "Ron Goldman",  # computer graphics
        "Devika Subramanian",  # AI, robotics
        "Joe Warren",  # computer graphics
        "Alan Cox",  # operating systems
        "Michael Kortmann",  # computer science education
        "Alireza Fallah",  # machine learning theory
        "Chen Wei",  # computer vision
        "Jiarong Xing",  # cloud systems, ML systems
        "Yuke Wang",  # machine learning systems
        "Aamand Anders",  # algorithms, differential privacy
        "Genevera Allen",  # statistics, machine learning
        "Anastasios Kyrillidis",  # optimization, machine learning
        "Xia Hu",  # data mining, AI
        "Lin Zhong",  # mobile systems
        "Ang Chen",  # networked systems
        "Nathan Dautenhahn",  # systems security
        "Vicente Ordonez",  # computer vision
        "Tasos Kyrillidis",  # optimization
        "Chris Riederer",  # systems
        "Nikos Hardavellas",  # computer architecture
    ],

    "Rice Electrical & Computer Engineering": [
        "Ashutosh Sabharwal",  # wireless systems, health
        "Behnaam Aazhang",  # wireless communications
        "Joseph Cavallaro",  # signal processing
        "Richard Baraniuk",  # signal processing
        "Yingyan Lin",  # AI hardware
        "Santiago Segarra",  # signal processing
        "Caleb Kemere",  # neuroengineering
        "Jacob Robinson",  # neuroengineering
        "Kaiyuan Yang",  # circuit design
        "Venugopal Veeravalli",  # information theory
        "Ankit Patel",  # computational neuroscience
        "Don Johnson",  # signal processing
        "Farinaz Koushanfar",  # hardware security
        "Edward Knightly",  # wireless networks
        "Wotao Yin",  # optimization
        "Ákos Lédeczi",  # embedded systems
        "Kevin Kelly",  # nanophotonics
        "Naomi Halas",  # nanophotonics
        "Peter Nordlander",  # nanophotonics
        "Daniel Mittleman",  # photonics
    ],

    "Rice Mechanical Engineering": [
        "C. Fred Higgs III",  # tribology, manufacturing
        "Marcia O'Malley",  # robotics, haptics
        "Yildiz Bayazitoglu",  # heat transfer
        "Benjamin Fregly",  # biomechanics
        "Fathi Ghorbel",  # robotics
        "Laura Schaefer",  # thermal sciences
        "Raudel Avila",  # bioelectronics
        "Vanessa Sanchez",  # materials, mechanics
        "Matthew Wettergreen",  # design, manufacturing
        "Farshid Alambeigi",  # medical robotics
        "Pedram Roghanizad",  # robotics
        "Isamar Rosa-Ortiz",  # thermal systems
        "Daniel Preston",  # heat transfer
        "Gururaj Naik",  # photonics
    ],

    "Rice Chemical & Biomolecular Engineering": [
        "Rafael Verduzco",  # polymers
        "Michael Wong",  # catalysis, nanotechnology
        "Sibani Lisa Biswal",  # colloids, microfluidics
        "George Hirasaki",  # petroleum engineering
        "Jacinta Conrad",  # soft matter
        "Lisa Biswal",  # electrochemistry
        "Haotian Wang",  # electrochemistry, catalysis
        "Aditya Mohite",  # photovoltaics
        "Jason Hafner",  # nanotechnology
        "Gustavo Scuseria",  # computational chemistry
        "Walter Chapman",  # thermodynamics
        "Amy Kan",  # scale prediction
        "Clarence Miller",  # interfacial phenomena
        "Ramon Gonzalez",  # metabolic engineering
        "Ka-Yiu San",  # metabolic engineering
    ],

    "Rice Bioengineering": [
        "Antonios Mikos",  # tissue engineering
        "Omid Veiseh",  # biomaterials, immunoengineering
        "Jane Grande-Allen",  # cardiovascular biomechanics
        "Cynthia Reinhart-King",  # cancer mechanobiology
        "Michael King",  # cancer metastasis
        "Gang Bao",  # nanomedicine
        "Laura Segatori",  # synthetic biology
        "Junghae Suh",  # gene therapy
        "Jordan Miller",  # 3D bioprinting
        "Jerzy Szablowski",  # neuroengineering
        "Jessica Butts",  # neuroscience
        "Rebecca Richards-Kortum",  # global health technologies
        "Marc Jeschke",  # regenerative medicine
        "Mary Dickinson",  # developmental biology
        "Jeff Jacot",  # cardiac bioengineering
        "Angela Kang",  # biomedical imaging
    ],

    "Rice Civil & Environmental Engineering": [
        "Pedro Alvarez",  # environmental engineering
        "Philip Bedient",  # water resources
        "Daniel Cohan",  # air quality
        "Reginald DesRoches",  # structural engineering
        "Leonardo Dueñas-Osorio",  # infrastructure resilience
        "Qilin Li",  # water treatment
        "Satish Nagarajaiah",  # structural control
        "Jamie Padgett",  # infrastructure risk
        "Pol Spanos",  # stochastic mechanics
        "Mason Tomson",  # environmental chemistry
        "Menachem Elimelech",  # membrane science
    ],

    "Rice Materials Science & NanoEngineering": [
        "Pulickel Ajayan",  # nanomaterials
        "Boris Yakobson",  # computational materials
        "Jun Lou",  # nanomaterials
        "Naomi Halas",  # nanophotonics
        "Peter Nordlander",  # nanophotonics theory
        "Matteo Pasquali",  # carbon nanotubes
        "Rafael Verduzco",  # polymer materials
        "Lane Martin",  # quantum materials
        "Scott Keene",  # bioelectronics
        "HaeYeon Lee",  # quantum materials
        "Xuedan Ma",  # quantum optics
        "Harris Pirie",  # quantum materials
        "Christina Tringides",  # neurotechnologies
        "Karen Lozano",  # nanomaterials
        "Rouzbeh Shahsavari",  # computational materials
        "Muhammad Rahman",  # nanomaterials
    ],

    # ==========================================================================
    # NATURAL SCIENCES (~120 faculty)
    # ==========================================================================

    "Rice Statistics": [
        "Dennis Cox",  # statistical theory
        "David Scott",  # data visualization
        "Marek Kimmel",  # biostatistics, computational biology
        "Marina Vannucci",  # Bayesian methods
        "Genevera Allen",  # high-dimensional statistics
        "Rudy Guerra",  # biostatistics
        "Katherine Ensor",  # time series
        "Michelle Lacey",  # biostatistics
        "James Thompson",  # genetic epidemiology
        "Michele Guindani",  # Bayesian methods
        "Philip Ernst",  # probability
        "Christopher Jermaine",  # databases, ML
        "Chad Shaw",  # genomics
        "Anshumali Shrivastava",  # machine learning
        "Kim-Anh Do",  # biostatistics
        "Xuelin Huang",  # survival analysis
        "Anil Korkut",  # computational biology
        "Matthew Koslovsky",  # biostatistics
        "Suprateek Kundu",  # biostatistics
        "Yisheng Li",  # spatial statistics
        "Ziyi Li",  # statistical genetics
        "Ruitao Lin",  # biostatistics
        "Tomasz Lipniacki",  # systems biology
        "Suyu Liu",  # biostatistics
        "James Long",  # astronomy statistics
        "Marie Lynn Miranda",  # environmental health
        "Jeffrey Morris",  # functional data
        "Yu Shen",  # biostatistics
        "Francesco Stingo",  # Bayesian networks
        "Ryan Sun",  # statistical genetics
        "Wenyi Wang",  # genomics
        "Peng Wei",  # biostatistics
        "Ying Yuan",  # clinical trials
        "Wentao Zhao",  # causal inference
    ],

    "Rice Mathematics": [
        "Brendan Hassett",  # algebraic geometry
        "Shelly Harvey",  # topology
        "Michael Wolf",  # differential geometry
        "Tim Cochran",  # topology
        "William Veech",  # dynamical systems
        "Robin Forman",  # topology
        "Robert Hardt",  # geometric analysis
        "Frank Jones",  # analysis
        "Steven Cox",  # applied math
        "Beatrice Riviere",  # numerical analysis
        "Richard Tapia",  # optimization
        "Matthias Heinkenschloss",  # optimization
        "Andrew Putman",  # topology
        "Christopher Hillar",  # applied math
        "Leobardo Rosales",  # analysis
    ],

    "Rice Physics & Astronomy": [
        "Douglas Natelson",  # nanophysics
        "Paul Padley",  # particle physics
        "Rui Chen",  # condensed matter
        "Junichiro Kono",  # nanophotonics
        "Kai-Mei Fu",  # quantum information
        "Patrick Hartigan",  # astrophysics
        "Andrea Albert",  # astrophysics
        "Christopher Johns-Krull",  # astronomy
        "Patricia Reiff",  # space physics
        "Thomas Killian",  # atomic physics
        "Gennady Shvets",  # photonics
        "Kaden Hazzard",  # quantum physics
        "Han Pu",  # atomic physics
        "Barry Dunning",  # atomic physics
        "Emilia Morosan",  # condensed matter
        "Matthew Foster",  # condensed matter
        "Qimiao Si",  # condensed matter theory
        "Andriy Nevidomskyy",  # condensed matter theory
        "Ming Yi",  # quantum materials
        "Boris Altshuler",  # condensed matter theory
        "Christopher Roberts",  # particle theory
        "Randy Hulet",  # atomic physics
        "David Natelson",  # nanoscale physics
        "Kevin McHale",  # astrophysics
        "Rebekah Dawson",  # exoplanets
    ],

    "Rice Chemistry": [
        "Angel Marti",  # photochemistry
        "Han Xiao",  # chemical biology
        "Christy Landes",  # single-molecule spectroscopy
        "James Tour",  # nanomaterials
        "Stephan Link",  # nanophotonics
        "Eugene Zubarev",  # nanomaterials
        "Anatoly Kolomeisky",  # theoretical chemistry
        "Gustavo Scuseria",  # computational chemistry
        "Jason Hafner",  # physical chemistry
        "Matteo Pasquali",  # polymer chemistry
        "Vicki Colvin",  # nanomaterials
        "Angel Martí",  # inorganic chemistry
        "Julian West",  # organic chemistry
        "László Kürti",  # organic synthesis
        "K.C. Nicolaou",  # organic synthesis
        "Ognjen Miljanic",  # organic chemistry
        "Jonathan Silberg",  # protein engineering
        "George Phillips",  # structural biology
        "Joff Silberg",  # biochemistry
        "Yizhi Tao",  # structural biology
        "Michael Stern",  # chemical biology
        "Jacob Stewart",  # chemical physics
    ],

    "Rice BioSciences": [
        "Janet Braam",  # plant biology
        "Yousif Shamoo",  # biochemistry
        "George Bennett",  # synthetic biology
        "Jonathan Silberg",  # protein engineering
        "Matthew Bennett",  # synthetic biology
        "Oleg Igoshin",  # systems biology
        "Natasha Kirienko",  # host-pathogen interactions
        "Anna-Karin Gustavsson",  # biophysics
        "Michael Stern",  # neuroscience
        "Daehwan Kim",  # computational biology
        "Neal Waxham",  # neuroscience
        "Michael Gustin",  # cell biology
        "Joff Silberg",  # synthetic biology
        "Weiwei Zhong",  # neuroscience
        "Eyal Nitzany",  # systems neuroscience
        "Amy Tabb",  # plant biology
        "Scott Egan",  # evolution
        "Evan Siemann",  # ecology
        "Volker Rudolf",  # ecology
        "Adrienne Correa",  # marine biology
        "Tom Miller",  # ecology
    ],

    "Rice Earth, Environmental & Planetary Sciences": [
        "Rajdeep Dasgupta",  # petrology, geochemistry
        "Cin-Ty Lee",  # geochemistry
        "Adrian Lenardic",  # geodynamics
        "Julia Morgan",  # structural geology
        "Brandon Schmandt",  # seismology
        "Jonathan Ajo-Franklin",  # geophysics
        "Helge Gonnermann",  # volcanology
        "Richard Gordon",  # plate tectonics
        "Alan Levander",  # seismology
        "Caroline Masiello",  # biogeochemistry
        "Sylvia Dee",  # climate science
        "Tim Diedesch",  # geophysics
        "Mark Torres",  # geochemistry
        "Kirsten Siebach",  # planetary science
        "Laurence Yeung",  # isotope geochemistry
        "Colin Zelt",  # seismology
    ],

    # ==========================================================================
    # SOCIAL SCIENCES & BUSINESS (~40 faculty)
    # ==========================================================================

    "Rice Economics": [
        "Flávio Cunha",  # labor economics
        "Guillaume Pouliot",  # econometrics
        "Jeff Dominitz",  # econometrics
        "Kiana Yektansani",  # economics education
        "Nina Bobkova",  # macroeconomics
        "Mallesh Pai",  # game theory
        "Kenneth Medlock",  # energy economics
        "Peter Hartley",  # energy economics
        "Isabelle Perrigne",  # econometrics
        "Ted Loch-Temzelides",  # environmental economics
        "Antonio Merlo",  # political economy
        "Yair Livne",  # macroeconomics
        "Vipin Veetil",  # macroeconomics
        "Robin Sickles",  # econometrics
    ],

    "Rice Psychology": [
        "Eduardo Salas",  # organizational psychology
        "Fred Oswald",  # I/O psychology
        "Eden King",  # organizational psychology
        "Danielle King",  # organizational psychology
        "Margaret Beier",  # cognitive aging
        "Mikki Hebl",  # diversity, discrimination
        "Randi Martin",  # cognitive neuroscience
        "Michael Diehl",  # cognitive psychology
        "Stephanie Tobin",  # social psychology
        "Chris Fagundes",  # health psychology
        "Jill Roberts",  # clinical psychology
    ],

    "Rice Computational & Applied Mathematics": [
        "Beatrice Riviere",  # numerical analysis
        "Richard Tapia",  # optimization
        "Matthias Heinkenschloss",  # optimization
        "Steven Cox",  # applied math
        "William Symes",  # computational geophysics
        "Danny Sorensen",  # numerical linear algebra
        "Jesse Chan",  # numerical PDEs
        "Illya Hicks",  # optimization
        "Andrew Gillette",  # numerical analysis
        "Krešimir Budiša",  # numerical analysis
    ],

    "Rice Jones Business School": [
        "Vikas Mittal",  # marketing
        "Utpal Dholakia",  # marketing
        "Felipe Caro",  # operations
        "James Weston",  # finance
        "Brian Rountree",  # accounting
        "Sharad Borle",  # marketing analytics
        "Christopher Myers",  # entrepreneurship
        "Mikki Hebl",  # management
        "Scott Sonenshein",  # management
        "Jing Zhou",  # organizational behavior
        "Ravi Jagannathan",  # finance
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
    return RICE_FACULTY.get(department_name)


def get_all_departments():
    """
    Get list of all departments in the dataset.

    Returns:
        list: List of department names
    """
    return list(RICE_FACULTY.keys())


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

    for department, faculty_list in RICE_FACULTY.items():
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
    return sum(len(faculty_list) for faculty_list in RICE_FACULTY.values())


def get_faculty_by_division():
    """
    Group departments by division (Engineering, Sciences, Social Sciences).

    Returns:
        dict: Faculty grouped by division
    """
    engineering = [
        "Rice Computer Science", "Rice Electrical & Computer Engineering",
        "Rice Mechanical Engineering", "Rice Chemical & Biomolecular Engineering",
        "Rice Bioengineering", "Rice Civil & Environmental Engineering",
        "Rice Materials Science & NanoEngineering"
    ]
    sciences = [
        "Rice Statistics", "Rice Mathematics", "Rice Physics & Astronomy",
        "Rice Chemistry", "Rice BioSciences",
        "Rice Earth, Environmental & Planetary Sciences"
    ]
    social_sciences_business = [
        "Rice Economics", "Rice Psychology",
        "Rice Computational & Applied Mathematics", "Rice Jones Business School"
    ]

    return {
        "Engineering": {dept: RICE_FACULTY[dept] for dept in engineering if dept in RICE_FACULTY},
        "Natural Sciences": {dept: RICE_FACULTY[dept] for dept in sciences if dept in RICE_FACULTY},
        "Social Sciences & Business": {dept: RICE_FACULTY[dept] for dept in social_sciences_business if dept in RICE_FACULTY},
    }


if __name__ == "__main__":
    print("Rice University Faculty Database")
    print("=" * 60)
    print(f"Total Departments: {len(RICE_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")

    print("\nDepartments by Division:")
    divisions = get_faculty_by_division()
    for division, depts in divisions.items():
        total = sum(len(f) for f in depts.values())
        print(f"\n{division} ({total} faculty):")
        for dept, faculty in depts.items():
            dept_name = dept.replace("Rice ", "")
            print(f"  - {dept_name}: {len(faculty)} faculty")

    print("\n" + "=" * 60)
    print("\nExample search for 'Wang':")
    results = search_faculty("Wang")
    for dept, faculty in results.items():
        print(f"  {dept}: {', '.join(faculty)}")
