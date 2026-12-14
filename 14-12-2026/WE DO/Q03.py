morning_group={101,102,103,106}
afternoon_group={103,104,105,106}
#union
print(morning_group|afternoon_group)
print(morning_group.union(afternoon_group))
#intersection
print(morning_group&afternoon_group)
print(morning_group.intersection(afternoon_group))
#morning only
print(morning_group-afternoon_group)
print(morning_group.difference(afternoon_group))
#afternoon only
print(afternoon_group-morning_group)
print(afternoon_group.difference(morning_group))
#symmetric difference
print(morning_group^afternoon_group)
print(morning_group.symmetric_difference(afternoon_group))
#comparing 
print((morning_group | afternoon_group) == morning_group.union(afternoon_group))
print((morning_group & afternoon_group) == morning_group.intersection(afternoon_group))
print((morning_group - afternoon_group) == morning_group.difference(afternoon_group))
print((afternoon_group - morning_group) == afternoon_group.difference(morning_group))
print((morning_group ^ afternoon_group) == morning_group.symmetric_difference(afternoon_group))