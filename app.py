from flask import Flask, render_template, request, send_file
import os
from datetime import datetime

app = Flask(__name__)

RUNBOOK_TEMPLATES = {
    "gateway_down": {
        "title": "Gateway Down",
        "steps": [
            "Check gateway status in Aviatrix Controller",
            "Verify cloud provider console for instance health",
            "Check security group rules allow required ports",
            "Review gateway logs for errors",
            "Attempt gateway restart from Controller",
            "If restart fails, replace the gateway",
            "Verify BGP/routing table after recovery",
            "Notify stakeholders of resolution"
        ]
    },
    "connectivity_issue": {
        "title": "Connectivity Issue",
        "steps": [
            "Identify source and destination of connectivity failure",
            "Check gateway status on both ends",
            "Verify route tables and transit gateway attachments",
            "Test connectivity using Aviatrix FlightPath tool",
            "Check security groups and NACLs",
            "Review firewall rules in Aviatrix",
            "Check for BGP route propagation issues",
            "Escalate to network team if unresolved"
        ]
    },
    "peering_issue": {
        "title": "Peering Issue",
        "steps": [
            "Verify peering connection status in Controller",
            "Check both gateway statuses",
            "Review peering route tables",
            "Verify CIDR ranges do not overlap",
            "Check cloud provider peering status",
            "Delete and recreate peering if stuck",
            "Test traffic flow after fix",
            "Document the resolution"
        ]
    },
    "high_latency": {
        "title": "High Latency",
        "steps": [
            "Identify affected traffic flows",
            "Run latency test using Aviatrix diagnostics",
            "Check gateway CPU and memory utilization",
            "Review routing path for suboptimal routes",
            "Check for packet loss using ping/traceroute",
            "Consider gateway size upgrade if resource-constrained",
            "Evaluate traffic engineering options",
            "Monitor after changes and document findings"
        ]
    }
}

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = {
        "gateway_name": request.form.get("gateway_name"),
        "region": request.form.get("region"),
        "cloud_provider": request.form.get("cloud_provider"),
        "issue_type": request.form.get("issue_type"),
        "severity": request.form.get("severity"),
        "reported_by": request.form.get("reported_by"),
        "description": request.form.get("description"),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    template = RUNBOOK_TEMPLATES.get(data["issue_type"], RUNBOOK_TEMPLATES["connectivity_issue"])
    data["steps"] = template["steps"]
    data["issue_title"] = template["title"]

    filename = f"runbooks/runbook_{data['gateway_name']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    with open(filename, "w") as f:
        f.write(f"# Aviatrix Runbook - {data['issue_title']}\n\n")
        f.write(f"**Generated:** {data['timestamp']}\n")
        f.write(f"**Gateway:** {data['gateway_name']}\n")
        f.write(f"**Region:** {data['region']}\n")
        f.write(f"**Cloud Provider:** {data['cloud_provider']}\n")
        f.write(f"**Severity:** {data['severity']}\n")
        f.write(f"**Reported By:** {data['reported_by']}\n\n")
        f.write(f"## Issue Description\n{data['description']}\n\n")
        f.write("## Troubleshooting Steps\n")
        for i, step in enumerate(data["steps"], 1):
            f.write(f"{i}. {step}\n")

    return render_template("runbook.html", data=data, filename=filename)

@app.route("/download/<path:filename>")
def download(filename):
    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
