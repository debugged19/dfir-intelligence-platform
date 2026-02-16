from evidence_tracker import store_evidence, get_all_evidence
from hash_utils import verify_hash

# Change to any file you want to test
TEST_FILE = "sample_logs.json"

store_evidence(TEST_FILE)

evidence_list = get_all_evidence()

print("\nSTORED EVIDENCE:")
for path, h in evidence_list:
    print(path, h)

    is_valid = verify_hash(path, h)
    print("Integrity OK:", is_valid)
