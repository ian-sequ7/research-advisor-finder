"""
Economics Faculty at Top US Programs
Focus: Quantitative/Computational Economics relevant to ML/Statistics Students

Research Areas Covered:
- Causal inference and econometrics
- Mechanism design and market design
- Computational economics
- Empirical methods / applied econometrics
- Economic theory with quantitative focus

Last Updated: January 2026
"""

ECONOMICS_FACULTY = {
    "MIT Economics": [
        "Alberto Abadie",  # Synthetic control methods, causal inference
        "Isaiah Andrews",  # Econometric theory (returned to MIT 2023 from Harvard)
        "Josh Angrist",  # IV methods, natural experiments (Nobel 2021)
        "Victor Chernozhukov",  # Machine learning for econometrics, double ML
        "Amy Finkelstein",  # Health economics, empirical public finance
        "Jerry Hausman",  # Econometric methods, panel data
        "Anna Mikusheva",  # Time series econometrics, weak instruments
        "Whitney Newey",  # Nonparametric methods, semiparametric estimation
        "Parag Pathak",  # Market design, school choice
        "Esther Duflo",  # Development economics, RCTs
        "Abhijit Banerjee",  # Development economics, experimental methods
        "David Autor",  # Labor economics, empirical methods
        "Ashesh Rambachan",  # Econometrics, causal inference
        "Nathan Hendren",  # Public economics (MIT/Harvard affiliation)
    ],

    "Stanford Economics/GSB": [
        "Susan Athey",  # ML & causal inference, computational economics
        "Guido Imbens",  # Causal inference, treatment effects (Nobel 2021)
        "Paul Milgrom",  # Market design, auction theory (Nobel 2020)
        "Matthew Gentzkow",  # Applied econometrics, empirical IO
        "Ran Abramitzky",  # Economic history, applied econometrics
        "Rebecca Diamond",  # Urban economics, empirical methods
        "Caroline Hoxby",  # Education economics, public finance
        "Petra Moser",  # Economic history, innovation
        "Luigi Pistaferri",  # Labor economics, consumption
        "Neale Mahoney",  # Empirical IO, health economics
        "Han Hong",  # Econometrics
        "Joseph Romano",  # Statistical methods
    ],

    "Harvard Economics": [
        "Raj Chetty",  # Big data, causal inference, economic opportunity
        "Melissa Dell",  # Development, computational methods, spatial RDD (on leave 2024-25)
        "Ariel Pakes",  # Empirical IO, BLP demand estimation
        "Davide Viviano",  # Econometric theory, causal inference
        "Neil Shephard",  # Financial econometrics, time series
        "James Stock",  # Time series, macroeconometrics
        "Edward Glaeser",  # Urban economics
        "Lawrence Katz",  # Labor economics
        "David Laibson",  # Behavioral economics
        "Amy Finkelstein",  # Also MIT affiliation
    ],

    "Princeton Economics": [
        "Matias Cattaneo",  # Causal inference, RDD, program evaluation
        "Bo Honore",  # Microeconometrics, panel data
        "Ulrich Mueller",  # Econometric theory, time series
        "Mikkel Plagborg-Moller",  # Econometrics, time series
        "Michal Kolesar",  # Econometrics
        "Alexandre Belloni",  # High-dimensional methods
        "Christopher Sims",  # Time series, macroeconometrics (Nobel 2011)
        "Janet Currie",  # Applied econometrics, health
        "Alexandre Mas",  # Labor economics, field experiments
        "Henrik Kleven",  # Public economics
        "Leeat Yariv",  # Experimental economics, mechanism design
    ],

    "UChicago Economics": [
        "Stéphane Bonhomme",  # Panel data, microeconometrics
        "Lars Peter Hansen",  # GMM, asset pricing (Nobel 2013)
        "James Heckman",  # Microeconometrics, selection (Nobel 2000)
        "Azeem Shaikh",  # Econometric theory, inference
        "Alexander Torgovitsky",  # Econometric theory, partial identification
        "Max Tabord-Meehan",  # Econometrics, causal inference
        "Kirill Ponomarev",  # Econometric theory
        "John List",  # Experimental economics, field experiments
        "Steven Levitt",  # Applied micro, empirical methods
        "Bradley Setzler",  # Labor economics, structural estimation
        "Guillaume Pouliot",  # Econometric theory
        "Thibault Lamadon",  # Labor economics
    ],

    "Yale Economics": [
        "Xiaohong Chen",  # Econometric theory, semiparametric methods
        "Donald Andrews",  # Econometric theory, testing, inference
        "Peter Phillips",  # Time series econometrics, unit roots
        "Yuichi Kitamura",  # Econometric theory, empirical likelihood
        "Dirk Bergemann",  # Mechanism design, information economics
        "Larry Samuelson",  # Game theory, behavioral economics
        "Costas Meghir",  # Labor economics, structural models
        "Joseph Altonji",  # Labor economics, applied econometrics
        "Penny Goldberg",  # International trade, empirical methods
        "Leah Boustan",  # Economic history, urban economics (joined 2025)
        "Christopher Udry",  # Development economics
    ],

    "Berkeley Economics": [
        "Emmanuel Saez",  # Public finance, taxation (on leave 2025-26)
        "Patrick Kline",  # Labor economics, applied econometrics
        "Bryan Graham",  # Econometrics, networks, causal inference
        "Christopher Walters",  # Labor, education, empirical Bayes
        "Yuriy Gorodnichenko",  # Macroeconometrics (on leave Fall 2025)
        "David Card",  # Labor economics, natural experiments (Nobel 2021)
        "Stefano DellaVigna",  # Behavioral economics
        "Ulrike Malmendier",  # Behavioral finance
        "Joshua Blumenstock",  # Development, computational methods
        "Ziad Obermeyer",  # Health economics, ML
        "James Powell",  # Econometric theory
    ],

    "Northwestern Economics": [
        "Joel Horowitz",  # Econometric theory, nonparametric methods
        "Alessandro Pavan",  # Mechanism design, information economics
        "Eddie Dekel",  # Decision theory, game theory, mechanism design
        "Piotr Dworczak",  # Market design, optimal redistribution
        "Azeem Shaikh",  # Also at UChicago
        "Ivan Canay",  # Econometrics
        "Federico Bugni",  # Econometrics
        "Nancy Stokey",  # Dynamic programming
        "Robert Porter",  # Empirical IO
        "Jonathan Dingel",  # International trade, urban economics
    ],

    "Columbia Economics": [
        "Pierre-André Chiappori",  # Econometrics, household economics
        "Wojciech Kopczuk",  # Public economics
        "Bernard Salanié",  # Econometrics, public economics
        "Jushan Bai",  # Econometric theory, panel data, factor models
        "Serena Ng",  # Time series, macroeconometrics, big data
        "Donald Davis",  # International trade
        "Suresh Naidu",  # Political economy, labor
        "Michael Best",  # Development, public economics
        "Jack Willis",  # Macro, labor
    ],

    "NYU Economics": [
        "Thomas Sargent",  # Macroeconometrics, time series (Nobel 2011)
        "Debraj Ray",  # Development economics, game theory
        "Jess Benhabib",  # Macroeconomics, growth
        "Guillaume Pouliot",  # Econometric theory
        "Jaroslav Borovicka",  # Macroeconometrics, asset pricing
        "Emi Nakamura",  # Macroeconomics, empirical methods
        "Jón Steinsson",  # Macroeconomics, empirical methods
        "Matteo Maggiori",  # International finance
        "Sydney Ludvigson",  # Macro, asset pricing, forecasting
        "Alfred Galichon",  # Econometrics, optimal transport
    ],

    "UPenn Economics": [
        "Karun Adusumilli",  # Econometrics, causal inference, missing data
        "Francis Diebold",  # Financial econometrics, forecasting
        "Frank Schorfheide",  # Bayesian econometrics, DSGE
        "Xu Cheng",  # Econometric theory, weak identification
        "Petra Todd",  # Program evaluation, labor
        "Kenneth Wolpin",  # Structural models, dynamic programming
        "Holger Sieg",  # Applied econometrics, urban
        "Hanming Fang",  # Applied micro, structural estimation
        "Jere Behrman",  # Development, program evaluation
        "Dirk Krueger",  # Macro, computational
    ],

    "Duke Economics": [
        "Michael Pollmann",  # Econometrics, causal inference, ML (teaching 2025)
        "Shakeeb Khan",  # Econometric theory, nonparametric
        "Andrew Patton",  # Financial econometrics, forecasting
        "Arnaud Maurel",  # Labor, structural methods
        "Philip Haile",  # Empirical IO, auctions
        "Peter Arcidiacono",  # Labor, education, structural
        "Seth Sanders",  # Applied econometrics, labor
        "Daniel Xu",  # Empirical IO, productivity
        "Christopher Timmins",  # Environmental, applied econometrics
        "Allan Collard-Wexler",  # Empirical IO, productivity
    ],

    "UCLA Economics": [
        "Till von Wachter",  # Labor, program evaluation, empirical methods
        "Adriana Lleras-Muney",  # Health economics, development
        "Andrew Atkeson",  # Macroeconomics, computational
        "Lee Ohanian",  # Macroeconomics, quantitative
        "Edward Leamer",  # Econometrics, international
        "Hugo Hopenhayn",  # Macro, firm dynamics
        "Pierre-Olivier Weill",  # Asset pricing, market microstructure
        "Rosa Matzkin",  # Econometric theory, nonparametric
        "Michela Giorcelli",  # Economic history, development
        "Pascaline Dupas",  # Development, experiments
    ],

    "UMich Economics": [
        "Matthew Shapiro",  # Macroeconomics, empirical methods
        "Jeffrey Smith",  # Labor, program evaluation
        "Justin McCrary",  # Applied econometrics, RDD
        "Brian Jacob",  # Education, program evaluation
        "John Bound",  # Labor, health economics
        "Mel Stephens",  # Labor, consumption
        "Ying Fan",  # Empirical IO, structural
        "Daniel Ackerberg",  # Empirical IO, econometrics
        "Lutz Kilian",  # Macroeconometrics, time series
        "Kaspar Wuthrich",  # Econometrics
        "Ana Reynoso",  # Labor economics
    ],

    "Cornell Economics": [
        "Francesca Molinari",  # Econometric theory, partial identification
        "Yoon-Jae Whang",  # Econometric theory, testing
        "Garth Frazer",  # Development, IO
        "Levon Barseghyan",  # Empirical IO, household finance
        "Douglas Miller",  # Labor, health
        "Jordan Matsudaira",  # Education, applied econometrics
        "Michael Lovenheim",  # Education, labor
        "Matthew Masten",  # Econometric theory
        "Francine Blau",  # Labor economics
        "Kevin Hallock",  # Labor economics
    ],

    "Wisconsin Economics": [
        "Bruce Hansen",  # Econometric theory, threshold models, time series
        "Jack Porter",  # Econometric theory, weak instruments
        "Yong Cai",  # Econometrics (workshop organizer 2025)
        "Kenneth West",  # Macroeconometrics, forecasting
        "Xiaoxia Shi",  # Econometric theory
        "Yuya Sasaki",  # Econometric theory, causal inference
        "Christopher Taber",  # Labor, structural
        "Lorenzo Magnolfi",  # Empirical IO
        "Steven Durlauf",  # Econometrics, growth
        "John Kennan",  # Labor, structural
    ],

    "Minnesota Economics": [
        "V.V. Chari",  # Macroeconomics, computational
        "Ellen McGrattan",  # Macroeconomics, computational
        "Timothy Kehoe",  # General equilibrium, computational
        "Christopher Phelan",  # Macro, contract theory
        "Fatih Guvenen",  # Macro, heterogeneous agents
        "Larry Jones",  # Macro, computational
        "Fabrizio Perri",  # International macro
    ],

    "Brown Economics": [
        "Peter Hull",  # Causal inference, econometrics, public policy
        "Soonwoo Kwon",  # Econometric theory, robust methods (on leave 2025-26)
        "Andriy Norets",  # Bayesian econometrics
        "Susanne Schennach",  # Econometric theory, measurement error
        "Jesse Shapiro",  # Applied micro, empirical methods
        "Matthew Turner",  # Urban economics
        "Andrew Foster",  # Development, demography
        "Jonathan Roth",  # Causal inference
        "Emily Oster",  # Health economics, data science
        "Anna Aizer",  # Health economics
    ],

    "CMU Economics/Tepper": [
        "Martin Michelini",  # Econometrics and data science (postdoc)
        "Andre Sztutman",  # Economics
        "Karen Clay",  # Economic history, environmental
        "Laurence Ales",  # Macroeconomics
        "Sridhar Tayur",  # Operations research, analytics
        "Alessandro Bonatti",  # Information economics
        "Ariel Zetlin-Jones",  # Macro, financial intermediation
        "Alessandro Dovis",  # Macro, sovereign debt
    ],
}


def get_faculty_by_university(university_name):
    """
    Retrieve faculty list for a specific university.

    Args:
        university_name (str): Name of the university

    Returns:
        list: List of faculty names, or None if university not found
    """
    return ECONOMICS_FACULTY.get(university_name)


def get_all_universities():
    """
    Get list of all universities in the dataset.

    Returns:
        list: List of university names
    """
    return list(ECONOMICS_FACULTY.keys())


def search_faculty(name_query):
    """
    Search for faculty members across all universities.

    Args:
        name_query (str): Name or partial name to search for

    Returns:
        dict: Dictionary with university names as keys and matching faculty as values
    """
    results = {}
    query_lower = name_query.lower()

    for university, faculty_list in ECONOMICS_FACULTY.items():
        matches = [name for name in faculty_list if query_lower in name.lower()]
        if matches:
            results[university] = matches

    return results


def get_total_faculty_count():
    """
    Get total number of faculty members across all universities.

    Returns:
        int: Total faculty count
    """
    return sum(len(faculty_list) for faculty_list in ECONOMICS_FACULTY.values())


# Faculty organized by research area for ML/Stats students
FACULTY_BY_RESEARCH_AREA = {
    "Causal_Inference_ML": [
        "Susan Athey (Stanford)",
        "Guido Imbens (Stanford)",
        "Victor Chernozhukov (MIT)",
        "Alberto Abadie (MIT)",
        "Melissa Dell (Harvard)",
        "Peter Hull (Brown)",
        "Bryan Graham (Berkeley)",
        "Christopher Walters (Berkeley)",
        "Matias Cattaneo (Princeton)",
        "Raj Chetty (Harvard)",
        "Michael Pollmann (Duke)",
    ],

    "Machine_Learning_Econometrics": [
        "Susan Athey (Stanford)",
        "Victor Chernozhukov (MIT)",
        "Melissa Dell (Harvard)",
        "Xiaohong Chen (Yale)",
        "Serena Ng (Columbia)",
        "Ziad Obermeyer (Berkeley)",
    ],

    "Market_Design": [
        "Parag Pathak (MIT)",
        "Paul Milgrom (Stanford)",
        "Alessandro Pavan (Northwestern)",
        "Eddie Dekel (Northwestern)",
        "Piotr Dworczak (Northwestern)",
        "Dirk Bergemann (Yale)",
        "Leeat Yariv (Princeton)",
    ],

    "Computational_Economics": [
        "V.V. Chari (Minnesota)",
        "Ellen McGrattan (Minnesota)",
        "Timothy Kehoe (Minnesota)",
        "Andrew Atkeson (UCLA)",
        "Susan Athey (Stanford)",
        "Melissa Dell (Harvard)",
    ],

    "Econometric_Theory": [
        "Donald Andrews (Yale)",
        "Xiaohong Chen (Yale)",
        "Joel Horowitz (Northwestern)",
        "Susanne Schennach (Brown)",
        "Bruce Hansen (Wisconsin)",
        "Stéphane Bonhomme (UChicago)",
        "Francesca Molinari (Cornell)",
        "Isaiah Andrews (MIT)",
    ],

    "Program_Evaluation": [
        "Amy Finkelstein (MIT)",
        "Raj Chetty (Harvard)",
        "Esther Duflo (MIT)",
        "Petra Todd (UPenn)",
        "Till von Wachter (UCLA)",
        "Brian Jacob (UMich)",
    ],
}

# Notable awards and recognition
AWARDS_NOTES = """
Nobel Laureates (in list):
- Josh Angrist (MIT, 2021) - Natural experiments, IV methods
- Guido Imbens (Stanford, 2021) - Causal inference
- David Card (Berkeley, 2021) - Natural experiments in labor
- Paul Milgrom (Stanford, 2020) - Auction theory
- Lars Peter Hansen (UChicago, 2013) - GMM, asset pricing
- Thomas Sargent (NYU, 2011) - Macroeconomic policy
- Christopher Sims (Princeton, 2011) - Macroeconomic causality
- James Heckman (UChicago, 2000) - Microeconometrics, selection

John Bates Clark Medal (best economist under 40):
- Isaiah Andrews (2021)
- Parag Pathak (2018)
- Emi Nakamura (2019)
- Raj Chetty (2012)
- Amy Finkelstein (2012)
- Emmanuel Saez (2009)

Faculty Notes (January 2025):
- Isaiah Andrews: Returned to MIT in 2023 from Harvard
- Nathan Hendren: MIT/Harvard affiliation (Opportunity Insights)
- Melissa Dell: On leave 2024-25 at Harvard Academy
- Emmanuel Saez: On leave 2025-26
- Yuriy Gorodnichenko: On leave Fall 2025
- Soonwoo Kwon: On leave 2025-26 (visiting Yale/MIT)
- Leah Boustan: Joined Yale 2025
"""


if __name__ == "__main__":
    print("Economics Faculty Database")
    print("=" * 50)
    print(f"Total Universities: {len(ECONOMICS_FACULTY)}")
    print(f"Total Faculty: {get_total_faculty_count()}")
    print("\nUniversities covered:")
    for university in get_all_universities():
        faculty_count = len(get_faculty_by_university(university))
        print(f"  - {university}: {faculty_count} faculty")

    print("\n" + "=" * 50)
    print("\nExample search for 'Athey':")
    results = search_faculty("Athey")
    for uni, faculty in results.items():
        print(f"  {uni}: {', '.join(faculty)}")

    print("\n" + "=" * 50)
    print("\nResearch Areas Available:")
    for area, count in [(area, len(faculty)) for area, faculty in FACULTY_BY_RESEARCH_AREA.items()]:
        print(f"  - {area}: {count} faculty")
