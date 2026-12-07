"""Book structure for microBiology Notes, mapped to the AP Assistant Professor (Microbiology, code 41) syllabus.

SYLLABUS: every topic in the official syllabus, by unit, with an ID.
PARTS: parts -> chapters -> sections. Each section lists the syllabus IDs it covers;
an empty list means the section goes beyond the syllabus.
"""

UNITS = {
    "I": "Basics of Microbiology", "II": "Immunology", "III": "Medical Microbiology",
    "IV": "Molecular Biology", "V": "Virology", "VI": "Genetic Engineering",
    "VII": "Industrial Microbiology", "VIII": "Microbiology of Foods", "IX": "Environmental Microbiology",
    "X": "Molecular and Immuno Diagnostics", "XI": "Agricultural Microbiology", "XII": "Genomics and Proteomics",
}

SYLLABUS = {
    # Unit I
    "I.1": "History of microbiology",
    "I.2": "Basis for classification of bacteria: morphological, biochemical, metabolic and molecular criteria",
    "I.3": "Major taxonomical groups of bacteria",
    "I.4": "General properties of fungi",
    "I.5": "Mycoplasma (PPLO)",
    "I.6": "Rickettsia",
    "I.7": "Chlamydia",
    "I.8": "Actinomycetes",
    "I.9": "Archaebacteria (extremophiles)",
    "I.10": "Microalgae",
    "I.11": "Sterilization and disinfection: physical and chemical methods",
    "I.12": "Mode of action of disinfectants",
    "I.13": "Methods of testing disinfectants",
    "I.14": "Isolation of pure cultures",
    "I.15": "Cultivation of aerobic and anaerobic microbes",
    "I.16": "Media for growth of bacteria, fungi and algae",
    "I.17": "Preservation and maintenance of cultures",
    "I.18": "Identification of bacteria: biochemical, serological and molecular methods",
    "I.19": "Nutritional groups of bacteria (autotrophy and heterotrophy)",
    "I.20": "Nutritional mutants (auxotrophs) and their applications in metabolic studies",
    "I.21": "Carbon assimilation in bacteria",
    "I.22": "Physical and chemical factors influencing growth",
    "I.23": "Batch, synchronous and continuous culture methods",
    "I.24": "Bacterial growth curve",
    "I.25": "Methods for estimation of bacterial growth",
    # Unit II
    "II.1": "Types, structure and properties of antibodies",
    "II.2": "Affinity and avidity of antibodies",
    "II.3": "Cell types in cell-mediated immunity; cell-mediated effector functions",
    "II.4": "Origin, biology and maturation of B and T lymphocytes (T-dependent and T-independent)",
    "II.5": "Immune response genes; structure and function of MHC antigens",
    "II.6": "Role of MHC in controlling the T-cell response; MHC restriction",
    "II.7": "Triggering of the immune response",
    "II.8": "Antigen processing and presentation",
    "II.9": "Activation and differentiation of B and T cells",
    "II.10": "B and T cell receptors",
    "II.11": "Humoral and cell-mediated immune responses; primary and secondary responses",
    "II.12": "Clonal selection theory",
    "II.13": "Cytokines and their role in immune regulation",
    "II.14": "Antigen-antibody interactions: agglutination, precipitation, complement fixation, neutralization",
    "II.15": "Hypersensitivity: type I (anaphylactic), type II (cytotoxic), type III (immune complex), type IV (DTH)",
    "II.16": "Immunological tolerance and tolerance induction",
    # Unit III
    "III.1": "Specimen collection, handling and processing; isolation and identification from urine, blood, CSF, sputum, faeces, wound/pus and genital swabs",
    "III.2": "Nosocomial, water-borne and air-borne infections",
    "III.3": "Staphylococci", "III.4": "Streptococci", "III.5": "Neisseriae", "III.6": "Corynebacterium",
    "III.7": "Bacillus", "III.8": "Clostridium", "III.9": "Mycobacterium", "III.10": "Salmonella",
    "III.11": "Shigella", "III.12": "Escherichia", "III.13": "Pseudomonas", "III.14": "Treponema pallidum",
    "III.15": "Antibacterial agents: inhibitors of cell wall, protein and nucleic acid synthesis",
    "III.16": "Antifungal, antiviral and antiparasitic agents",
    "III.17": "Antimicrobial sensitivity tests",
    "III.18": "Antimicrobial resistance",
    # Unit IV
    "IV.1": "Transformation, transduction and conjugation",
    "IV.2": "Mapping the bacterial chromosome by transformation, conjugation and transduction",
    "IV.3": "DNA replication: mechanism and enzymology",
    "IV.4": "Transcription: factors and machinery, RNA polymerases, mechanism, inhibitors",
    "IV.5": "Post-transcriptional modifications: capping, splicing, polyadenylation, RNA processing and editing",
    "IV.6": "Structure and function of different types of RNA; RNA transport",
    "IV.7": "Control of gene expression at transcription and translation level; regulation in prokaryotes",
    "IV.8": "Genetic code",
    "IV.9": "Ribosome structure; aminoacyl-tRNA synthetases",
    "IV.10": "Mechanism of protein synthesis; translational proofreading; inhibitors of protein synthesis",
    "IV.11": "Post-translational modifications",
    "IV.12": "Protein localization and translocation: signal peptide, signal hypothesis, protein trafficking",
    # Unit V
    "V.1": "Properties and classification of RNA and DNA viruses",
    "V.2": "Principles of virus structure",
    "V.3": "Replication of RNA and DNA viruses",
    "V.4": "Plant viruses: ultrastructure of TMV and CMV; TMV-cell interaction and growth cycle",
    "V.5": "Animal virus-cell interactions",
    "V.6": "Ultrastructure of influenza, SV40 and vaccinia viruses",
    "V.7": "Growth cycles of adenovirus, influenza, hepatitis B and vaccinia",
    "V.8": "Retroviral multiplication; cancer viruses (RSV) and adeno-associated virus",
    "V.9": "Methods of viral diagnosis; development of viral diagnostic kits",
    "V.10": "Viral vaccines and antiviral chemotherapeutic agents",
    "V.11": "Interferons: induction, types, functions and therapeutic use",
    # Unit VI
    "VI.1": "Core techniques of gene manipulation; generation of DNA fragments",
    "VI.2": "Isolation and purification of RNA and DNA (genomic and plasmid)",
    "VI.3": "Construction of cDNA and genomic libraries",
    "VI.4": "Introduction of cloned genes into hosts",
    "VI.5": "Screening and detection of recombinant clones: genetic and immunochemical methods",
    "VI.6": "Expression of cloned genes in prokaryotes; factors; problems of heterologous expression",
    "VI.7": "Antisense technology and gene silencing",
    "VI.8": "Applications of recombinant DNA technology in biology, agriculture and medicine",
    # Unit VII
    "VII.1": "Types of fermentation: surface, solid-state, submerged, batch, fed-batch, continuous",
    "VII.2": "Scale-up of fermentation",
    "VII.3": "Processing of intracellular and extracellular products",
    "VII.4": "Cell disruption: mechanical and non-mechanical",
    "VII.5": "Enrichment: precipitation (salts, solvents, polymers), extractive separations, aqueous two-phase, counter-current and supercritical extraction",
    "VII.6": "Antibiotics (beta-lactams, tetracycline)",
    "VII.7": "Organic acids (citric, lactic)",
    "VII.8": "Amino acids (lysine, glutamic acid)",
    "VII.9": "Enzymes (amylases, proteases)",
    "VII.10": "Vitamins (B12, riboflavin)",
    "VII.11": "Alcohol, acetone and butanol",
    # Unit VIII
    "VIII.1": "Microbiology of foods; factors affecting microbial growth in food",
    "VIII.2": "Microorganisms in fermented foods and the food industry; economically important fermentation products",
    "VIII.3": "Food safety: importance; physical, chemical and biological factors; recent concerns",
    "VIII.4": "Preservation and spoilage of fish, poultry and meat",
    "VIII.5": "Preservation and spoilage of milk and dairy products",
    "VIII.6": "Preservation and spoilage of fruits and vegetables",
    "VIII.7": "Preservation and spoilage of cereals and cereal products",
    "VIII.8": "Canning and packaging of foods",
    # Unit IX
    "IX.1": "Bioleaching: organisms, chemistry, factors; copper, uranium and gold",
    "IX.2": "Bioremediation: ex situ and in situ, intrinsic and engineered; hazardous waste and heavy-metal sites",
    "IX.3": "Degradation of xenobiotics: oil slicks, detergents, plastics; recalcitrant pesticides (DDT)",
    "IX.4": "Biopolymers and the superbug",
    "IX.5": "Applications: replacing petrochemicals, reversing global warming",
    "IX.6": "Fate of engineered microorganisms in the environment",
    "IX.7": "Marine microbiology: biofilms; marine polysaccharides and their applications",
    "IX.8": "Biofouling and corrosion: organisms, problems, antifouling paints, biotechnological control, aerobic and anaerobic corrosion",
    # Unit X
    "X.1": "DNA fingerprinting and applications; detection of sequences at the gross level",
    "X.2": "SNPs and their importance; forensic applications of VNTRs",
    "X.3": "RFLP, RAPD and AFLP",
    "X.4": "In vitro mutagenesis, deletion techniques and signature-tagged mutagenesis",
    "X.5": "Southern and Western blot diagnostics",
    "X.6": "RNA interference, siRNA and microRNA; gene silencing and its applications",
    "X.7": "Suicide gene therapy, gene replacement, gene targeting; gene therapy and its applications",
    "X.8": "Immunoelectrophoresis and rocket immunoelectrophoresis",
    "X.9": "RIA, ELISA (principle, methodology, applications) and immunoblotting",
    "X.10": "Flow cytometry and FACS",
    "X.11": "Polyclonal and monoclonal antibodies: production and diagnostic applications",
    # Unit XI
    "XI.1": "Genetic engineering for crop productivity: photosynthesis, nitrogen fixation, nutrient uptake",
    "XI.2": "Genetic engineering for biotic stress tolerance: insects, fungi, bacteria, viruses, weeds",
    "XI.3": "Genetic engineering for abiotic stress tolerance: drought, flooding, salt, temperature",
    "XI.4": "Genetic engineering for quality: proteins, lipids, carbohydrates, vitamins and minerals",
    "XI.5": "Green synthesis and characterization of metallic nanoparticles; structural analysis and agricultural applications",
    "XI.6": "Nanofertilizers",
    "XI.7": "Nanobiosensors in agriculture",
    "XI.8": "Nanoformulations for crop improvement",
    # Unit XII
    "XII.1": "Genomics, transcriptomics, proteomics, metabolomics and omic databases",
    "XII.2": "Sequencing: conventional, automated and next-generation; advantages and limitations",
    "XII.3": "PCR-dependent approaches: RFLP, AFLP, T-RFLP, ARDRA, RISA, DGGE/TGGE, real-time PCR",
    "XII.4": "PCR-independent amplification: multiple displacement amplification (MDA)",
    "XII.5": "Proteome, functional proteomics and metaproteome",
    "XII.6": "Proteomic tools: 2-DE, mass spectrometry (ESI-MS/MS), 2-DE/MS, ICAT, yeast two-hybrid, peptide fingerprinting",
    "XII.7": "Applications of omic technologies in bioprospecting",
}

B = []  # beyond the syllabus

PARTS = [
    ("Foundations", [
        ("History and Scope of Microbiology", [
            ("Discovery of microorganisms", ["I.1"]),
            ("Spontaneous generation and the germ theory", ["I.1"]),
            ("Koch's postulates and the golden age", ["I.1"]),
            ("From antibiotics to the molecular era", ["I.1"]),
            ("Branches and scope of microbiology", B)]),
        ("Microscopy and Staining", [
            ("Light microscopy", B), ("Electron microscopy", B),
            ("Simple, differential and special stains", B)]),
        ("Prokaryotic Cell Structure", [
            ("Size, shape and arrangement", B), ("Cell envelope of Gram-positive and Gram-negative bacteria", B),
            ("Appendages: flagella, pili and capsules", B), ("Inclusions and endospores", B)]),
    ]),
    ("Microbial Growth and Control", [
        ("Microbial Nutrition", [
            ("Nutritional groups: autotrophs and heterotrophs", ["I.19"]),
            ("Nutritional mutants (auxotrophs) and their uses", ["I.20"]),
            ("Nutrient uptake", B)]),
        ("Culture Media and Pure Cultures", [
            ("Media for bacteria, fungi and algae", ["I.16"]),
            ("Cultivation of aerobic and anaerobic microbes", ["I.15"]),
            ("Isolation of pure cultures", ["I.14"]),
            ("Preservation and maintenance of cultures", ["I.17"])]),
        ("Microbial Growth", [
            ("The bacterial growth curve", ["I.24"]),
            ("Batch, synchronous and continuous culture", ["I.23"]),
            ("Measuring microbial growth", ["I.25"]),
            ("Physical and chemical factors affecting growth", ["I.22"])]),
        ("Control of Microorganisms", [
            ("Sterilization: physical methods", ["I.11"]),
            ("Disinfection: chemical agents", ["I.11"]),
            ("Mode of action of disinfectants", ["I.12"]),
            ("Testing disinfectants", ["I.13"])]),
    ]),
    ("Microbial Metabolism", [
        ("Metabolism and Carbon Assimilation", [
            ("Energy metabolism: glycolysis, respiration and fermentation", B),
            ("Autotrophic CO2 fixation and carbon assimilation", ["I.21"]),
            ("Studying pathways with auxotrophs", ["I.20"])]),
    ]),
    ("Molecular Biology and Genetics", [
        ("DNA Replication", [
            ("Mechanism of replication", ["IV.3"]),
            ("Enzymology of replication", ["IV.3"])]),
        ("Transcription", [
            ("RNA polymerases and transcription factors", ["IV.4"]),
            ("Initiation, elongation and termination", ["IV.4"]),
            ("Inhibitors of transcription", ["IV.4"])]),
        ("RNA Processing and Types of RNA", [
            ("Capping, splicing and polyadenylation", ["IV.5"]),
            ("RNA processing and editing", ["IV.5"]),
            ("Structure and function of RNA types", ["IV.6"]),
            ("RNA transport", ["IV.6"])]),
        ("Translation and Protein Targeting", [
            ("The genetic code", ["IV.8"]),
            ("Ribosomes and aminoacyl-tRNA synthetases", ["IV.9"]),
            ("Mechanism of protein synthesis and proofreading", ["IV.10"]),
            ("Inhibitors of protein synthesis", ["IV.10"]),
            ("Post-translational modifications", ["IV.11"]),
            ("Signal peptides, the signal hypothesis and protein trafficking", ["IV.12"])]),
        ("Regulation of Gene Expression", [
            ("Operons and gene regulation in prokaryotes", ["IV.7"]),
            ("Control at the level of transcription", ["IV.7"]),
            ("Control at the level of translation", ["IV.7"])]),
        ("Bacterial Gene Transfer and Mapping", [
            ("Transformation", ["IV.1"]), ("Transduction", ["IV.1"]), ("Conjugation", ["IV.1"]),
            ("Mapping the bacterial chromosome", ["IV.2"])]),
    ]),
    ("Genetic Engineering and Omics", [
        ("Tools of Gene Manipulation", [
            ("Isolation and purification of DNA and RNA", ["VI.2"]),
            ("Restriction enzymes and generating DNA fragments", ["VI.1"]),
            ("Cloning vectors and core techniques", ["VI.1"])]),
        ("Gene Cloning and Libraries", [
            ("Genomic and cDNA libraries", ["VI.3"]),
            ("Introducing cloned genes into hosts", ["VI.4"]),
            ("Screening recombinant clones", ["VI.5"])]),
        ("Expression of Cloned Genes", [
            ("Expression in prokaryotes and factors affecting it", ["VI.6"]),
            ("Problems with heterologous expression", ["VI.6"]),
            ("Applications in biology, agriculture and medicine", ["VI.8"])]),
        ("PCR and Molecular Fingerprinting", [
            ("PCR and real-time PCR", ["XII.3"]),
            ("DNA fingerprinting, VNTRs and SNPs", ["X.1", "X.2"]),
            ("RFLP, RAPD and AFLP", ["X.3", "XII.3"]),
            ("Community profiling: T-RFLP, ARDRA, RISA and DGGE/TGGE", ["XII.3"]),
            ("PCR-independent amplification (MDA)", ["XII.4"])]),
        ("Mutagenesis, Blotting and Gene Silencing", [
            ("In vitro, deletion and signature-tagged mutagenesis", ["X.4"]),
            ("Southern and Western blots", ["X.5"]),
            ("Antisense technology", ["VI.7"]),
            ("RNA interference, siRNA and microRNA", ["X.6"])]),
        ("Gene Therapy", [
            ("Gene replacement and gene targeting", ["X.7"]),
            ("Suicide gene therapy", ["X.7"]),
            ("Applications and limitations of gene therapy", ["X.7"])]),
        ("Sequencing and Genomics", [
            ("Sanger and automated sequencing", ["XII.2"]),
            ("Next-generation sequencing", ["XII.2"]),
            ("Genomics, transcriptomics and metabolomics", ["XII.1"]),
            ("Omic databases", ["XII.1"])]),
        ("Proteomics", [
            ("Proteome, functional proteomics and metaproteome", ["XII.5", "XII.1"]),
            ("Two-dimensional electrophoresis and mass spectrometry", ["XII.6"]),
            ("ICAT, yeast two-hybrid and peptide mass fingerprinting", ["XII.6"]),
            ("Omics in bioprospecting", ["XII.7"])]),
    ]),
    ("Microbial Diversity", [
        ("Bacterial Taxonomy and Identification", [
            ("Basis of classification", ["I.2"]),
            ("Major taxonomic groups of bacteria", ["I.3"]),
            ("Biochemical identification", ["I.18"]),
            ("Serological and molecular identification", ["I.18"])]),
        ("Mycoplasma, Rickettsia, Chlamydia and Actinomycetes", [
            ("Mycoplasma (PPLO)", ["I.5"]), ("Rickettsia", ["I.6"]), ("Chlamydia", ["I.7"]),
            ("Actinomycetes", ["I.8"])]),
        ("Archaea and Extremophiles", [
            ("How archaea differ from bacteria", ["I.9"]),
            ("Extremophiles", ["I.9"])]),
        ("Fungi", [
            ("General properties of fungi", ["I.4"]),
            ("Classification of fungi", B)]),
        ("Microalgae and Protozoa", [
            ("Microalgae", ["I.10"]),
            ("Protozoa", B)]),
        ("Viruses: Structure, Classification and Replication", [
            ("General properties of viruses", ["V.1"]),
            ("Principles of virus structure", ["V.2"]),
            ("Classification of DNA and RNA viruses", ["V.1"]),
            ("Replication of DNA and RNA viruses", ["V.3"])]),
        ("Plant Viruses", [
            ("Tobacco mosaic virus", ["V.4"]),
            ("Cucumber mosaic virus", ["V.4"]),
            ("TMV-cell interaction and growth cycle", ["V.4"])]),
        ("Animal Viruses", [
            ("Animal virus-cell interactions", ["V.5"]),
            ("Influenza, SV40 and vaccinia: structure", ["V.6"]),
            ("Growth cycles: adenovirus, influenza, hepatitis B and vaccinia", ["V.7"]),
            ("Retroviruses, RSV and adeno-associated virus", ["V.8"])]),
    ]),
    ("Environmental and Marine Microbiology", [
        ("Microbial Ecology and Biogeochemical Cycles", [
            ("Microbial communities and habitats", B),
            ("Carbon, nitrogen, sulfur and phosphorus cycles", B)]),
        ("Bioleaching", [
            ("Microorganisms and chemistry of bioleaching", ["IX.1"]),
            ("Factors affecting bioleaching", ["IX.1"]),
            ("Leaching of copper, uranium and gold", ["IX.1"])]),
        ("Bioremediation and Xenobiotics", [
            ("In situ and ex situ bioremediation", ["IX.2"]),
            ("Hazardous waste and heavy-metal sites", ["IX.2"]),
            ("Degradation of oil, detergents, plastics and pesticides", ["IX.3"]),
            ("Biopolymers and the superbug", ["IX.4"]),
            ("Replacing petrochemicals and reversing global warming", ["IX.5"]),
            ("Fate of engineered microorganisms", ["IX.6"])]),
        ("Marine Microbiology, Biofouling and Corrosion", [
            ("Marine biofilms", ["IX.7"]),
            ("Marine polysaccharides and their applications", ["IX.7"]),
            ("Biofouling and antifouling", ["IX.8"]),
            ("Microbially induced corrosion", ["IX.8"])]),
    ]),
    ("Immunology", [
        ("Overview of the Immune System", [
            ("Innate and adaptive immunity", B),
            ("Cells and organs of the immune system", ["II.3"])]),
        ("Antibodies", [
            ("Structure of antibodies", ["II.1"]),
            ("Classes and properties of antibodies", ["II.1"]),
            ("Affinity and avidity", ["II.2"])]),
        ("Lymphocytes and Their Receptors", [
            ("Origin and maturation of B cells", ["II.4"]),
            ("Origin and maturation of T cells", ["II.4"]),
            ("B-cell and T-cell receptors", ["II.10"])]),
        ("MHC and Antigen Presentation", [
            ("Immune response genes and MHC structure", ["II.5"]),
            ("Antigen processing and presentation", ["II.8"]),
            ("MHC restriction and control of T-cell responses", ["II.6"])]),
        ("Immune Responses", [
            ("Triggering the immune response", ["II.7"]),
            ("Activation and differentiation of B and T cells", ["II.9"]),
            ("Humoral immunity, and T-dependent and T-independent antigens", ["II.11", "II.4"]),
            ("Cell-mediated immunity and effector functions", ["II.3", "II.11"]),
            ("Primary and secondary responses; clonal selection", ["II.11", "II.12"]),
            ("Cytokines and immune regulation", ["II.13"])]),
        ("Tolerance and Hypersensitivity", [
            ("Immunological tolerance and its induction", ["II.16"]),
            ("Type I hypersensitivity", ["II.15"]), ("Type II hypersensitivity", ["II.15"]),
            ("Type III hypersensitivity", ["II.15"]), ("Type IV hypersensitivity", ["II.15"])]),
        ("Antigen-Antibody Reactions", [
            ("Agglutination", ["II.14"]), ("Precipitation and immunoelectrophoresis", ["II.14", "X.8"]),
            ("Complement fixation", ["II.14"]), ("Neutralization", ["II.14"])]),
        ("Immunodiagnostics", [
            ("RIA and ELISA", ["X.9"]), ("Immunoblotting", ["X.9"]),
            ("Flow cytometry and FACS", ["X.10"]),
            ("Polyclonal and monoclonal antibodies", ["X.11"])]),
    ]),
    ("Medical Microbiology", [
        ("Clinical Specimens and Laboratory Diagnosis", [
            ("Collection, transport and processing of specimens", ["III.1"]),
            ("Urine and blood", ["III.1"]), ("CSF and sputum", ["III.1"]),
            ("Faeces, pus and genital swabs", ["III.1"])]),
        ("Epidemiology and Infections in the Community and Hospital", [
            ("Principles of epidemiology", B),
            ("Nosocomial infections", ["III.2"]),
            ("Water-borne infections", ["III.2"]), ("Air-borne infections", ["III.2"])]),
        ("Staphylococci and Streptococci", [
            ("Staphylococcus", ["III.3"]), ("Streptococcus", ["III.4"])]),
        ("Corynebacterium, Bacillus and Clostridium", [
            ("Corynebacterium", ["III.6"]), ("Bacillus", ["III.7"]), ("Clostridium", ["III.8"])]),
        ("Mycobacterium", [
            ("Mycobacterium tuberculosis", ["III.9"]), ("Mycobacterium leprae and other mycobacteria", ["III.9"])]),
        ("Gram-negative Bacteria and Spirochaetes", [
            ("Neisseria", ["III.5"]), ("Escherichia", ["III.12"]), ("Salmonella", ["III.10"]),
            ("Shigella", ["III.11"]), ("Pseudomonas", ["III.13"]), ("Treponema pallidum", ["III.14"])]),
        ("Antimicrobial Agents", [
            ("Inhibitors of cell-wall synthesis", ["III.15"]),
            ("Inhibitors of protein synthesis", ["III.15"]),
            ("Inhibitors of nucleic acid synthesis", ["III.15"]),
            ("Antifungal, antiviral and antiparasitic agents", ["III.16"])]),
        ("Antimicrobial Susceptibility and Resistance", [
            ("Antimicrobial susceptibility tests", ["III.17"]),
            ("Mechanisms of resistance", ["III.18"]),
            ("Spread and surveillance of resistance", ["III.18"])]),
        ("Viral Diagnosis, Vaccines and Antivirals", [
            ("Methods of viral diagnosis and diagnostic kits", ["V.9"]),
            ("Viral vaccines", ["V.10"]),
            ("Antiviral chemotherapy", ["V.10"]),
            ("Interferons", ["V.11"])]),
    ]),
    ("Food Microbiology", [
        ("Microbiology of Foods", [
            ("Factors affecting microbial growth in food", ["VIII.1"]),
            ("Fermented foods and the food industry", ["VIII.2"])]),
        ("Food Safety", [
            ("Importance of safe food", ["VIII.3"]),
            ("Physical, chemical and biological hazards", ["VIII.3"]),
            ("Recent concerns in food safety", ["VIII.3"])]),
        ("Food Spoilage and Preservation", [
            ("Principles of food preservation", ["VIII.4", "VIII.5", "VIII.6", "VIII.7"]),
            ("Fish, poultry and meat", ["VIII.4"]), ("Milk and dairy products", ["VIII.5"]),
            ("Fruits and vegetables", ["VIII.6"]), ("Cereals and cereal products", ["VIII.7"]),
            ("Canning and packaging", ["VIII.8"])]),
    ]),
    ("Industrial Microbiology", [
        ("Fermentation Technology", [
            ("Types of fermentation processes", ["VII.1"]),
            ("Scale-up of fermentation", ["VII.2"])]),
        ("Downstream Processing", [
            ("Intracellular and extracellular products", ["VII.3"]),
            ("Cell disruption", ["VII.4"]),
            ("Precipitation", ["VII.5"]),
            ("Extractive separations", ["VII.5"])]),
        ("Microbial Products", [
            ("Antibiotics: beta-lactams and tetracycline", ["VII.6"]),
            ("Organic acids: citric and lactic acid", ["VII.7"]),
            ("Amino acids: lysine and glutamic acid", ["VII.8"]),
            ("Enzymes: amylases and proteases", ["VII.9"]),
            ("Vitamins: B12 and riboflavin", ["VII.10"]),
            ("Alcohol, acetone and butanol", ["VII.11"])]),
    ]),
    ("Agricultural Microbiology and Nanobiotechnology", [
        ("Plant-Microbe Interactions and Biofertilizers", [
            ("Rhizosphere and nitrogen-fixing symbioses", B),
            ("Biofertilizers and biopesticides", B)]),
        ("Genetic Engineering of Crops", [
            ("Photosynthesis, nitrogen fixation and nutrient uptake", ["XI.1"]),
            ("Tolerance to biotic stress", ["XI.2"]),
            ("Tolerance to abiotic stress", ["XI.3"]),
            ("Improving nutritional quality", ["XI.4"])]),
        ("Nanobiotechnology in Agriculture", [
            ("Green synthesis of metallic nanoparticles", ["XI.5"]),
            ("Characterization and structural analysis", ["XI.5"]),
            ("Nanofertilizers", ["XI.6"]),
            ("Nanobiosensors", ["XI.7"]),
            ("Nanoformulations for crop improvement", ["XI.8"])]),
    ]),
]

APPENDICES = [
    ("Laboratory Techniques and Biosafety", [
        ("Aseptic technique", B), ("Biosafety levels and containment", B)]),
    ("Glossary", []),
]
