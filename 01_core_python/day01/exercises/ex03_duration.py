total = int(input("Enter total seconds: "))

days  = total // (3600 * 24)
hours = (total - days * 3600 * 24) // 3600
minutes = (total - days * 3600 * 24 - hours * 3600) // 60
seconds = (total - days * 3600 * 24 - hours * 3600 - minutes * 60)

print(f"Days: {days}")
print(f"Hours: {hours}")
print(f"Minutes: {minutes}")
print(f"Seconds: {seconds}")
