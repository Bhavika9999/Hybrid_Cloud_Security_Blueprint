
# Firewall Security Rules – Hybrid Cloud Network

## 1. Introduction

This document describes the firewall security policies used to protect the hybrid cloud network. Firewalls control incoming and outgoing traffic between the Internet, DMZ, internal network, and Cloud VPC.

## 2. Firewall Security Policies

### Rule 1: Internet to DMZ

- Allow HTTP and HTTPS traffic to the public Web Server.
- Prefer HTTPS for secure communication.
- Block all other unauthorized incoming traffic.
- Enable firewall logging to monitor suspicious connections.

### Rule 2: DMZ to Internal Network

- Allow only authorized application traffic between DMZ servers and internal resources.
- Block direct access from DMZ servers to employee computers.
- Restrict database access to approved application servers.
- Deny all unnecessary connections.

### Rule 3: On-Premises to Cloud VPC

- Use an encrypted Site-to-Site VPN tunnel.
- Allow communication only between authorized network subnets.
- Restrict access to approved cloud applications and services.
- Block unauthorized traffic.

### Rule 4: Public Subnet to Private Subnet

- Allow the Cloud Load Balancer to communicate with authorized Application Servers.
- Restrict access to the private subnet.
- Do not allow direct public access to the Cloud Database.
- Deny all unnecessary connections.

### Rule 5: Outbound Traffic Control

- Allow outbound traffic only to approved services.
- Restrict suspicious or unauthorized external connections.
- Monitor outbound traffic for unusual activity.
- Log important outbound connections.

## 3. Firewall Inspection Methods

### Stateful Inspection

Stateful firewalls track active network connections and allow legitimate response traffic for approved sessions.

### Application-Layer Filtering

Application-layer filtering examines application traffic to identify suspicious requests and unauthorized access.

A Web Application Firewall (WAF) can help protect public web applications against malicious HTTP/HTTPS requests.

## 4. Default Security Policy

- Follow the principle of Default Deny.
- Allow only explicitly authorized traffic.
- Log denied and suspicious connections.
- Review firewall rules regularly.
- Apply least-privilege access.

## 5. Conclusion

The firewall strategy provides multiple layers of protection for the hybrid cloud environment. It helps prevent unauthorized access, controls network communication, and protects sensitive internal and cloud resources.
