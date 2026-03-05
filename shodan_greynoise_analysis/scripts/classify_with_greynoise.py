# classify_with_greynoise.py - placeholder: simulates GreyNoise classification.
import csv
from pathlib import Path
import random
def simulate_greynoise(ip):
    choices = [
        ('benign','Benign scanner'),
        ('malicious','Malware'),
        ('unknown','Unknown/Unclassified'),
        ('targeted','Targeted attacker')
    ]
    return random.choice(choices)
if __name__ == "__main__":
    base = Path(__file__).parent.parent
    import pandas as pd
    df = pd.read_csv(base / 'data' / 'shodan_results.csv')
    out_rows = []
    for _,row in df.iterrows():
        cls, name = simulate_greynoise(row['ip'])
        out_rows.append({
            'ip': row['ip'],
            'country': row['country'],
            'ports': row['ports'],
            'org': row['org'],
            'hostnames': row['hostnames'],
            'classification': cls,
            'gn_name': name
        })
    pd.DataFrame(out_rows).to_csv(base / 'data' / 'analyzed_ips.csv', index=False)
    print('Wrote simulated GreyNoise classifications to data/analyzed_ips.csv')
