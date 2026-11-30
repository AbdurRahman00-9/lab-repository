
# CS-117 Lab 10 - Digital File Storage & Transfer Estimator
# Student: Abdurrahman Khawaja | CMS ID: 584096

# ---------- INPUT ----------
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

# ---------- PROCESSING ----------
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

total_backup_mb = total_mb * number_of_backup_copies
total_backup_gb = total_backup_mb / 1024
total_storage_with_backups_gb = total_gb + total_backup_gb

# ---------- OUTPUT ----------
print()
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print(f"Approx. total storage (GB): {total_gb:.2f}")
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Storage for", number_of_backup_copies, "backup copies (MB):", total_backup_mb)
print(f"Storage for {number_of_backup_copies} backup copies (GB): {total_backup_gb:.2f}")
print(f"Total storage including original files and backups (GB): {total_storage_with_backups_gb:.2f}")

