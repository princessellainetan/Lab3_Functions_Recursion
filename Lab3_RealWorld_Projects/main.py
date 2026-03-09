# main.py
from access_control import audit_log, compute_access_level, validate_access
from media_engine import monitor, signal_shutdown, play_count_stream

# Constants based on User Info
SEED_NUM = 3
FAVORITE_ARTIST = "TWS"
CONTROL_NUM = max(1, SEED_NUM)
ARTIST_LEN = len(FAVORITE_ARTIST)

# --- TASK 1: AUTHORIZATION ---
@audit_log
def run_auth_check():
    level = compute_access_level(CONTROL_NUM, ARTIST_LEN)
    threshold = CONTROL_NUM * 5
    decision = validate_access(level, threshold)
    return level, threshold, decision

# --- TASK 2: SIGNAL SHUTDOWN ---
# We use audit_log as the decorator here per the "Mission" requirements
@audit_log
def perform_shutdown(initial_power):
    return signal_shutdown(initial_power)

# --- TASK 3: MEDIA ANALYTICS ---
@monitor
def process_media_data(limit):
    results = list(play_count_stream(limit))
    return results

if __name__ == "__main__":
    print(f"--- EXECUTION LOG FOR {FAVORITE_ARTIST} ---")
    
    # 1. Authorization
    acc_level, threshold_val, auth_decision = run_auth_check()
    
    # 2. Recursion
    power_input = CONTROL_NUM + ARTIST_LEN
    total_calls = perform_shutdown(power_input)
    
    # 3. Analytics
    stream_limit = CONTROL_NUM + ARTIST_LEN
    play_counts = process_media_data(stream_limit)
    
    # Results Summary for Assessment Data
    print("\n" + "="*40)
    print("        LAB ASSESSMENT DATA SUMMARY")
    print("="*40)
    print(f"CONTROL_NUM:           {CONTROL_NUM}")
    print(f"Access Level:          {acc_level} (Formula: $3 \\times 3 + 3$)")
    print(f"Threshold Applied:     {threshold_val} (Formula: $3 \\times 5$)")
    print(f"Auth Decision:         {auth_decision}")
    print("-" * 40)
    print(f"Initial Power:         {power_input}")
    print(f"Total Recursive Calls: {total_calls}")
    print("-" * 40)
    print(f"Stream Limit:          {stream_limit}")
    print(f"Generated Counts:      {play_counts}")
    print(f"Total Plays (Sum):     {sum(play_counts)}")
    print(f"Records Processed:     {len(play_counts)}")
    print("="*40)