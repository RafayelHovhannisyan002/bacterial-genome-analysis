from pathlib import Path
from collections import Counter
from Bio import SeqIO
import pandas as pd
import matplotlib.pyplot as plt
from organisms import organisms


def analyze_genome(path):
    counts = Counter()
    for record in SeqIO.parse(path, 'fasta'):
        counts.update(str(record.seq).upper())
    total = sum(counts[b] for b in 'ATGC')
    if not total:
        raise ValueError(f'No standard DNA bases in {path}')
    return {'genome_length': sum(counts.values()),
            'ambiguous_bases': sum(counts.values()) - total,
            **{b: counts[b] for b in 'ATGC'},
            'GC_percent': 100 * (counts['G'] + counts['C']) / total}


def main():
    rows = []
    for name, accession in organisms.items():
        folder = Path('data/ncbi_dataset/data') / accession
        files = list(folder.glob('GCF_*_genomic.fna'))
        if len(files) != 1:
            raise FileNotFoundError(f'Expected one genomic FASTA in {folder}. See data/README.md.')
        rows.append({'organism': name, 'accession': accession, **analyze_genome(files[0])})
    df = pd.DataFrame(rows)
    Path('results').mkdir(exist_ok=True)
    Path('figures').mkdir(exist_ok=True)
    df.to_csv('results/genome_composition.csv', index=False)
    print(df.to_string(index=False))
    df.plot.bar(x='organism', y='GC_percent', legend=False, rot=15)
    plt.ylabel('GC content (%)')
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig('figures/genome_gc.png', dpi=180)
    plt.close()


if __name__ == '__main__':
    main()
