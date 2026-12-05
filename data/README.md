# Data

Download the four reference assemblies using [NCBI Datasets](https://www.ncbi.nlm.nih.gov/datasets/docs/v2/how-tos/genomes/download-genome/). With the NCBI Datasets command-line program installed, run this from the repository root:

```powershell
datasets download genome accession GCF_000005845.2 GCF_000009045.1 GCF_000006765.1 GCF_000195955.2 --include genome,cds --filename data/genomes.zip
Expand-Archive -Path data/genomes.zip -DestinationPath data -Force
```
If running the NCBI Datasets executable directly from
the project folder on Windows, replace `datasets`
with `.\datasets.exe`.

Alternatively, search for each accession on NCBI Datasets and download the genome and CDS FASTA files. Preserve the folder structure `data/ncbi_dataset/data/<accession>/`.

Raw sequences are not tracked in Git. Keep the downloaded assembly metadata locally and record the download date when running the analysis.

## Data Acquisition

- Source: NCBI RefSeq
- Download date: December 5, 2026
- Number of reference genomes: 4
- File format: FASTA (.fna)
- Data types: Complete genomes and annotated coding sequences
