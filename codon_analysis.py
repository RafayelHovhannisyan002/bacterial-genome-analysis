from pathlib import Path
from collections import Counter
from Bio import SeqIO
import pandas as pd
import matplotlib.pyplot as plt
from organisms import organisms


def coding_gc(path):
    positions = [Counter(), Counter(), Counter()]
    used = skipped = 0
    for record in SeqIO.parse(path, 'fasta'):
        seq = str(record.seq).upper()
        # Skip incomplete or ambiguous coding sequences.
        if len(seq) < 6 or len(seq) % 3 or set(seq) - set('ATGC'):
            skipped += 1
            continue
        if seq[-3:] not in ('TAA', 'TAG', 'TGA'):
            skipped += 1
            continue
        # Exclude first and last codons from composition estimates.
        seq = seq[3:-3]
        if not seq:
            skipped += 1
            continue
        for i in range(3):
            positions[i].update(seq[i::3])
        used += 1
    if not used:
        raise ValueError(f'No usable coding sequences in {path}')
    row = {'CDS_used': used, 'CDS_skipped': skipped}
    for i, counts in enumerate(positions, 1):
        row[f'GC{i}_percent'] = 100 * (counts['G'] + counts['C']) / sum(counts.values())
    return row


def main():
    rows = []
    for name, accession in organisms.items():
        path = Path('data/ncbi_dataset/data') / accession / 'cds_from_genomic.fna'
        rows.append({'organism': name, 'accession': accession, **coding_gc(path)})
    df = pd.DataFrame(rows)
    Path('results').mkdir(exist_ok=True)
    Path('figures').mkdir(exist_ok=True)
    df.to_csv('results/coding_composition.csv', index=False)
    print(df.to_string(index=False))
    df.plot.bar(x='organism', y=['GC1_percent', 'GC2_percent', 'GC3_percent'], rot=15)
    plt.ylabel('GC content (%)')
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig('figures/coding_gc.png', dpi=180)
    plt.close()


if __name__ == '__main__':
    main()
