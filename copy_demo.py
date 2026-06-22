import copy

intern = {
    "id": 1,
    "name": "Nidhi",
    "projects": [
        "Attendance System",
        "Intern Portal"
    ]
}
#shallow copy
shallow_copy = copy.copy(intern)
shallow_copy["projects"].append("Performance Tracker")
print("Original:", intern)
print("Shallow:", shallow_copy)
#deep copy
deep_copy = copy.deepcopy(intern)
deep_copy["projects"].append("Certificate Generator")
print("Original:", intern)
print("Deep:", deep_copy)