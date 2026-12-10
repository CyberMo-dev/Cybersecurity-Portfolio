# Active Directory Lab Setup

## 1. Project Overview

This project involves building and assessing an intentionally vulnerable Active Directory environment.

The purpose of this lab is to understand how Active Directory works, identify common security misconfigurations, investigate potential attack paths, and learn how these weaknesses can be exploited and remediated.

The environment consists of two Windows virtual machines hosted in VirtualBox and a separate physical laptop running Kali Linux.

## 2. Lab Environment

| Component | Configuration |
|---|---|
| Attacker Machine | Kali Linux (physical dual-boot laptop) |
| Domain Controller | Windows Server 2022 |
| Workstation | Windows 10 |
| Virtualization | Oracle VirtualBox |
| Domain Name | lab.local |
| Domain Controller IP | 192.168.1.204 |
| Windows 10 IP | 192.168.1.180 |
| Kali Linux IP | 192.168.1.237 |
| Remote Connectivity | Tailscale |
| Vulnerable AD Configuration | WaterExecution/vulnerable-AD-plus |

## 3. Virtual Machine Configuration

Two virtual machines were created using Oracle VirtualBox.

### Windows Server 2022

Windows Server 2022 was configured as the Active Directory Domain Controller.

The Active Directory Domain Services (AD DS) role was installed, and the server was promoted to a Domain Controller for the domain:

`lab.local`

### Windows 10

A Windows 10 virtual machine was configured as a workstation and joined to the `lab.local` domain.

This workstation provides a domain-joined client environment for testing Active Directory authentication and security configurations.

## 4. Network Configuration

Both Windows virtual machines have two network adapters configured in VirtualBox.

| Adapter | Configuration | Purpose |
|---|---|---|
| Adapter 1 | Bridged Adapter | Connects the virtual machine to the physical LAN. |
| Adapter 2 | Internal Network | Provides communication between the Windows virtual machines. |

The internal network is identified by Windows as `Ethernet 2`.

Kali Linux runs on a separate physical laptop and communicates with the lab machines through the network.

**Security consideration:** Bridged networking connects the virtual machines to the physical LAN. Since these machines contain intentionally vulnerable configurations, their exposure to other devices on the LAN must be considered and controlled.

## 5. Remote Connectivity Using Tailscale

Tailscale was installed on all three machines:

- Kali Linux
- Windows Server 2022
- Windows 10

Tailscale provides private network connectivity between the devices and allows remote access to the lab.

This avoids the need to expose administrative services directly to the public internet. Access should be restricted to trusted devices and users.

## 6. Vulnerable Active Directory Configuration

The WaterExecution `vulnerable-AD-plus` project was used to introduce intentionally vulnerable Active Directory configurations.

The purpose is to create a controlled environment for investigating common Active Directory security weaknesses.

The resulting configurations are examined during the security assessment and documented in `Attack-Path.md`.

## 7. Evidence Collection

Screenshots documenting the initial lab setup are stored in:

`Evidence/Screenshots/01-Lab-Setup/`

The collected evidence includes:

- VirtualBox virtual machine overview.
- Windows Server network configuration.
- Windows 10 network configuration.
- Active Directory Domain Controller information.
- Active Directory domain information.
- Windows 10 domain membership.

Additional screenshots and command outputs will be collected throughout the assessment.

## 8. Project Objectives

The main objectives of this project are:

- Perform network and Active Directory enumeration.
- Identify exposed services and misconfigurations.
- Investigate domain accounts and authentication mechanisms.
- Understand common Active Directory attack techniques.
- Analyze privilege escalation opportunities and attack paths.
- Evaluate the security impact of identified weaknesses.
- Recommend and verify appropriate remediation measures.
