
# Vacuum Cleaner Problem

rooms = ['Dirty', 'Dirty']

for i in range(2):
    print("Room", i+1, rooms[i])
    if rooms[i] == 'Dirty':
        rooms[i] = 'Clean'
        print("Cleaned")

print("Final Status:", rooms)
