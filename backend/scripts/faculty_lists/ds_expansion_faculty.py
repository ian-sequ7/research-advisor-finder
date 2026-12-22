"""
Data Science Faculty at Top US Programs (Expansion Set)
Focus: Core data science institutes/programs NOT already covered in initial list
Excludes: NYU, Berkeley DS, MIT IDSS, Columbia DS, Harvard DS, Stanford DS,
UMich MIDAS, USC ISI, Northwestern DS, CMU Heinz, UVA DS
"""

DS_EXPANSION_FACULTY = {
    "UCSD_HDSI": [
        # Halıcıoğlu Data Science Institute
        "Ilkay Altintas",  # Chief Data Science Officer, Founding Faculty Fellow
        "Rajesh Gupta",  # Founding Director HDSI, Computer Science
        "Mikhail Belkin",  # Machine learning, theory
        "Alex Cloninger",  # Mathematics and data science
        "Vineet Bafna",  # Computational genomics, Computer Science
        "Ery Arias-Castro",  # Mathematics and data science
        "Yian Ma",  # Computational statistics, optimization
        "Babak Salimi",  # Data management, responsible AI
        "Armin Schwartzman",  # Statistical imaging, spatial statistics
        "Zhiting Hu",  # Machine learning, NLP
    ],

    "Georgia_Tech_IDEaS": [
        # Institute for Data Engineering and Science + Analytics programs
        "Omar Asensio",  # Data science & policy, sustainability
        "Haesun Park",  # Data mining, machine learning
        "Polo Chau",  # Visual analytics, machine learning
        "B. Aditya Prakash",  # Data mining, networks
        "Chao Zhang",  # Machine learning, data mining
        "Srinivas Aluru",  # Computational science
        "David Sholl",  # Chemical engineering, materials informatics
        "Saurabh Sinha",  # Computational biology, bioinformatics
    ],

    "UChicago_DSI": [
        # Data Science Institute
        "James Evans",  # Sociology, knowledge lab, co-director novel intelligence
        "Chenhao Tan",  # Computer science, co-director novel intelligence
        "Rebecca Willett",  # Statistics, computer science, AI for science
        "Dan Nicolae",  # Statistics, data science
        "Matthew Stephens",  # Statistics, human genetics
        "Lek-Heng Lim",  # Statistics, machine learning theory
        "Michael Franklin",  # Computer science, data systems
        "Mina Lee",  # Human-AI interaction
    ],

    "Princeton_CSML": [
        # Center for Statistics and Machine Learning
        "Jianqing Fan",  # Statistics, high-dimensional inference
        "Mengdi Wang",  # Machine learning, reinforcement learning, AI
        "Peter Ramadge",  # Electrical engineering, signal processing
        "Daisy Yan Huang",  # Senior lecturer, data science education
        "Barbara Engelhardt",  # Computer science, genomics
        "Han Liu",  # Statistics, machine learning
    ],

    "Cornell_Statistics_DS": [
        # Department of Statistics and Data Science
        "David Matteson",  # Statistics, data science, associate chair
        "Sumanta Basu",  # Statistics, data science
        "Florentina Bunea",  # Statistics, high-dimensional inference
        "Marten Wegkamp",  # Statistics, machine learning theory
        "Christopher De Sa",  # Computer science, systems for ML
        "Kilian Weinberger",  # Computer science, machine learning
    ],

    "Duke_DataScience": [
        # MIDS program, +Data Science, CS data science group
        "Cynthia Rudin",  # Computer science, interpretable ML
        "Alexander Hartemink",  # Computer science, computational biology
        "Ricardo Henao",  # Machine learning, clinical data
        "Guillermo Sapiro",  # Electrical engineering, imaging, ML
        "Paul Bendich",  # Mathematics, topological data analysis
        "David Dunson",  # Statistical science, Bayesian methods
        "Li Ma",  # Statistical science, nonparametric methods
        "Amy Herring",  # Statistical science, biostatistics
    ],

    "UT_Austin_Stats_DS": [
        # Department of Statistics and Data Sciences
        "Alessandro Rinaldo",  # Statistics, high-dimensional inference
        "Peter Müller",  # Bayesian methods
        "Mingyuan Zhou",  # Machine learning, Bayesian methods
        "Sinead Williamson",  # Machine learning, Bayesian nonparametrics
        "James Scott",  # Statistics, Bayesian methods
        "Purnamrita Sarkar",  # Statistics, networks
        "Nhat Ho",  # Machine learning, optimization
        "Mevin Hooten",  # Environmental statistics
    ],

    "UW_eScience": [
        # eScience Institute (research-focused, not degree-granting)
        "Spencer Wood",  # Principal research scientist, environmental data
        "Anissa Tanweer",  # Senior social scientist, data studies
        "David Beck",  # Research & education director, chemical engineering
        "Nicoleta Cristea",  # Environmental data science
        "Vani Mandava",  # Head of engineering, SSEC
        "Don Setiawan",  # Principal research software engineer
    ],

    "Brown_DSI": [
        # Data Science Institute
        "Brenda Rubenstein",  # Director, chemistry, physics
        "Suresh Venkatasubramanian",  # Computer science, algorithmic fairness
        "Sohini Ramachandran",  # Biology, population genetics, former director
        "Stephen Bach",  # Data science, machine learning
        "Ying Ma",  # Statistical genomics, spatial transcriptomics
        "Andras Zsom",  # Data science (practice), graduate studies director
        "Ahsan Ashraf",  # Data science (practice), industry engagement
    ],

    "Yale_Stats_DS": [
        # Department of Statistics and Data Science
        "Yihong Wu",  # Chair, information theory, statistics
        "John Lafferty",  # Machine learning, statistics
        "Harrison Zhou",  # Statistics, nonparametric inference
        "Andrew Barron",  # Statistics, information theory
        "Joseph Chang",  # Statistics, Bayesian inference
        "Anna Gilbert",  # Statistics, signal processing
        "Sinho Chewi",  # Assistant professor, optimization
        "Theodor Misiakiewicz",  # Assistant professor, high-dimensional statistics
        "Zhou Fan",  # Director of graduate studies, probability
    ],

    "Wisconsin_DSI": [
        # Data Science Institute
        "Kyle Cranmer",  # Director, physics, AI for science
        "Jessi Cisewski-Kehe",  # Statistics, astrostatistics
        "Ying Li",  # Engineering, materials science, machine learning
        "Stephen Wright",  # Computer sciences, optimization
        "Robert Nowak",  # Electrical engineering, signal processing
        "Christina Kendziorski",  # Biostatistics, computational biology
        "Damon Smith",  # Plant pathology, agricultural AI
    ],
}


# Additional notes on research focus by program
RESEARCH_FOCUS = {
    "UCSD_HDSI": "Machine learning theory, responsible AI, computational statistics, NLP, imaging",
    "Georgia_Tech_IDEaS": "Data policy, visual analytics, networks, materials informatics, sustainability",
    "UChicago_DSI": "AI for science, computational social science, novel intelligence, statistical genetics",
    "Princeton_CSML": "High-dimensional inference, reinforcement learning, statistical theory, genomics",
    "Cornell_Statistics_DS": "High-dimensional statistics, ML systems, statistical learning theory",
    "Duke_DataScience": "Interpretable ML, topological data analysis, Bayesian methods, clinical AI",
    "UT_Austin_Stats_DS": "Bayesian methods, high-dimensional statistics, network analysis, environmental stats",
    "UW_eScience": "Environmental data science, research software engineering, data studies (research institute)",
    "Brown_DSI": "Algorithmic fairness, population genetics, computational chemistry, spatial genomics",
    "Yale_Stats_DS": "Information theory, nonparametric inference, high-dimensional statistics, optimization",
    "Wisconsin_DSI": "AI for science, astrostatistics, materials informatics, optimization, agricultural AI",
}


# Notes on program characteristics
PROGRAM_NOTES = {
    "UCSD_HDSI": "Standalone data science school (Halıcıoğlu Data Science Institute), ~50 faculty, undergraduate + graduate programs",
    "Georgia_Tech_IDEaS": "Institute connecting multiple colleges, strong analytics programs in ISYE and CSE",
    "UChicago_DSI": "Cross-university institute with focus on AI+Science, Data Ecology, Novel Intelligence",
    "Princeton_CSML": "Center coordinating statistics and ML across departments, certificate/minor programs",
    "Cornell_Statistics_DS": "Department of Statistics and Data Science, also Center for Data Science for Enterprise and Society",
    "Duke_DataScience": "MIDS master's program, +Data Science initiative, distributed faculty across CS/Stats",
    "UT_Austin_Stats_DS": "Dedicated department (formerly Statistics), 26 tenure-track faculty, cluster hiring in AI",
    "UW_eScience": "Research institute (not degree-granting), focuses on advancing data-intensive discovery across fields",
    "Brown_DSI": "University-wide institute, 115+ affiliated faculty, undergraduate concentration + master's programs",
    "Yale_Stats_DS": "Department offering undergraduate major, graduate programs, Institute for Foundations of Data Science (FDS)",
    "Wisconsin_DSI": "American Family Insurance Data Science Institute, connects research/education across campus",
}


if __name__ == "__main__":
    print("Data Science Faculty Dictionary (Expansion Programs)")
    print("=" * 70)
    for univ, faculty in DS_EXPANSION_FACULTY.items():
        print(f"\n{univ.replace('_', ' ')} ({len(faculty)} faculty):")
        for name in faculty:
            print(f"  - {name}")

    print(f"\n\nTotal programs: {len(DS_EXPANSION_FACULTY)}")
    print(f"Total faculty listed: {sum(len(f) for f in DS_EXPANSION_FACULTY.values())}")

    print("\n" + "=" * 70)
    print("Research Focus by Program:")
    print("=" * 70)
    for univ, focus in RESEARCH_FOCUS.items():
        print(f"\n{univ.replace('_', ' ')}:")
        print(f"  {focus}")
