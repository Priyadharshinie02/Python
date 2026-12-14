equipment_code={"MIC01","CAM02","TRP03"}
for code in equipment_code:
    print(code)
print(equipment_code.add("LGT04"))
print(equipment_code.update({"CAB05", "BAT06"}))
print(equipment_code.discard("MIX07"))