robotics = {"K1", "K2", "K3", "K5"}
electronics = {"K2", "K4", "K5", "K6"}

all_equipment = robotics.union(electronics)
print("All Equipment:", all_equipment)

shared = robotics.intersection(electronics)
print("Shared Equipment:", shared)

robotics_only = robotics.difference(electronics)
print("Robotics Only:", robotics_only)

electronics_only = electronics.difference(robotics)
print("Electronics Only:", electronics_only)

symmetric = robotics.symmetric_difference(electronics)
print("Symmetric Difference:", symmetric)

exclusive = robotics_only.union(electronics_only)

print("Equality Check:", symmetric == exclusive)