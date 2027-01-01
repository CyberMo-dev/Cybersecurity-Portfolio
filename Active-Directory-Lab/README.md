
# Active Directory Security Lab

## Overview

This project documents my hands-on learning and security testing of an intentionally vulnerable Active Directory environment.

The goal is to understand common Active Directory vulnerabilities, how attackers exploit them, their security impact, and how system administrators can remediate them.

## Lab Environment

- **Attacker:** Kali Linux
- **Domain Controller:** Windows Server 2022
- **Workstation:** Windows 10
- **Virtualization:** VirtualBox
- **Domain:** `lab.local`
- **Lab:** WaterExecution vulnerable-AD-plus

## Attacks and Findings

| Attack | Status |
|---|---|
| Network Enumeration | Completed |  
| LDAP Enumeration | Completed |
| Password Spraying | Completed |
| AS-REP Roasting | Completed |
| Kerberoasting | Completed |
| BloodHound Analysis | Completed |
| ACL / ACE Abuse | In Progress |
| Shadow Credentials | Completed |
| Kerberos Authentication | Completed |
| Pass-The-Hash | Completed |
| Write-Owner | Completed |
| DCSync | Completed |
| Golden Ticket | Completed |
| Remediation | Not Started |

## Documentation

#### Each attack will include:

- **Objective:** What I wanted to investigate.
- **Enumeration:** Tools and commands used to identify the vulnerability.
- **Vulnerability:** What was misconfigured and why it matters.
- **Exploitation:** Steps performed in the lab and the results.
- **Impact:** What an attacker could potentially achieve.
- **Remediation:** How to fix the vulnerability.
- **Verification:** How to confirm the fix works.
- **Evidence:** Screenshots and relevant findings.
- **Lessons Learned:** What I understood from the exercise.

## Remediation

After completing each attack, I will investigate the appropriate security controls, apply remediation in the lab, and verify that the vulnerability has been addressed.

## Disclaimer

All testing is performed in an isolated, intentionally vulnerable lab for educational purposes. No real organizations or systems are targeted.
