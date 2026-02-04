import sys
import paramiko
import csv
import oracledb as cx_Oracle

sys.stdout.reconfigure(encoding='utf-8')

# -----------------------------
# SSH Details
# -----------------------------
ssh_host = '13.235.223.62'
ssh_port = 22
ssh_user = 'ec2-user'
ssh_key_path = r'C:\Users\pavib\Downloads\creditsaison-uat-tf-key-pair(1).pem'

# -----------------------------
# Oracle DB Details
# -----------------------------
oracle_host = 'creditsaison-prod.clsqs288qko3.ap-south-1.rds.amazonaws.com'
oracle_port = 1522
oracle_sid = 'ORACLE'  # Correct SID from v$database
oracle_user = 'CNAPPADMIN'
oracle_password = 'AdyXfkIKKaQgmRQu'

# Local port for forwarding
local_port = 1523

# Query you want to run
query = """
SELECT * 
FROM UAMDB.AUDIT_EVENT
WHERE AUDIT_EVENT IN ('Logout','Login')
"""

output_csv = "User_management_Login_Logout.csv"

try:
    print("Connecting to SSH jump host...")
    key = paramiko.RSAKey.from_private_key_file(ssh_key_path)
    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh_client.connect(hostname=ssh_host, username=ssh_user, pkey=key)
    print("SSH connection established ✅")

    # -----------------------------
    # Setup port forwarding
    # -----------------------------
    transport = ssh_client.get_transport()
    local_address = ('127.0.0.1', local_port)
    remote_address = (oracle_host, oracle_port)
    tunnel = transport.open_channel("direct-tcpip", remote_address, local_address)
    print(f"Tunnel created: localhost:{local_port} -> {oracle_host}:{oracle_port} ✅")

    # -----------------------------
    # Connect to Oracle DB via tunnel
    # -----------------------------
    dsn = cx_Oracle.makedsn("127.0.0.1", local_port, sid=oracle_sid)
    connection = cx_Oracle.connect(user=oracle_user, password=oracle_password, dsn=dsn)
    print("Oracle DB connection successful ✅")

    # -----------------------------
    # Execute query and write CSV (chunked for large datasets)
    # -----------------------------
    cursor = connection.cursor()
    cursor.execute(query)

    columns = [col[0] for col in cursor.description]

    with open(output_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(columns)

        # Fetch in chunks of 10,000 rows
        while True:
            rows = cursor.fetchmany(10000)
            if not rows:
                break
            writer.writerows(rows)

    print(f"Query results exported successfully to {output_csv} ✅")

    # -----------------------------
    # Close connections
    # -----------------------------
    cursor.close()
    connection.close()
    tunnel.close()
    ssh_client.close()
    print("Connections closed successfully ✅")

except Exception as e:
    print(f"Error: {e}")
