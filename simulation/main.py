
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Hybrid Cloud Security System",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Hybrid Cloud Network Security System")
st.write("A simulated security system for enterprise hybrid cloud networks.")

st.sidebar.title("Security Modules")

menu = st.sidebar.radio(
    "Select a Module",
    [
        "Dashboard",
        "Firewall",
        "IDS / IPS",
        "Malware Defense",
        "Risk Assessment"
    ]
)

# ---------------- FIREWALL DATA ----------------

sample_traffic = {
    "HTTPS request to public web server": {
        "source": "Internet",
        "destination": "DMZ Web Server",
        "protocol": "HTTPS",
        "port": 443,
        "state": "NEW",
        "application": "HTTPS",
        "path": "/home"
    },
    "Unauthorized database connection": {
        "source": "Internet",
        "destination": "Internal Database",
        "protocol": "TCP",
        "port": 5432,
        "state": "NEW",
        "application": "PostgreSQL",
        "path": "-"
    },
    "Approved application to database": {
        "source": "Application Server",
        "destination": "Internal Database",
        "protocol": "TCP",
        "port": 5432,
        "state": "ESTABLISHED",
        "application": "PostgreSQL",
        "path": "-"
    },
    "Unencrypted HTTP request": {
        "source": "Internet",
        "destination": "DMZ Web Server",
        "protocol": "HTTP",
        "port": 80,
        "state": "NEW",
        "application": "HTTP",
        "path": "/home"
    },
    "Suspicious administrative URL": {
        "source": "Internet",
        "destination": "DMZ Web Server",
        "protocol": "HTTPS",
        "port": 443,
        "state": "NEW",
        "application": "HTTPS",
        "path": "/admin"
    }
}


def check_firewall(traffic):
    source = traffic["source"]
    destination = traffic["destination"]
    port = traffic["port"]
    state = traffic["state"]
    application = traffic["application"]
    path = traffic["path"]

    if path == "/admin" and source == "Internet":
        return "BLOCKED", "External administrative access denied"

    if (
        state == "ESTABLISHED"
        and source == "Application Server"
        and destination == "Internal Database"
        and port == 5432
    ):
        return "ALLOWED", "Authorized established connection"

    if (
        source == "Internet"
        and destination == "DMZ Web Server"
        and port == 443
        and application == "HTTPS"
    ):
        return "ALLOWED", "HTTPS traffic permitted to public web server"

    return "BLOCKED", "Traffic does not match an approved firewall rule"


# ---------------- IDS / IPS DATA ----------------

security_events = {
    "Normal user activity": {
        "failed_logins": 1,
        "traffic_volume": 100,
        "description": "Normal employee network activity"
    },
    "Repeated login failures": {
        "failed_logins": 8,
        "traffic_volume": 120,
        "description": "Multiple unsuccessful login attempts"
    },
    "Unusual traffic volume": {
        "failed_logins": 0,
        "traffic_volume": 1200,
        "description": "Unusually high network traffic"
    },
    "Suspicious connection attempts": {
        "failed_logins": 6,
        "traffic_volume": 900,
        "description": "Multiple suspicious connection events"
    }
}


def detect_intrusion(event):
    alerts = []

    if event["description"] == "Multiple suspicious connection events":
        alerts.append("Suspicious connection attempts detected")

    elif event["failed_logins"] >= 5:
        alerts.append("Repeated login failures detected")

    if event["traffic_volume"] >= 1000:
        alerts.append("Unusually high traffic volume detected")

    if alerts:
        return "SUSPICIOUS", alerts

    return "NORMAL", ["No suspicious activity detected"]


# ---------------- RISK ASSESSMENT DATA ----------------

risk_data = [
    ["Phishing and Email Spoofing", "High", "High",
     "Email filtering, SPF, DKIM and DMARC"],
    ["Malware and Ransomware", "Medium", "High",
     "Endpoint protection, backups and sandboxing"],
    ["Unauthorized Access", "Medium", "High",
     "MFA, access control and strong passwords"],
    ["Lateral Movement from DMZ", "Medium", "High",
     "Network segmentation and IDS/IPS"],
    ["Cloud Account Compromise", "Medium", "High",
     "MFA, least privilege and access monitoring"],
    ["Data Exfiltration", "Medium", "High",
     "Data loss prevention and traffic monitoring"],
    ["Cloud Misconfiguration", "Medium", "High",
     "Configuration audits and cloud security policies"],
    ["Denial of Service", "Medium", "Medium",
     "Rate limiting and traffic filtering"]
]


# ---------------- DASHBOARD ----------------

if menu == "Dashboard":

    st.header("📊 Security Dashboard")

    allowed_count = sum(
        1 for traffic in sample_traffic.values()
        if check_firewall(traffic)[0] == "ALLOWED"
    )

    blocked_count = len(sample_traffic) - allowed_count

    alert_count = sum(
        1 for event in security_events.values()
        if detect_intrusion(event)[0] == "SUSPICIOUS"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Traffic Scenarios", len(sample_traffic))
    col2.metric("Allowed Scenarios", allowed_count)
    col3.metric("Blocked Scenarios", blocked_count)
    col4.metric("Security Alerts", alert_count)

    st.subheader("Network Security Architecture")

    st.info(
        "Security controls protect the DMZ, internal network "
        "and Cloud VPC."
    )

    st.success("Hybrid Cloud Security System is ready!")

    st.subheader("Available Security Layers")

    st.write("1. Firewall Management")
    st.write("2. Intrusion Detection and Prevention")
    st.write("3. Malware Defense")
    st.write("4. Risk Assessment")


# ---------------- FIREWALL MODULE ----------------

elif menu == "Firewall":

    st.header("🔥 Firewall Management")

    selected = st.selectbox(
        "Select a traffic scenario",
        list(sample_traffic.keys())
    )

    traffic = sample_traffic[selected]

    st.subheader("Traffic Details")
    st.json(traffic)

    if st.button("Check Firewall Rules"):

        status, reason = check_firewall(traffic)

        if status == "ALLOWED":
            st.success("Traffic ALLOWED")
        else:
            st.error("Traffic BLOCKED")

        st.write("Reason:", reason)

    st.divider()

    st.subheader("Firewall Security Policies")

    rules = pd.DataFrame([
        ["Internet to DMZ", "HTTPS", "Allow"],
        ["Internet to Internal Database", "Direct Access", "Deny"],
        ["Application Server to Database", "Approved DB Port", "Allow"],
        ["External HTTP", "HTTP Port 80", "Deny"],
        ["External Admin Access", "Admin URL", "Deny"],
        ["Unapproved Traffic", "All Other Traffic", "Deny"]
    ], columns=["Network Boundary", "Traffic Type", "Action"])

    st.dataframe(rules, use_container_width=True)


# ---------------- IDS / IPS MODULE ----------------

elif menu == "IDS / IPS":

    st.header("🔍 Intrusion Detection and Prevention")

    st.write("Select a simulated network event to analyze.")

    selected_event = st.selectbox(
        "Select Network Event",
        list(security_events.keys())
    )

    event = security_events[selected_event]

    st.subheader("Event Details")
    st.json(event)

    if st.button("Analyze Network Event"):

        status, alerts = detect_intrusion(event)

        st.subheader("IDS Detection Result")

        if status == "NORMAL":
            st.success("Normal Activity")
        else:
            st.warning("Suspicious Activity Detected")

        for alert in alerts:
            st.write("•", alert)

        st.divider()

        st.subheader("IPS Prevention Result")

        if status == "SUSPICIOUS":
            st.error("Simulated IPS Action: EVENT BLOCKED")
        else:
            st.success("No blocking required. Activity allowed.")

    st.caption(
        "Educational simulation only. No real network traffic "
        "is monitored or blocked."
    )


# ---------------- MALWARE DEFENSE MODULE ----------------

elif menu == "Malware Defense":

    st.header("🦠 Malware Defense Simulation")

    st.write(
        "Test the security system using safe simulated examples."
    )

    # Endpoint Protection

    st.subheader("1. Endpoint Protection")

    file_name = st.selectbox(
        "Select a simulated file",
        [
            "normal_document.pdf",
            "suspicious_script.exe",
            "unknown_attachment.zip"
        ]
    )

    if st.button("Scan File"):

        if file_name == "normal_document.pdf":
            st.success("File Status: SAFE")
            st.write("Endpoint Protection: No threat detected.")

        elif file_name == "suspicious_script.exe":
            st.error("File Status: SUSPICIOUS")
            st.warning(
                "Threat detected. File quarantined (simulated)."
            )

        else:
            st.warning("File Status: UNKNOWN")
            st.info("Further sandbox analysis is recommended.")

    st.divider()

    # Email Filtering

    st.subheader("2. Email Filtering")

    email_type = st.selectbox(
        "Select a simulated email",
        [
            "Normal email",
            "Phishing email",
            "Email with suspicious attachment"
        ]
    )

    if st.button("Check Email"):

        if email_type == "Normal email":
            st.success("Email Status: SAFE")
            st.write("Email filter: Email accepted.")

        else:
            st.error("Email Status: SUSPICIOUS")
            st.warning("Email filter: Email blocked (simulated).")

    st.divider()

    # Sandbox Analysis

    st.subheader("3. Sandbox Analysis")

    sandbox_file = st.selectbox(
        "Select file for sandbox analysis",
        [
            "unknown_attachment.zip",
            "normal_document.pdf"
        ]
    )

    if st.button("Analyze in Sandbox"):

        st.info("Sandbox Analysis Started (simulated).")

        if sandbox_file == "unknown_attachment.zip":
            st.error("Result: Suspicious behavior detected.")
            st.write("Recommended Action: Keep file isolated.")

        else:
            st.success("Result: No suspicious behavior detected.")
            st.write("Recommended Action: File appears safe.")

    st.caption(
        "Educational simulation only. No actual malware "
        "is used or executed."
    )


# ---------------- RISK ASSESSMENT MODULE ----------------

elif menu == "Risk Assessment":

    st.header("⚠️ Risk Assessment")

    st.write(
        "Identify common hybrid cloud security threats "
        "and their mitigation controls."
    )

    risk_df = pd.DataFrame(
        risk_data,
        columns=[
            "Security Threat",
            "Likelihood",
            "Impact",
            "Mitigation Control"
        ]
    )

    st.subheader("Enterprise Risk Assessment Table")

    st.dataframe(
        risk_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Risk Summary")

    high_impact = sum(
        1 for risk in risk_data if risk[2] == "High"
    )

    medium_impact = sum(
        1 for risk in risk_data if risk[2] == "Medium"
    )

    col1, col2 = st.columns(2)

    col1.metric("High Impact Risks", high_impact)
    col2.metric("Medium Impact Risks", medium_impact)

    st.info(
        "Recommended approach: Apply least privilege, "
        "network segmentation, continuous monitoring "
        "and regular security reviews."
    )

    st.caption(
        "Risk levels are educational estimates for this simulated project."
    )
