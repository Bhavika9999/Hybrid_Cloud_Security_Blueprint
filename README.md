# Hybrid Cloud Network Security Blueprint

## 1. Project Overview

The Hybrid Cloud Network Security Blueprint is a security project designed to demonstrate a layered defense approach for enterprise hybrid cloud networks.

The project combines on-premises infrastructure and cloud resources with security controls such as firewalls, Intrusion Detection and Prevention Systems (IDS/IPS), malware protection, and risk assessment.

It also includes an interactive Streamlit-based simulation to demonstrate different network security scenarios.

## 2. Project Objectives

- Design a secure hybrid cloud network topology.
- Define firewall rules for different network boundaries.
- Plan IDS/IPS deployment for threat detection and prevention.
- Develop a malware defense strategy.
- Identify security risks and recommend mitigation controls.
- Demonstrate security scenarios using an interactive simulation.

## 3. Network Architecture

The proposed architecture includes:

- Internet and External Users
- On-Premises Network
- DMZ (Demilitarized Zone)
- Internal Network
- Cloud VPC
- Public and Private Subnets
- Internal and Cloud Firewalls
- Network and Host-Based IDS/IPS
- Secure VPN Tunnel between on-premises and cloud networks

### Network Topology Diagram

![Hybrid Cloud Network Architecture](Hybrid_Cloud_Network_Security.png)

## 4. Security Layers

### 4.1 Firewall Security

- Controls incoming and outgoing network traffic.
- Uses stateful inspection.
- Applies application-layer filtering.
- Follows default-deny and least-privilege policies.

Documentation: `firewall_rules.md`

### 4.2 Intrusion Detection and Prevention (IDS/IPS)

- Monitors network and host activities.
- Detects suspicious login attempts and unusual traffic.
- Generates security alerts.
- Simulates blocking suspicious events.

Documentation: `ids_ips_strategy.md`

### 4.3 Malware Defense

- Uses endpoint protection and antivirus concepts.
- Applies email filtering against phishing messages.
- Demonstrates sandbox analysis for unknown files.
- Includes patch management, access control, and backup strategies.

Documentation: `malware_defense.md`

### 4.4 Risk Assessment

- Identifies common hybrid cloud security threats.
- Evaluates likelihood and impact.
- Recommends suitable mitigation controls.

Documentation: `risk_assessment.md`

## 5. Interactive Security Simulation

The project includes a Streamlit application with five modules:

1. **Dashboard:** Displays traffic scenarios, allowed and blocked scenarios, and security alerts.
2. **Firewall:** Demonstrates traffic filtering and firewall rule decisions.
3. **IDS/IPS:** Analyzes simulated network events and displays detection and prevention results.
4. **Malware Defense:** Demonstrates endpoint scanning, email filtering, and sandbox analysis.
5. **Risk Assessment:** Displays security threats, likelihood, impact, and mitigation controls.

### Screenshots

![Dashboard](Screenshot.png)

![Firewall](firewall.png)

![IDS IPS](ids_ips.png)

![Malware Defense](malware_defense.png)

![Risk Assessment](risk_assessment.png)

**Note:** This is an educational simulation. It does not monitor or block actual network traffic or execute real malware.

## 6. Technologies and Tools Used

- Python
- Streamlit
- Pandas
- Draw.io
- Visual Studio Code
- Markdown

## 7. Project Structure


```text
Hybrid_Cloud_Security_Blueprint/
│
├── README.md
├── firewall_rules.md
├── ids_ips_strategy.md
├── malware_defense.md
├── risk_assessment.md
│
├── network_topology_.drawio
├── Hybrid_Cloud_Network_Security.png
│
├── Screenshot.png
├── firewall.png
├── ids_ips.png
├── malware_defense.png
├── risk_assessment.png
│
└── simulation/
    └── main.py
```

## 8. How to Run the Project

### Step 1: Install Required Packages

Open the terminal in the project folder and run:

```bash
python -m pip install streamlit pandas
```

### Step 2: Run the Application

```bash
python -m streamlit run simulation/main.py
```

### Step 3: Open the Application

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

Use the sidebar to navigate through the five security modules.

## 9. Conclusion

This project demonstrates a layered defense strategy for hybrid cloud networks. It combines network segmentation, firewall policies, IDS/IPS monitoring, malware defense, and risk management.

The interactive simulation provides a practical demonstration of how different security controls can help protect enterprise network resources and cloud infrastructure.

## 10. References

- NIST Special Publication 800-41 – Guidelines on Firewalls and Firewall Policy.
- NIST Special Publication 800-94 – Guide to Intrusion Detection and Prevention Systems.
- NIST Cybersecurity Framework 2.0.
- MITRE ATT&CK Framework.
- OWASP Security Resources.