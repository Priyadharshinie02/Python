clinic = {
    "name": "Green Clinic",
    "city": "Coimbatore"
}

appointments = {
    "A101": {
        "patient": "Ravi",
        "time": "09:30",
        "status": "Confirmed"
    },
    "A102": {
        "patient": "Nila",
        "time": "10:15",
        "status": "Pending"
    }
}

print("City:", clinic["city"])

print("Nila's Appointment Time:", appointments["A102"]["time"])

appointments["A102"]["status"] = "Confirmed"

appointments["A101"]["room"] = 2

for appointment_id, details in appointments.items():
    print(appointment_id, ":", details)