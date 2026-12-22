"""
Computational Biology Faculty at Top US Programs
Focus: Genomics, systems biology, structural biology, machine learning for biology,
single-cell analysis, network biology, protein folding

Compiled: January 2026
Research areas emphasize quantitative/computational approaches to biological problems
"""

COMPBIO_FACULTY = {
    "MIT Computational Biology": [
        "Bonnie Berger",  # Computational biology, algorithms for genomics, protein structure
        "Manolis Kellis",  # Computational genomics, epigenomics, regulatory genomics
        "David Gifford",  # Computational biology, gene regulation, machine learning
        "Ernest Fraenkel",  # Systems biology, network biology, computational methods
        "Christopher Burge",  # RNA biology, splicing, computational genomics
        "Aviv Regev",  # Single-cell genomics, computational immunology (now at Genentech, adjunct)
        "Bruce Tidor",  # Computational systems biology, protein engineering
        "Pardis Sabeti",  # Computational genomics, evolutionary biology, infectious disease
        "Douglas Lauffenburger",  # Computational systems biology, cell signaling
    ],

    "Stanford Biomedical Informatics": [
        "Russ Altman",  # Biomedical informatics, pharmacogenomics, AI for medicine
        "Gill Bejerano",  # Computational genomics, machine learning, clinical genomics
        "Anshul Kundaje",  # Machine learning, gene regulation, epigenomics
        "Michael Snyder",  # Genomics, personalized medicine, multi-omics
        "Carlos Bustamante",  # Population genomics, evolutionary biology
        "Julia Salzman",  # RNA biology, computational methods, cancer genomics
        "James Zou",  # Machine learning, biomedical data science
        "Purvesh Khatri",  # Systems immunology, computational biology
    ],

    "Berkeley Computational Biology": [
        "Jennifer Doudna",  # CRISPR, structural biology, RNA biology (Nobel Laureate)
        "Liana Lareau",  # RNA biology, computational methods, gene regulation
        "Nir Yosef",  # Single-cell genomics, systems immunology, machine learning
        "Yun Song",  # Statistical genetics, population genomics, algorithms
        "Lior Pachter",  # RNA sequencing, computational genomics, algorithms
        "Adam Arkin",  # Systems biology, synthetic biology, microbial genomics
        "Jennifer Listgarten",  # Machine learning, CRISPR, statistical genomics
        "Nilah Ioannidis",  # Statistical genetics, variant interpretation
        "Haiyan Huang",  # Network biology, statistical methods
    ],

    "CMU Computational Biology": [
        "Russell Schwartz",  # Cancer genomics, algorithms, phylogenetics (Department Head)
        "Carl Kingsford",  # Algorithms, RNA-seq, transcriptomics, network biology
        "Ziv Bar-Joseph",  # Single-cell analysis, time-series analysis, machine learning
        "Phillip Compeau",  # Algorithms, education, genomics (Program Director)
        "Jian Ma",  # Genome structure, 3D genomics, cancer genomics
        "Andreas Pfenning",  # Regulatory genomics, evolutionary genomics, neuroscience
        "Kathryn Roeder",  # Statistical genetics, autism genomics (Statistics, joint)
        "Robert Murphy",  # Systems biology, imaging, machine learning
    ],

    "UCSD Bioinformatics": [
        "Trey Ideker",  # Network biology, systems biology, cancer genomics
        "Hannah Carter",  # Cancer genomics, precision medicine, variant interpretation
        "Vineet Bafna",  # Algorithms, structural variation, metagenomics
        "Pavel Pevzner",  # Algorithms, mass spectrometry, proteomics
        "Melissa Gymrek",  # Population genetics, genome sequencing, privacy
        "Gene Yeo",  # RNA biology, splicing, neurodegeneration
        "Shankar Subramaniam",  # Systems biology, multi-scale modeling (founder)
        "Rob Knight",  # Microbiome, metagenomics, data science
    ],

    "UPenn Genomics & Computational Biology": [
        "Junhyong Kim",  # Single-cell genomics, evolutionary genomics (Co-Director)
        "Nancy Zhang",  # Statistical genomics, single-cell analysis (Wharton Statistics)
        "Mingyao Li",  # Single-cell genomics, statistical methods (Biostatistics Chair)
        "Hongzhe Li",  # Statistical genomics, microbiome (Biostatistics)
        "Maja Bucan",  # Statistical genetics, autism, genomics
        "Marylyn Ritchie",  # Statistical genetics, translational bioinformatics
        "Struan Grant",  # Diabetes genomics, regulatory genomics
        "Benjamin Voight",  # Statistical genetics, cardiometabolic disease
        "Li-San Wang",  # Neurogenomics, Alzheimer's disease genomics
    ],

    "Duke Computational Biology": [
        "David Carlson",  # Machine learning, AI for science (CBB Director)
        "Yi Zhang",  # Machine learning, spatial transcriptomics
        "Alexander Hartemink",  # Machine learning, regulatory genomics (CS)
        "Rohit Singh",  # Computational biology, drug discovery, protein design
        "Gregory Crawford",  # Regulatory genomics, chromatin biology
        "Raluca Gordan",  # Regulatory genomics, transcription factor binding
        "Amy Schmid",  # Systems biology, gene regulation
        "Cliburn Chan",  # Computational immunology, Bayesian methods
    ],

    "Yale Computational Biology": [
        "Mark Gerstein",  # Computational genomics, biomedical informatics (Co-Director)
        "Steven Kleinstein",  # Computational immunology, systems biology (Co-Director)
        "Smita Krishnaswamy",  # Machine learning, single-cell analysis, data geometry
        "David van Dijk",  # Machine learning, single-cell analysis, drug discovery
        "Hongyu Zhao",  # Statistical genetics, genomics (Biostatistics)
        "Matthew Weirauch",  # Regulatory genomics, transcription factors
        "Jesse Rinehart",  # Systems biology, proteomics
    ],

    "Cornell Computational Biology": [
        "Iwijn De Vlaminck",  # Single-cell genomics, organ transplantation
        "Andrew Clark",  # Population genomics, Drosophila genetics
        "Philipp Messer",  # Population genetics, evolutionary genomics
        "Adam Siepel",  # Evolutionary genomics, regulatory genomics
        "Haiyuan Yu",  # Systems biology, protein interaction networks
        "Olivier Elemento",  # Cancer genomics, precision medicine (Weill Cornell)
        "Christopher Mason",  # Genomics, metagenomics, space biology (Weill Cornell)
    ],

    "UW Genome Sciences": [
        "Jay Shendure",  # Genomic technologies, single-cell genomics, synthetic biology
        "Cole Trapnell",  # Single-cell genomics, developmental biology, RNA biology
        "David Baker",  # Protein design, structural biology (Nobel Laureate 2024)
        "William Noble",  # Machine learning, chromatin biology, mass spectrometry
        "Elhanan Borenstein",  # Systems biology, microbiome, metabolic modeling
        "Christine Queitsch",  # Quantitative genetics, evolutionary genomics
        "Harmit Malik",  # Evolutionary genomics, genetic conflict
    ],

    "Harvard Bioinformatics": [
        "Peter Park",  # Statistical genomics, cancer genomics (BIG Director)
        "Curtis Huttenhower",  # Computational metagenomics, microbiome
        "Rafael Irizarry",  # Statistical genomics, data science
        "John Quackenbush",  # Systems biology, network biology (Biostat Chair)
        "Jun Liu",  # Statistical genetics, Bayesian methods (Statistics)
        "Shamil Sunyaev",  # Population genetics, variant interpretation
        "Chris Sander",  # Cancer genomics, systems biology
        "Maha Farhat",  # Infectious disease genomics, drug resistance (BIG Assoc Dir)
    ],

    "Princeton Quantitative & Computational Biology": [
        "Ned Wingreen",  # Systems biology, bacterial systems (Director)
        "Olga Troyanskaya",  # Machine learning, functional genomics, gene networks
        "Mona Singh",  # Computational structural biology, protein networks
        "Ben Raphael",  # Cancer genomics, algorithms, structural variation
        "Jared Toettcher",  # Synthetic biology, optogenetics, cell signaling
        "Joshua Rabinowitz",  # Metabolomics, systems biology, cancer metabolism
        "Stanislav Shvartsman",  # Developmental systems biology, morphogenesis
        "Coleen Murphy",  # Genomics of aging, C. elegans
    ],

    "UMich Computational Medicine": [
        "Alexey Nesvizhskii",  # Proteomics, mass spectrometry, systems biology
        "Yuanfang Guan",  # Machine learning, functional genomics, gene networks
        "Jun Li",  # Bioinformatics, genomics, single-cell analysis
        "Kayvan Najarian",  # Medical informatics, AI for healthcare
        "Maureen Sartor",  # Bioinformatics, genomics, cancer
        "Hui Jiang",  # Epigenomics, chromatin biology, statistical methods
        "Sebastian Zoellner",  # Population genetics, statistical genetics
    ],

    "Johns Hopkins Computational Genomics": [
        "Steven Salzberg",  # Genome assembly, transcriptomics, algorithms
        "Mihaela Pertea",  # Transcriptome assembly, gene annotation, computational genomics
        "Stephanie Hicks",  # Single-cell genomics, spatial transcriptomics (Biostatistics)
        "Kasper Hansen",  # Epigenomics, DNA methylation, statistical genomics (Biostatistics)
        "Jeff Leek",  # Data science, genomics, reproducibility (Biostatistics)
        "Jean Fan",  # Spatial transcriptomics, single-cell analysis, machine learning
        "Donald Geman",  # Statistical methods, image analysis, machine learning (Applied Math)
    ],

    "UCLA Bioinformatics": [
        "Eleazar Eskin",  # Statistical genetics, population genetics, privacy
        "Sriram Sankararaman",  # Statistical genetics, population genetics, ancient DNA
        "Eran Halperin",  # Algorithms, privacy, statistical genetics
        "Jason Ernst",  # Epigenomics, chromatin states, regulatory genomics
        "Steve Horvath",  # Epigenetic aging, DNA methylation
    ],
}
