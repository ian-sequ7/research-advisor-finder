"""
Biomedical Engineering Faculty at Top US Programs
Focus: Medical devices, tissue engineering, neural engineering, biomechanics,
medical imaging, drug delivery, regenerative medicine

Compiled: January 2026
Research areas span from molecular/cellular engineering to clinical translation
"""

BME_FACULTY = {
    "Johns Hopkins BME": [
        "Jennifer Elisseeff",  # Tissue engineering, regenerative medicine, biomaterials
        "Konstantinos Konstantopoulos",  # Cancer metastasis, mechanobiology
        "Hai-Quan Mao",  # Drug delivery, biomaterials
        "Jordan Green",  # Gene therapy, nanomedicine
        "Sharon Gerecht",  # Vascular biology, tissue engineering
        "Rebecca Schulman",  # DNA nanotechnology, molecular programming
        "Ishan Barman",  # Biophotonics, medical diagnostics
        "Warren Grayson",  # Stem cells, tissue engineering
        "Michael Miller",  # Medical imaging, computational anatomy
        "Aleksander Popel",  # Systems biology, angiogenesis
    ],

    "MIT Biological Engineering": [
        "Linda Griffith",  # Tissue engineering, gynepathology, organs-on-chips
        "Douglas Lauffenburger",  # Systems biology, cell engineering
        "Sangeeta Bhatia",  # Tissue engineering, nanotechnology
        "Robert Langer",  # Drug delivery, biomaterials (also ChemE)
        "Bryan Bryson",  # Immunoengineering, infectious diseases
        "J. Christopher Love",  # Single-cell analysis, immunology
        "Katharina Ribbeck",  # Mucus biophysics, infection
        "Forest White",  # Systems biology, cancer signaling
        "Darrell Irvine",  # Biomaterials, immunotherapy
        "Alan Jasanoff",  # Molecular imaging, neural engineering
    ],

    "Duke BME": [
        "Nenad Bursac",  # Cardiac tissue engineering, muscle regeneration
        "Charles Gersbach",  # Genome engineering, gene therapy
        "Jennifer West",  # Biomaterials, drug delivery, immunotherapy
        "Ashutosh Chilkoti",  # Biomaterials, drug delivery
        "Fan Yuan",  # Drug delivery, tumor biology
        "Craig Henriquez",  # Computational neuroscience, cardiac electrophysiology
        "Joseph Izatt",  # Optical coherence tomography, imaging
        "Adam Wax",  # Biophotonics, optical diagnostics
        "Kathryn Nightingale",  # Ultrasound imaging, elastography
        "Warren Grill",  # Neural engineering, neuromodulation
        "Jonathan Viventi",  # Neural interfaces, flexible electronics
    ],

    "Stanford Bioengineering": [
        "Jennifer Cochran",  # Protein engineering, cancer therapeutics
        "Sarah Heilshorn",  # Biomaterials, tissue engineering
        "Ellen Kuhl",  # Computational biomechanics, cardiovascular
        "Russ Altman",  # Biomedical informatics, pharmacogenomics
        "Parag Mallick",  # Proteomics, cancer diagnostics
        "Karl Deisseroth",  # Optogenetics, neural circuits
        "Polly Fordyce",  # Microfluidics, protein-DNA interactions
        "Kwabena Boahen",  # Neuromorphic engineering
        "Mark Skylar-Scott",  # Biofabrication, tissue engineering
    ],

    "Georgia Tech/Emory BME": [
        "Johnna Temenoff",  # Tissue engineering, regenerative medicine
        "Robert Guldberg",  # Orthopaedic tissue engineering, biomechanics
        "Manu Platt",  # Vascular biology, proteolysis
        "Gang Bao",  # Nanomedicine, gene editing
        "Vahid Serpooshan",  # Cardiac tissue engineering
        "Hang Lu",  # Microfluidics, systems biology
        "Shu Jia",  # Super-resolution microscopy
        "Gabriel Kwong",  # Synthetic biomarkers, diagnostics
        "W. Robert Taylor",  # Vascular biology, atherosclerosis
    ],

    "UC San Diego Bioengineering": [
        "Adam Engler",  # Mechanobiology, stem cell engineering
        "Karen Christman",  # Biomaterials, cardiac regeneration
        "Andrew McCulloch",  # Computational cardiac modeling
        "Gert Cauwenberghs",  # Neural prosthetics, brain-machine interfaces
        "David Kleinfeld",  # Neural circuits, brain imaging
        "Michael Heller",  # Nanotechnology, diagnostics
        "Kun Zhang",  # Single-cell genomics, spatial omics
        "Prashant Mali",  # Genome engineering, synthetic biology
    ],

    "UC Berkeley Bioengineering": [
        "Amy Herr",  # Microfluidics, single-cell proteomics
        "Luke Lee",  # Microfluidics, lab-on-a-chip
        "David Schaffer",  # Gene therapy, stem cell engineering
        "Sanjay Kumar",  # Cancer mechanobiology, brain cancer
        "Kevin Healy",  # Stem cells, cardiac tissue engineering
        "Aaron Streets",  # Single-cell genomics, microfluidics
        "Niren Murthy",  # Drug delivery, biomaterials
        "Michel Maharbiz",  # Neural dust, bioelectronics
    ],

    "University of Michigan BME": [
        "Jan Stegemann",  # Tissue engineering, biomaterials
        "Jennifer Linderman",  # Systems biology, immunology
        "Joseph Bull",  # Biofluid mechanics, drug delivery
        "Joerg Lahann",  # Biomaterials, nanomedicine
        "Lonnie Shea",  # Immunoengineering, biomaterials
        "Ariella Shikanov",  # Reproductive tissue engineering
    ],

    "UPenn Bioengineering": [
        "Rebecca Wells",  # Mechanobiology, fibrosis
        "Dennis Discher",  # Cell mechanics, synthetic cells
        "Vivek Shenoy",  # Computational biomechanics, mechanobiology
        "Michael Mitchell",  # Nanomedicine, drug delivery
        "Danielle Bassett",  # Network neuroscience, brain dynamics
        "Yale Cohen",  # Neural engineering, auditory processing
        "Konrad Kording",  # Computational neuroscience, motor control
        "Andrew Tsourkas",  # Molecular imaging, nanotechnology
        "David Meaney",  # Neural injury, tissue mechanics
    ],

    "Northwestern BME": [
        "Guillermo Ameer",  # Regenerative engineering, biomaterials
        "Samuel Stupp",  # Supramolecular biomaterials, regenerative medicine
        "Shelly Sakiyama-Elbert",  # Biomaterials, neural tissue engineering
        "Ramille Shah",  # 3D bioprinting, biomanufacturing
        "Evan Scott",  # Nanomedicine, immunotherapy
        "Vadim Backman",  # Biophotonics, cancer detection
        "Todd Parrish",  # MRI, neuroimaging
    ],

    "Boston University BME": [
        "Muhammad Zaman",  # Global health, antimicrobial resistance
        "Joyce Wong",  # Biomaterials, cardiovascular devices
        "Catherine Klapperich",  # Diagnostics, global health
        "James Collins",  # Synthetic biology, systems biology
        "Thomas Bifano",  # Optical devices, adaptive optics
        "Mark Grinstaff",  # Biomaterials, drug delivery
        "Christopher Chen",  # Tissue engineering, mechanobiology
        "Darren Roblyer",  # Optical imaging, cancer detection
    ],

    "Rice Bioengineering": [
        "Antonios Mikos",  # Tissue engineering, biomaterials
        "Jane Grande-Allen",  # Cardiovascular biomechanics, heart valves
        "Michael Diehl",  # Synthetic biology, nanomedicine
        "Jacob Robinson",  # Neural interfaces, magnetic nanomaterials
        "Omid Veiseh",  # Biomaterials, diabetes, immunotherapy
        "Rafael Verduzco",  # Polymeric biomaterials
        "Jerzy Szablowski",  # Blood-brain barrier, drug delivery
        "Aryeh Warmflash",  # Developmental biology, synthetic embryology
    ],

    "UW Bioengineering": [
        "Cole DeForest",  # Biomaterials, photochemistry, 3D culture
        "Jennifer Davis",  # Cardiac regeneration, fibrosis
        "Michael Regnier",  # Cardiac physiology, muscle mechanics
        "Amy Orsborn",  # Neural engineering, brain-machine interfaces
        "Kelly Stevens",  # Organ-on-chip, vascularization
        "Daniel Ratner",  # Surface chemistry, biomaterials
        "Paul Campagnola",  # Nonlinear optical imaging, collagen
        "Nathan Sniadecki",  # Cell mechanics, biomechanics
    ],

    "Caltech Bioengineering": [
        "Michael Elowitz",  # Synthetic biology, systems biology
        "Richard Murray",  # Systems biology, biomolecular circuits
        "Pamela Bjorkman",  # Structural immunology, viral entry
        "Viviana Gradinaru",  # Optogenetics, gene therapy
        "David Anderson",  # Neurobiology, emotion circuits
        "Lulu Qian",  # DNA computing, molecular programming
    ],

    "Columbia BME": [
        "Gordana Vunjak-Novakovic",  # Tissue engineering, organ regeneration
        "Kam Leong",  # Gene therapy, biomaterials
        "Samuel Sia",  # Microfluidics, global health diagnostics
        "Elisa Konofagou",  # Ultrasound imaging, drug delivery
        "Andrew Laine",  # Medical imaging, image processing
        "Harris Wang",  # Synthetic biology, genome engineering
        "Christine Hendon",  # Optical imaging, cardiac imaging
        "Elizabeth Hillman",  # Neural imaging, optical techniques
    ],
}
