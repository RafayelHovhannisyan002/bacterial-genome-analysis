# Bacterial genome analysis

This project compares nucleotide composition in four bacterial reference genomes and examines how GC content varies across the three positions of coding triplets.

## Question

Do bacteria with higher genomic GC content also have higher GC content at the third position of coding triplets?

I expect the third position to show substantial variation because some substitutions at this position do not change the encoded amino acid.

## Data

| Organism | RefSeq assembly |
| --- | --- |
| Escherichia coli K-12 MG1655 | GCF_000005845.2 |
| Bacillus subtilis 168 | GCF_000009045.1 |
| Pseudomonas aeruginosa PAO1 | GCF_000006765.1 |
| Mycobacterium tuberculosis H37Rv | GCF_000195955.2 |

See [data instructions](data/README.md) for downloading FASTA files from NCBI.

## Running the analysis

From the repository root, after downloading the data:

```powershell
py -m pip install -r requirements.txt
py genome_analysis.py
py codon_analysis.py
```

The scripts produce CSV tables in `results/` and plots in `figures/`.

## Methods

Genome GC content is calculated as (G + C) / (A + T + G + C) × 100. Ambiguous bases are counted separately. Coding sequence GC is calculated separately for each triplet position using annotated CDS records. Records with ambiguous bases, non-triplet lengths, or missing terminal stop codons are excluded, as are the first and last triplets of retained records. The estimates are pooled across coding sequences, weighting longer sequences more heavily.

## Results

Pending analysis of the downloaded reference genomes. No empirical results are included yet.

## Limitations

Only one reference strain represents each species. The comparison is descriptive and does not establish causation. GC at the third position is not equivalent to synonymous codon preference, since some third-position changes alter amino acids. The CDS filtering is a simple heuristic and does not validate every annotation exception. Differences in annotation, evolutionary history and amino acid composition may affect the results.

## References

- [NCBI Datasets](https://www.ncbi.nlm.nih.gov/datasets/)
- [Biopython tutorial](https://biopython.org/docs/latest/Tutorial/)
