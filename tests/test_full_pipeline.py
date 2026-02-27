print("=== DFIR FULL PIPELINE TEST STARTED ===")

from backend.server import create_case, ingest_logs, get_case_events
from backend.analysis.incident_intelligence import IncidentIntelligence


CASE_ID = "case_demo"
LOG_FILE = "sample_logs.json"


def run_pipeline():
    print("\n[1] Creating case...")
    create_case(CASE_ID)

    print("[2] Ingesting logs...")
    ingest_logs(CASE_ID, LOG_FILE)

    print("[3] Fetching timeline events...")
    events = get_case_events(CASE_ID)
    print(f"Events loaded: {len(events)}")

    print("[4] Running intelligence engine...")
    ii = IncidentIntelligence()
    result = ii.analyze(events)

    print("\n===== RESULTS =====")

    print("\nSEVERITY:")
    print(result["severity"])

    print("\nEXPLANATION:")
    print(result["explanation"])

    print("\nTIMELINE:")
    for event in result["timeline"]:
        print(event)

    print("\n=== PIPELINE SUCCESSFULLY COMPLETED ===")


if __name__ == "__main__":
    run_pipeline()