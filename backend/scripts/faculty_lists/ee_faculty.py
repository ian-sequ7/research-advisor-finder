"""
Electrical Engineering Faculty at Top US Programs
Focus: Signal processing, information theory, control, optimization, communications

Compiled: January 2025
Research areas focus on quantitative/computational EE (not primarily CS/AI)
"""

EE_FACULTY = {
    "MIT_EECS": [
        "Dimitri Bertsekas",  # Optimization, control theory
        "Munther Dahleh",  # Control, networked systems
        "Luca Daniel",  # Control systems
        "Vincent Chan",  # Communications systems
        "Muriel Médard",  # Communications, network coding, information theory
        "Alexandre Megretski",  # Information science, control
        "Yury Polyanskiy",  # Information theory, communications
        "Alan Oppenheim",  # Signal processing
        "Lizhong Zheng",  # Information theory, communications
        "George Verghese",  # Signal processing, control
        "Asu Ozdaglar",  # Information science, optimization, control
    ],

    "Stanford_EE": [
        "Stephen Boyd",  # Convex optimization, control
        "Andrea Goldsmith",  # Wireless communications, information theory (Emeritus, now at Princeton)
        "Sara Achour",  # Information theory, coding, communications
        "Nicholas Bambos",  # Information theory, optimization, communications
        "John Duchi",  # Optimization, machine learning for signal processing
        "Thomas Kailath",  # Signal processing, information theory (Emeritus)
        "John Cioffi",  # Communications, signal processing
    ],

    "Berkeley_EECS": [
        "Kannan Ramchandran",  # Signal processing, information theory (coordinator)
        "Anant Sahai",  # Signal processing, information theory, control
        "Song Mei",  # Statistical signal processing, machine learning
        "Jiantao Jiao",  # Information theory, statistics
        "Benjamin Recht",  # Optimization, control
        "Bin Yu",  # Statistical signal processing
        "Laura Waller",  # Computational imaging
        "Venkat Anantharam",  # Information theory, networks
        "Laurent El Ghaoui",  # Optimization, control
        "Gireeja Ranade",  # Information theory
    ],

    "Caltech_EE": [
        "Victoria Kostina",  # Information theory, communications
        "Michelle Effros",  # Information theory, data compression
        "Babak Hassibi",  # Information theory, communications, control
        "P.P. Vaidyanathan",  # Signal processing, filter banks
        "Jehoshua Bruck",  # Information theory, coding
        "Yaser Abu-Mostafa",  # Machine learning, information theory
    ],

    "Princeton_EE": [
        "Andrea Goldsmith",  # Information theory, wireless (Dean of Engineering)
        "H. Vincent Poor",  # Information theory, signal processing, wireless
        "Peter Ramadge",  # Signal processing, machine learning
        "Sanjeev Kulkarni",  # Information theory, learning
        "Paul Prucnal",  # Optical signal processing
        "Kaushik Sengupta",  # Signal processing, wireless
    ],

    "CMU_ECE": [
        "José Moura",  # Signal processing, information theory
        "Bruno Sinopoli",  # Control, networked systems, optimization
        "Gauri Joshi",  # Optimization, machine learning, information theory
        "Pulkit Grover",  # Information theory, signal processing
        "Soummya Kar",  # Optimization, distributed learning
        "Carlee Joe-Wong",  # Optimization, networks
    ],

    "Georgia_Tech_ECE": [
        "Sriram Vishwanath",  # Wireless communications, information theory (Ken Byers Chair)
        "Faramarz Fekri",  # Wireless communications, information theory (Pippin Chair)
        "Ghassan AlRegib",  # Signal processing, multimedia (McCarty Chair)
        "John Barry",  # Communications, signal processing
        "Matthieu Bloch",  # Information theory, security
        "Viveck Cadambe",  # Information theory, coding
        "David Citrin",  # Communications, wireless
    ],

    "UIUC_ECE": [
        "Bruce Hajek",  # Information theory, networks, optimization
        "Rayadurgam Srikant",  # Information theory, networks, control (Grainger Chair)
        "Pierre Moulin",  # Information theory, signal processing
        "Maxim Raginsky",  # Information theory, control, machine learning
        "Carolyn Beck",  # Control, optimization, networks
        "Venugopal Veeravalli",  # Information theory, signal processing
        "Sewoong Oh",  # Information theory, machine learning
    ],

    "UT_Austin_ECE": [
        "Jeffrey Andrews",  # Wireless communications, information theory
        "Brian Evans",  # Signal processing, communications
        "Constantine Caramanis",  # Optimization, machine learning
        "Sanjay Shakkottai",  # Networks, information theory
        "Haris Vikalo",  # Signal processing, optimization
        "Hao Zhu",  # Wireless communications, signal processing
        "Sriram Vishwanath",  # Information theory, communications (moved to Georgia Tech)
    ],

    "UMich_ECE": [
        "Stéphane Lafortune",  # Control theory, discrete event systems
        "Jing Shuang Li",  # Optimal control, distributed control
        "Peter Seiler",  # Robust control theory
        "Vijay Subramanian",  # Networks, information theory, stochastic systems
        "Achilleas Anastasopoulos",  # Information theory, communications
        "Mingyan Liu",  # Networks, signal processing
    ],

    "Cornell_ECE": [
        "Vikram Krishnamurthy",  # Statistical signal processing, machine learning
        "Qing Zhao",  # Sequential decision theory, optimization, machine learning
        "Anna Scaglione",  # Signal processing, communications (Cornell Tech)
        "Lang Tong",  # Signal processing, information theory
        "Alyssa Apsel",  # RF signal processing, low-power circuits
        "Nikolaos Sidiropoulos",  # Signal processing, optimization
    ],

    "UCLA_EE": [
        "Richard Wesel",  # Information theory, communications
        "Lara Dolecek",  # Information theory, coding
        "Danijela Cabric",  # Wireless communications, signal processing
        "Greg Pottie",  # Wireless communications, networks
        "Vwani Roychowdhury",  # Information theory, machine learning
        "Abeer Alwan",  # Signal processing (Area Director)
        "Hooman Darabi",  # Communications, signal processing
        "Behzad Razavi",  # RF circuits, communications
        "C.K. Yang",  # Communications, signal processing
    ],

    "UCSD_ECE": [
        "Tara Javidi",  # Information theory, active learning, stochastic control
        "Young-Han Kim",  # Information theory, communications (Emeritus)
        "Dinesh Bharadia",  # Wireless communications, signal processing
        "Bhaskar Rao",  # Signal processing, wireless (Ericsson Chair, Emeritus)
        "Piya Pal",  # Signal processing, array processing
        "Pamela Cosman",  # Image processing, communications
        "Truong Nguyen",  # Signal processing, multimedia
    ],

    "USC_EE": [
        "Urbashi Mitra",  # Communications, information theory, signal processing
        "Rahul Jain",  # Information theory, networks, stochastic control
        "Antonio Ortega",  # Signal processing, image/video processing
        "Andreas Molisch",  # Wireless communications, signal processing
        "Keith Chugg",  # Communications, signal processing, coding
        "Giuseppe Caire",  # Information theory, communications
    ],

    "UW_ECE": [
        "Baosen Zhang",  # Optimization, control, machine learning
        "Maryam Fazel",  # Optimization, control, signal processing
        "Lillian Ratliff",  # Control, optimization, game theory
        "Jing Yu",  # Control theory, machine learning, optimization (joining 2025)
        "Mahmood Hameed",  # Signal processing, fiber optics
        "Amy Orsborn",  # Control systems, brain-computer interfaces
    ],

    "Columbia_EE": [
        "John Wright",  # Signal processing, optimization, machine learning
        "John Paisley",  # Signal processing, machine learning
        "Javad Ghaderi",  # Networks, optimization, control
        "Xiaodong Wang",  # Signal processing, communications, information theory
        "Predrag Jelenkovic",  # Information theory, networks
        "Aurel Lazar",  # Information processing, neural systems
        "Zoran Kostic",  # Wireless communications
        "Shih-Fu Chang",  # Signal processing, multimedia
    ],

    "UPenn_ESE": [
        "Alejandro Ribeiro",  # Signal processing, optimization, machine learning
        "George Pappas",  # Control, optimization, cyber-physical systems
        "Nikolai Matni",  # Control theory, optimization
        "Ali Jadbabaie",  # Control, optimization, networks
        "Victor Preciado",  # Networks, control, optimization
    ],

    "Purdue_ECE": [
        "David Love",  # Wireless communications, signal processing (Nick Trbovich Professor)
        "James Krogmeier",  # Communications, signal processing
        "Charles Bouman",  # Signal/image processing (Showalter Professor)
        "Edward Delp",  # Signal/image processing (Harrison Professor)
        "Jan Allebach",  # Signal/image processing (Emeritus)
        "Joseph Lukens",  # Communications, signal processing
        "Michael Zoltowski",  # Signal processing, communications
        "Mark Bell",  # Signal processing, radar
    ],

    "Wisconsin_ECE": [
        "Robert Nowak",  # Signal processing, machine learning, optimization
        "Kangwook Lee",  # Information theory, machine learning
        "Jing Yu",  # Control theory, optimization (moved to UW)
        "Grigorios Chrysos",  # Optimization, control
        "Jeremy Coulson",  # Control, optimization
        "Stark Draper",  # Information theory, communications
    ],

    "Maryland_ECE": [
        "Sennur Ulukus",  # Information theory, wireless (Ephremides Professor, Dept Chair)
        "Anthony Ephremides",  # Information theory, communications, networks
        "Prakash Narayan",  # Information theory, source coding
        "Alexander Barg",  # Coding theory, information theory
        "Richard La",  # Networks, optimization
        "Min Wu",  # Signal processing, multimedia
        "Armand Makowski",  # Information theory, networks
        "Adrian Papamarcou",  # Information theory
        "Carol Espy-Wilson",  # Signal processing, speech
        "Shuvra Bhattacharyya",  # Signal processing, embedded systems
    ],
}

RESEARCH_FOCUS = {
    "MIT_EECS": "World-leading research in information theory, network coding, control theory, and optimization. Strong emphasis on communication systems and networked decision-making. Home to LIDS (Laboratory for Information and Decision Systems).",

    "Stanford_EE": "Premier program in convex optimization, wireless communications, and information theory. Focus on energy-efficient systems and signal processing for modern applications. Strong connections to industry.",

    "Berkeley_EECS": "Top-tier research in signal processing, statistical learning, and information theory. Emphasis on computational imaging and high-dimensional statistics. Strong theory-practice balance.",

    "Caltech_EE": "Elite program with deep expertise in information theory, coding theory, and mathematical foundations of communication. Small but extremely selective and rigorous.",

    "Princeton_EE": "Excellent research in information theory, wireless networks, and signal processing. Strong in machine learning applications to signal processing. Interdisciplinary focus.",

    "CMU_ECE": "Strong in networked systems, distributed optimization, and control. Emphasis on cyber-physical systems and learning in networks. Close ties to robotics and ML.",

    "Georgia_Tech_ECE": "Large program with extensive wireless communications research. Strong in 5G/6G, signal processing, and information theory. Active industry collaborations and testbeds.",

    "UIUC_ECE": "Top program in information theory, communication networks, and control. Strong mathematical foundations. Historic leadership in coding theory and network optimization.",

    "UT_Austin_ECE": "Leading research in wireless communications, signal processing, and optimization. Strong DICE group (Decision, Information, and Communications Engineering). Industry connections.",

    "UMich_ECE": "Excellent in control theory, information theory, and networked systems. Strong emphasis on stochastic control and communication networks. Interdisciplinary research culture.",

    "Cornell_ECE": "Strong in statistical signal processing, optimization, and information theory. Focus on data science applications. Active research in networked systems and control.",

    "UCLA_EE": "Major center for signal processing, information theory, and wireless communications. Strong in video/image processing and communication theory. Large, active research groups.",

    "UCSD_ECE": "Top program in information theory, wireless communications, and signal processing. Home to Center for Wireless Communications and ITA Center. Strong industry ties.",

    "USC_EE": "Excellent research in communications, information theory, and signal processing. Strong emphasis on wireless networks and multimedia. Active collaboration with industry.",

    "UW_ECE": "Strong in optimization, control theory, and machine learning for systems. Focus on cyber-physical systems and sustainable energy applications. Growing ML+control group.",

    "Columbia_EE": "Leading research in signal processing, optimization, and networked systems. Strong emphasis on data science and machine learning. Active in computer vision applications.",

    "UPenn_ESE": "Top program in control theory, optimization, and networked systems. Strong emphasis on cyber-physical systems and robotics. Unique systems engineering perspective.",

    "Purdue_ECE": "Large communications and signal processing group. Strong in wireless, image processing, and IoT applications. Active industry partnerships in communications.",

    "Wisconsin_ECE": "Strong in signal processing, optimization, and machine learning. Focus on statistical methods and high-dimensional data. Growing control+ML research.",

    "Maryland_ECE": "Premier information theory program with historic leadership. Strong in communications, coding theory, and networked systems. Large, active CSPL group.",
}

# Total faculty count by program
FACULTY_COUNT = {program: len(faculty) for program, faculty in EE_FACULTY.items()}

# Summary statistics
TOTAL_FACULTY = sum(FACULTY_COUNT.values())
AVERAGE_PER_PROGRAM = TOTAL_FACULTY / len(EE_FACULTY)

if __name__ == "__main__":
    print(f"Total EE Faculty: {TOTAL_FACULTY}")
    print(f"Average per Program: {AVERAGE_PER_PROGRAM:.1f}")
    print(f"Programs covered: {len(EE_FACULTY)}")
    print("\nFaculty count by program:")
    for program, count in sorted(FACULTY_COUNT.items(), key=lambda x: x[1], reverse=True):
        print(f"  {program}: {count}")
