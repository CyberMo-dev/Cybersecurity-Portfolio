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
- Perform Network and Active Directory Enumeration.
- Identify Exposed services and potential misconfiguration.
- Investigate weaknesses in domain accounts and authentication.
- Explore Active Directory attack techniques.
- Analyze domain relationships and privilege escalation paths.
- Understand security risks and investigate remediation methods.


# Tools used:

- Nmap
- ldapsearch
- Kerbrute
- NetExec
- Impacket
- Evil-WinRM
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
nmap -sS -sV -sC -T4 -oN 01-domain-controller.nmap.txt 192.168.1.204
```
- `-sS`: Performs a TCP SYN scan. Nmap sends SYN packets to identify open ports without completing the full TCP three-way handshake.
- `-sC`: Runs Nmap's default scripts against discovered ports.
- `-sV`: Attempts to identify the versions of services running on open ports.
- `-T4`: Faster timing template.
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
|636 |LDAPS  |TCP connection reported as wrapped  |
|3268 |Global Catalog LDAP |Active Directory Global Catalog accessible  |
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

## Objective

Identify domain accounts and investigate information exposed through anonymous LDAP queries.

## Tool Used

ldapsearch

## Methodology

I began by performing an anonymous LDAP query to identify the Base Distinguished Name (Base DN) of the directory.
~~~
ldapsearch -x -H ldap://192.168.1.204 -s base
~~~
After identifying the domain naming context (DC=lab,DC=local), I queried Active Directory to retrieve domain account names.
~~~
ldapsearch -x -H ldap://192.168.1.204 -b "DC=lab,DC=local" "(objectClass=person)" sAMAccountName
~~~
I then extracted the account names into a separate file for further enumeration.
~~~
ldapsearch -x -H ldap://192.168.1.204 -b "DC=lab,DC=local" "(objectClass=person)" sAMAccountName | awk '/^sAMAccountName:/ {print $2}' > users.txt
~~~
Finally, I investigated account descriptions to identify additional information exposed through the directory.
~~~
ldapsearch -x -H ldap://192.168.1.204 -b "DC=lab,DC=local" | grep -i description
~~~
## Findings:

- Successfully identified the domain naming context through an anonymous LDAP query.
- Retrieved domain account names from Active Directory.
- Discovered additional usernames and password-related information in account descriptions.
- Identified domain-related notes that provided further information about the environment.

Collected information that was later used during SMB password-spraying attempts.

Actual passwords and sensitive credentials have been excluded from this report.

Security Implications

Anonymous LDAP access exposed information about domain accounts and their descriptions.

Storing password-related information in account descriptions can expose credentials to unauthorized users who can query those attributes.

## Evidence

Command Output:

Evidence/Command-Output/02-ldap-base-dn.txt

Evidence/Command-Output/03-ldap-users.txt

Evidence/Command-Output/04-ldap-descriptions.txt

## Screenshots:

Evidence/Screenshots/04-LDAP-Enumeration/

### 5.3 Username Enumeration

## Objective

Identify valid domain accounts using the usernames collected during LDAP enumeration.

## Tool Used

Kerbrute

Methodology

After collecting domain usernames through LDAP enumeration, I used Kerbrute to validate which usernames existed in the domain.

## The command used was:
~~~
kerbrute userenum -d lab.local --dc 192.168.1.204 users.txt > 05-kerbrute-valid-users.txt
~~~
userenum: Performs username enumeration.

-d lab.local: Specifies the target domain.

--dc 192.168.1.204: Specifies the Domain Controller.

users.txt: Supplies the list of usernames obtained during LDAP enumeration.

> 05-kerbrute-valid-users.txt : Redirects the results into a file for later use.

## Findings:

Kerbrute was used to identify valid domain usernames from the collected username list.

The resulting username list was retained for subsequent authentication testing, including SMB password-spraying attempts.

## Security Implications

Username enumeration can help an attacker identify valid domain accounts, reducing uncertainty during subsequent authentication attacks.

## Evidence:

Evidence/Command-Output/05-kerbrute-valid-users.txt

Evidence/Screenshots/05-Account-Enumeration/

### 5.4 Password Spraying

#### Objective

Test whether weak or default passwords could be used to authenticate to domain accounts over SMB.

#### Tool Used
    
  NetExec

#### Methodology:

After identifying valid domain usernames through Kerbrute, I used NetExec to perform SMB password-spraying attempts against the Domain Controller.

Candidate passwords discovered during LDAP description enumeration were tested against the collected username list.

1. Password spraying command:
```
nxc smb 192.168.1.204 -u validusers.txt -p '<REDACTED>' --continue-on-success
```
2. Changing the account password:

One account was flagged as requiring a password change. I used NetExec's change-password module to update its password.
```
nxc smb 192.168.1.204 -u analise.lari -p '<OLD_PASSWORD>' -M change-password -o NEWPASS='<NEW_PASSWORD>'
```
3. Verifying the updated credentials:
```
nxc smb 192.168.1.204 -u analise.lari -p '<NEW_PASSWORD>'
```
Command Explanation

  nxc smb: Uses NetExec to interact with SMB.

  -u: Specifies the username or username list.

  -p: Specifies the password or password list.

  --continue-on-success: Continues testing after successful authentication.

  -M change-password: Loads NetExec's password-change module.

  -o NEWPASS=: Specifies the new password for the account.

#### Findings:

   Successfully identified valid credentials through SMB authentication testing.

   One account required a password change before normal authentication could proceed.

   Successfully changed the account password and verified authentication using the updated credentials.

   The account was subsequently used to investigate remote access through Evil-WinRM.

Security Implications

Weak and default passwords can allow unauthorized authentication to domain accounts.

Storing password-related information in LDAP descriptions makes credential discovery easier and increases the risk of domain compromise.

#### Remediation:

   Never store passwords in Active Directory descriptions.

   Reset exposed and default passwords.

   Enforce strong, unique passwords.

   Monitor repeated authentication failures.

   Review account password policies and account lifecycle procedures.

### 5.5 AS-REP Roasting

### 5.6 Initial Access - Evil-WinRM

### 5.7 Post-Access Enumeration

### 5.8 BloodHound Analysis

### 5.9 Kerberoasting

### 5.10 ACL / ACE Investigation

## 6. Conclusion

