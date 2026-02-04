import oracledb as cx_Oracle

# Use the correct loopback IP and local port for your SSH tunnel
dsn = cx_Oracle.makedsn("127.0.0.1", 1523, sid="ORACLE")
  # <- SID from v$database

try:
    connection = cx_Oracle.connect(user="CNAPPADMIN", password="AdyXfkIKKaQgmRQu", dsn=dsn)
    print("Connected ✅")
    connection.close()
except cx_Oracle.DatabaseError as e:
    print("Error:", e)


# import os, getpass, paramiko, csv, oracledb as cx_Oracle

# output_csv = "User_management_Login_Logout.csv"
# print("CSV will be written to:", os.path.abspath(output_csv))

# oracle_user = 'CNAPPADMIN'
# oracle_password = 'AdyXfkIKKaQgmRQu'

# # try SID first, then service_name
# for use_service in (False, True):
#     try:
#         if use_service:
#             dsn = cx_Oracle.makedsn("127.0.0.1", 1523, service_name="ORACLE")
#         else:
#             dsn = cx_Oracle.makedsn("127.0.0.1", 1523, sid="ORACLE")
#         conn = cx_Oracle.connect(user=oracle_user, password=oracle_password, dsn=dsn)
#         print("Connected using", "service_name" if use_service else "sid")
#         conn.close()
#         break
#     except Exception as ex:
#         print("Try", "service_name" if use_service else "sid", "failed:", ex)


# import cx_Oracle

# dsn = cx_Oracle.makedsn("creditsaison-prod.clsqs288qko3.ap-south-1.rds.amazonaws.com", 1522, service_name="ORACLE")

# try:
#     connection = cx_Oracle.connect(user="CNAPPADMIN", password="AdyXfkIKKaQgmRQu", dsn=dsn)
#     print("Connected ✅")
# except Exception as e:
#     print("Error:", e)
