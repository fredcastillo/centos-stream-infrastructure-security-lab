<p align="center">
  <img src="assets/banners/centos-stream-lab.png" alt="CentOS Stream 10 — Infrastructure, Security & Automation Lab" width="100%">
</p>

# CentOS Stream 10 — Infrastructure, Security & Automation Lab

<p align="center">
  <img src="https://img.shields.io/badge/CentOS%20Stream-10-932279?style=flat-square&amp;logo=centos&amp;logoColor=white" alt="CentOS Stream 10">
  <img src="https://img.shields.io/badge/Linux-Administration-1F6FEB?style=flat-square&amp;logo=linux&amp;logoColor=white" alt="Linux administration">
  <img src="https://img.shields.io/badge/Security-Engineering-238636?style=flat-square" alt="Security engineering">
  <img src="https://img.shields.io/badge/Docker-Containers-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/Terraform-IaC-7B42BC?style=flat-square&amp;logo=terraform&amp;logoColor=white" alt="Terraform">
  <img src="https://img.shields.io/badge/Ansible-Automation-EE0000?style=flat-square&amp;logo=ansible&amp;logoColor=white" alt="Ansible">
</p>

<p align="center"><strong>9 modules · 31 hands-on labs · Linux • Infrastructure • Security • Automation</strong></p>

<p align="center">English | <a href='README.md'>Español</a></p>

<p align="center">
<a href="#modules">Modules</a> ·
<a href="docs/architecture.md">Architecture</a> ·
<a href="docs/video-index.md">Video catalog</a> ·
<a href="docs/skills-matrix.md">Skills</a>
</p>


## Overview

A hands-on collection of Linux systems administration, infrastructure engineering, security controls, containers and infrastructure automation. The primary controller and lab platform is **CentOS Stream 10**; the Linux and Windows client systems are identified in each practice.

The exercises were developed during the **Operating Systems III** course led by **Adrián Alcántara** (September–December 2025). This portfolio connects foundational system configuration with network services, identity, availability, detection and cloud automation. The demonstrations and technical material form the evidence of the academic work, while the procedures provide a reusable reference for controlled lab environments.

## Technical objectives

- Build and manage Linux systems: networking, packages, users, filesystem permissions and storage.
- Deploy and troubleshoot network services, shared files, centralized domain identity and resilient services.
- Apply cryptography, access control, firewall policy and intrusion detection.
- Manage containers, persistent storage, multi-service applications and infrastructure as code.
- Use Terraform and Ansible to provision and configure authorized Linux and Windows hosts.

## Technical workflow


<p align="center">
  <img src="assets/animations/lab-workflow.gif" alt="Build → Configure → Secure → Observe → Automate · Nine-module learning path" width="100%">
</p>


## Modules

| Module | Technical focus | Labs | Playlist |
|---|---|:---:|:---:|
| **01 · [Linux fundamentals](01-linux-fundamentals/README.md)** | System installation, network configuration, local identities and access permissions. | 4 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkcg571uRDiit8nFJ2XUCwsV) |
| **02 · [System administration](02-system-administration/README.md)** | Package maintenance, job scheduling, partitioning and filesystem mounts. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkeH-Nl3_8SbffqiOYtrqfEC) |
| **03 · [Boot, scripting and remote access](03-boot-scripting-and-ssh/README.md)** | Boot configuration, authorized recovery, Bash automation and SSH public-key authentication. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkfijP1ne8EsCpUZM9LPo_3p) |
| **04 · [Infrastructure services](04-network-services/README.md)** | Virtual-host web servers, authenticated SMTP relay and PDF print services. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkcQWZ_ZMTtESQ2QqZ1CgviA) |
| **05 · [Synchronization and high availability](05-high-availability/README.md)** | Remote synchronization, two-node clustering and HTTP virtual-IP failover. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkf_kRKhNR8grbcSG5IFYqsI) |
| **06 · [Linux security](06-linux-security/README.md)** | Encryption, network filtering, intrusion detection and multifactor authentication. | 4 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkdcvqGz76Eh5693S3d5dEwT) |
| **07 · [File services and identity](07-file-services-and-identity/README.md)** | Linux and Windows file sharing, resource permissions and Active Directory-compatible domain services. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkfjfFPXQnE1xbM9cxrzswSm) |
| **08 · [Containerization and applications](08-containerization/README.md)** | Container lifecycle, visual management and a persistent multi-service application deployment. | 3 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFkegVsJYqXlf8dI0HRU8XLXj) |
| **09 · [Infrastructure automation](09-infrastructure-automation/README.md)** | Centralized administration, cloud provisioning and inventory-driven Linux and Windows automation. | 5 | [YouTube](https://www.youtube.com/playlist?list=PLTicoclDhFke6K-hEZcWwntZbSIbV9uI9) |

## Architecture and environment

![Reference lab topology](assets/diagrams/lab-topology.png)

The examples represent isolated virtual networks with Linux servers, a Windows client and a cloud VM when appropriate. The addresses and hostnames are illustrative, not a production inventory. The scenario diagrams distinguish Linux service flows, active/backup nodes, file and identity services, containers, telemetry and automation.

- [Lab environment and safety prerequisites](docs/lab-environment.md)
- [Architecture diagrams and service relationships](docs/architecture.md)

## Demonstrations and technical evidence

Each module includes a technical overview, a reference architecture, the implementation workflow for every lab, verification commands, diagnostic guidance and direct links to the corresponding detailed procedures.

Explore the [30 video demonstrations](docs/video-index.md). The nine modules include 24 linked YouTube timeline previews from 12 recordings. Open a preview to inspect the original demonstration at the indicated time. The guides use example addresses and accounts.

| Apache · 11:09 | WordPress · 07:40 | NGINX · 07:05 |
|:---:|:---:|:---:|
| <a href="https://www.youtube.com/watch?v=BK4ySGambgE&amp;t=669s"><img src="assets/frames/4.1-669.jpg" alt="Apache in the browser · 11:09" width="238"></a> | <a href="https://www.youtube.com/watch?v=G4ixgiBn9lA&amp;t=460s"><img src="assets/frames/8.3-460.jpg" alt="WordPress dashboard · 07:40" width="238"></a> | <a href="https://www.youtube.com/watch?v=qp6a0JnkQcQ&amp;t=425s"><img src="assets/frames/9.5-425.jpg" alt="NGINX welcome page · 07:05" width="238"></a> |
| [4.1 · Virtual hosts](04-network-services/4.1-apache-httpd/README.md) | [8.3 · Docker Compose](08-containerization/8.3-wordpress-compose/README.md) | [9.5 · Ansible](09-infrastructure-automation/9.5-ansible-playbooks/README.md) |

## Assessment and competencies

The repository showcases a progression from operating-system administration through service deployment, resilience, identity, defensive controls and automated infrastructure. The validation criteria provide observable checks rather than inferred success claims. See the [skills matrix](docs/skills-matrix.md) for a mapping from technologies to practical evidence.

## Getting started

1. Read the [environment guide](docs/lab-environment.md) and choose a module.
2. Read the practice overview and open its procedure.
3. Adapt example hostnames, IP addresses and credentials to your authorized VM.
4. Apply changes in the intended lab only, then use the validation and troubleshooting sections.
5. Keep snapshots and review rollback or cleanup before potentially destructive changes.

## Repository validation

Run `python3 tools/check_repository.py` to verify module structure, local references, video IDs and chapter links. The GitHub Actions workflow automates this documentation check.

## Security

This is a controlled training environment, not a hardened production deployment. Do not expose administrative services to untrusted networks. Use example configurations, local secrets, least privilege and validated certificates. See [security guidelines](SECURITY.md) and [technical references](docs/references.md).

## Related project

[Windows Server 2025 Security Lab](https://github.com/fredcastillo/windows-server-2025-security-lab) — enterprise Windows infrastructure, identity and security.
## Author

**Fred Sneyder Castillo Apolinar**

Information Security Technologist

<p>
  <a href="https://github.com/fredcastillo"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
  <a href="https://hub.docker.com/u/fredcastillo"><img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker Hub"></a>
  <a href="https://www.linkedin.com/in/fredcastillo11/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
</p>
