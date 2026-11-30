# CS-117 Lab 10 - Digital File Storage & Transfer Estimator
# Student: Abdurrahman Khawaja | CMS ID: 584096
#
# Algorithm (Input -> Processing -> Output):
#   1. INPUT  student name, number of files, average file size (MB),
#             upload speed (Mbps), number of backup copies
#   2. COMPUTE total_mb        = file_count * average_size_mb
#   3. COMPUTE total_gb        = total_mb / 1024
#   4. COMPUTE total_megabits  = total_mb * 8        (1 byte = 8 bits)
#   5. COMPUTE transfer_seconds = total_megabits / upload_speed_mbps
#   6. COMPUTE transfer_minutes = transfer_seconds / 60
#   7. COMPUTE storage with backups = total_gb * number_of_backup_copies
#   8. OUTPUT all results with clear labels

# ---------- INPUT ----------
# input() always returns text (str), so int()/float() convert it to numbers.
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
# Optional challenge: number of backup copies (no if-statements or loops needed)
number_of_backup_copies = int(input("Enter number of backup copies: "))

# ---------- PROCESSING ----------
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
# File sizes are in megabytes (MB) but speed is in megabits per second (Mbps).
# 1 byte = 8 bits, so MB must be multiplied by 8 before dividing by Mbps.
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Optional challenge: storage needed for all backup copies
total_backup_mb = total_mb * number_of_backup_copies
total_backup_gb = total_backup_mb / 1024
total_storage_with_backups_gb = total_gb + total_backup_gb

# ---------- OUTPUT ----------
print()
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Storage for", number_of_backup_copies, "backup copies (MB):", total_backup_mb)
print("Storage for", number_of_backup_copies, "backup copies (GB):", total_backup_gb)

print("Total storage including original files and backups (GB):", total_storage_with_backups_gb)