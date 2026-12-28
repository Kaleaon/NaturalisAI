# How to Contribute to the AKG

Thank you for your interest in contributing to the Animal Kingdom Knowledge Graph! To ensure data quality and consistency, please follow these steps:

1.  **Upload Raw Data**: Upload your large data files (e.g., genomes, 3D scans, images) to a stable, public repository (e.g., NCBI GenBank, Zenodo, Dryad). You must have a persistent URL or DOI for each file.

2.  **Fork and Clone**: Fork the `akg-framework` repository to your own GitHub account and clone it to your local machine.

3.  **Update Manifests**: Add a new entry for each of your data files to the appropriate manifest file in the `/data_manifests` directory. Ensure your entry conforms to the required data schema located in `/schemas`.

4.  **Submit a Pull Request**: Push your changes to your fork and open a pull request to the main `akg-framework` repository. Our automated validation system will check your submission for errors.

5.  **Review Process**: A project curator will review your passed submission and merge it into the main branch. Your data is now part of the AKG!
