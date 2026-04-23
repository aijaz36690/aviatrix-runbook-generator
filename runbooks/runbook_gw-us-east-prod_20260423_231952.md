# Aviatrix Runbook - Gateway Down

**Generated:** 2026-04-23 23:19:52
**Gateway:** gw-us-east-prod
**Region:** us-east-1
**Cloud Provider:** AWS
**Severity:** P2 - High
**Reported By:** Aijaz

## Issue Description
Testing-Gateway is unresponsive, all traffic through this gateway is down

## Troubleshooting Steps
1. Check gateway status in Aviatrix Controller
2. Verify cloud provider console for instance health
3. Check security group rules allow required ports
4. Review gateway logs for errors
5. Attempt gateway restart from Controller
6. If restart fails, replace the gateway
7. Verify BGP/routing table after recovery
8. Notify stakeholders of resolution
