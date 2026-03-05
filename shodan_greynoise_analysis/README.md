# Shodan + GreyNoise Scan Traffic Analysis (Simulated)

This project contains a simulated environment for Case Study 1: *Classifying Internet Scan Traffic Using Shodan and GreyNoise*.

**What you get**
- scripts/ : helper scripts to extract IPs, simulate Shodan and GreyNoise lookups, and generate a PDF report.
- data/ : sample firewall logs, extracted IPs, and CSV outputs.
- results/charts : generated charts.
- results/summary_report.pdf : final PDF report.
- requirements.txt : Python requirements.

**Notes**
- This environment simulates Shodan and GreyNoise responses to keep it runnable offline. Replace the simulation functions in `analyze_with_shodan.py` and `classify_with_greynoise.py` with actual API calls using your keys for real data.
- To run the full simulated pipeline:
    ```bash
    python3 scripts/collect_ips.py
    python3 scripts/analyze_with_shodan.py
    python3 scripts/classify_with_greynoise.py
    python3 scripts/generate_report.py
    ```

Generated on: 2025-10-18T08:12:57.955336 UTC
