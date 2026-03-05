# Internet Scan Traffic Classification & Response Policy

## Purpose
This policy describes procedures to collect, analyze, classify, and respond to scan traffic using Shodan and GreyNoise (or equivalent tools).

## Scope
Applies to network operations and security personnel analyzing inbound scanning activity.

## Procedure
1. Collect inbound IPs from firewall and honeypot logs weekly into a central CSV.
2. Enrich IPs using Shodan (services, hostnames, org, country) and GreyNoise (classification).
3. Classify actions into: benign, malicious, targeted, or unknown.
4. Update SIEM dashboards and block malicious IPs where appropriate.

## Response
- Benign: monitor or whitelist.
- Malicious: block and investigate, submit IOC to threat intel platforms.
- Targeted: escalate to incident response team and perform deeper analysis.

## Privacy & Ethics
Sanitize logs before sharing externally. Do not release attacker payloads or PII without legal review.
