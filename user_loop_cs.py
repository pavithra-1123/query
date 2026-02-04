import csv

# ---------- Load USERS ----------
users = {}
manager_map = {}

with open(r"C:/Users/pavib/Desktop/query/users.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        uid = int(row["USER_ID"])
        users[uid] = row["USER_NAME"]
        manager = row["REPORTING_MANAGER_ID"]
        manager_map[uid] = int(manager) if manager else None

# ---------- Detect Loops ----------
visited_global = set()
loops = []

def detect_user_loop(start_user):
    visited_local = []
    current = start_user

    while current is not None:
        if current in visited_local:
            loop_start = visited_local.index(current)
            loops.append(visited_local[loop_start:] + [current])
            return

        if current in visited_global:
            return

        visited_local.append(current)
        visited_global.add(current)
        current = manager_map.get(current)

# Run for all users
for user_id in manager_map.keys():
    detect_user_loop(user_id)

# ---------- Output ----------
if loops:
    print("\n❌ USER HIERARCHY LOOPS FOUND:\n")
    for loop in loops:
        print(" -> ".join(
            f"{uid} ({users.get(uid, 'UNKNOWN')})" for uid in loop
        ))
else:
    print("\n✅ No user hierarchy loops found")