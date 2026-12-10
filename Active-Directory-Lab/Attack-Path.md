# Active Directory Security Assessment.

## 1. Lab Introduction

This project documents a hands-on security assessment of an intentionally vulnerable Active Directory environment.
The assessment focuses on identifying common Active Directory misconfigurations, investigating potential attack paths, and understanding security weaknesses and how it can be exploited
The project also explores the security impact of these vulnerabilities and the measures that can be implemented to remediate them.


## 2. Lab Environment

| Component | Details |
|---|---|
| Attacker Machine | Kali Linux |
| Domain Controller | Windows Server 2022 |
| Workstation | Windows 10 |
| Virtualization | VirtualBox |
| Domain | lab.local |
| Target IP | 192.168.1.204 |
| Lab | WaterExecution vulnerable-AD-plus |


## The main objective were to:
- Perform Netowrk and Active Directory Enumeration.
- Identify Exposed services and potential misconfiguration.
- Investigate weaknesses in domain accounts and authentication.
- Explore Active Directory attack techniques.
- Analyze domain relationships and privilege escalation paths.
- Understand security risks and investigate remediation methods.


# Tools used:

- Nmap
- LdapSearch
- Kerbrute
- NetExec
- Impacket
- Evil-Winrm
- Hashcat
- BloodHound
- SharpHound


## 5. Attack Path and Technical Findings

The following sections document the assessment chronologically, including the commands used, methodology, findings, security impact, and lessons learned.

### 5.1 Nmap Enumeration

#### Objective
The objective of this stage was to identify open ports and running services on the Domain Controller to understand which services were exposed and needed further investigation.

#### Tool Used:
- Nmap

#### Target:
- IP Address: 192.168.1.204
- Host: Windows Server 2022 (Domain Controller)

#### Methodology
I used nmap to scan Domain Controller and to identify accessible ports and running services.

The command used was:
```bash
nmap -sS -sV -sC -T4 192.168.1.204
```
- `-sS`: Performs a TCP SYN scan. Nmap sends SYN packets to identify open ports without completing the full TCP three-way handshake.
- `-sC`: Runs Nmap's default scripts against discovered ports.
- `-sV`: Attempts to identify the versions of services running on open ports.
- `192.168.1.204`: Specifies the target IP address.

#### Findings
The scan identified multiple open ports on the domain controller, indicating that several network services were accessible

One of the identified open ports was:

| Port | Service | Observation |
|---|---|---|
|53 |DNS |DNS Service accessible  |
|88  |Kerberos  |Kerberos authentication service accessible  |
|135  |MSRPC |Windows RPC service accessible  |
|139 |NETBIOS  |Netbios service accessible  |
|389 | LDAP |Active Directory service accessible  |
|445 | SMB  |Windows file-sharing service accessible |
|464 |Kerberos Password |Kerberos Password service accessible  |
|593 |RPC over HTTP|RPC over HTTP service accessible  |
|636 |LDAPs  |TCP connection reported as wrapped  |
|3628 |Global Catalog LDAP |Active Directory Global Catalog accessible  |
|3269  |Global Catalog LDAPs  |TCP connection reported as wrapped  |
|5985  |WinRM  |Windows Remote Management service accessible  |

## Security Observations

LDAP (389):

The LDAP service was accessible, allowing directory queries to be investigated. This is particularly relevant when identifying domain users, groups, and other Active Directory objects.

Kerberos (88):

The Kerberos authentication service was accessible. This is relevant when investigating domain authentication mechanisms and potential Kerberos-related weaknesses.

SMB (445):

The SMB service was accessible. Nmap reported that SMB signing was enabled and required. This is a positive security control that helps protect SMB communications against certain tampering and relay attacks.

WinRM (5985):

The Windows Remote Management service was listening on port 5985. This provides remote management functionality and will be relevant when investigating the initial access obtained during the assessment.

An open port does not automatically indicate a vulnerability. Further investigation is required to determine whether a service is misconfigured or exposed to security risks.
Evidence

The original Nmap scan output is stored at:

Evidence/Command-Output/01-domain-controller.nmap.txt


### 5.2 LDAP Enumeration

## Objective: Identify domain accounts and investigate information exposed through LDAP.

Tool: ldapsearch

Methodology:
- Queried Active Directory using an anonymous LDAP bind.
- Retrieved account names (sAMAccountName) and descriptions.
- Identified 102 account-name entries.
- Noticed an account description referencing DNS administration.
- Investigated the DnsAdmins group to verify actual group membership.

Findings:

Account-name entries returned: 102.

Identified an account description referencing DNS administration.

Confirmed that Gwendolyn Phedra is a member of the DnsAdmins group through an LDAP membership query.

Anonymous LDAP enumeration exposed account names, descriptions, and group membership information.

Evidence:

Evidence/Command-Output/02-ldap-users.txt

Evidence/Command-Output/03-dnsadmins-members.txt

Evidence/Screenshots/04-LDAP-Enumeration/

Security implications: Anonymous LDAP access exposed information about domain accounts and administrative group membership. 
DnsAdmins membership is security-sensitive because DNS administration privileges can potentially be abused depending on server configuration and permissions. 
Further investigation is required to establish the actual security impact.

### 5.3 Username Enumeration

### 5.4 Password Spraying

### 5.5 AS-REP Roasting

### 5.6 Initial Access - Evil-WinRM

### 5.7 Post-Access Enumeration

### 5.8 BloodHound Analysis

### 5.9 Kerberoasting

### 5.10 ACL / ACE Investigation

## 6. Conclusion

