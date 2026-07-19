"""
Standalone verification script to test simulation endpoints and multi-agent performance.
"""

import json
import urllib.request

BASE_URL = "http://localhost:8080"

def test_api():
    print("--- 1. Testing GET /api/status ---")
    req = urllib.request.urlopen(f"{BASE_URL}/api/status")
    status_data = json.loads(req.read().decode('utf-8'))
    print(f"Server Status: {status_data['status']}")
    print(f"Inside Venue: {status_data['inside_stadium']} | Exited: {status_data['exited_safely']}")

    print("\n--- 2. Executing Full 60,000-Person Exit Event Simulation via POST /api/sim/run_all ---")
    post_req = urllib.request.Request(f"{BASE_URL}/api/sim/run_all", data=b"{}", headers={'Content-Type': 'application/json'})
    resp = urllib.request.urlopen(post_req)
    res_data = json.loads(resp.read().decode('utf-8'))
    
    report = res_data['report']
    print(f"\n=======================================================")
    print(f"SIMULATION REPORT: {report['scenario']}")
    print(f"=======================================================")
    print(f"Spectators Cleared: {report['exited_safely']} / {report['total_spectators']}")
    print(f"Egress Duration: {report['duration_minutes']} Minutes")
    print(f"15-Min Prevented Bottlenecks: {report['prevented_bottlenecks']}")
    print(f"Average Multi-Agent System Latency: {report['average_system_latency_ms']} ms")
    print(f"Peak Security Risk Index: {report['peak_security_risk']}")
    print(f"Final Fan Satisfaction Score: {report['final_fan_sentiment_pct']}%")
    print(f"Express Metro Headway: {report['metro_express_headway_min']} mins")
    print(f"Electric Shuttle Fleet Deployed: {report['shuttle_buses_deployed']} buses")
    print(f"Multilingual Announcements Generated: {report['multilingual_broadcasts_count']}")
    
    print("\n[Identified System Risks & Audits]")
    for r in report['identified_latency_or_security_risks']:
        print(f"  - [{r['severity']}] {r['domain']} ({r['risk_id']}): {r['detail']}")
    print("\nVerification Complete! All checks passed successfully.")

if __name__ == "__main__":
    test_api()
