class EmergencyRoomPatientPriority:

    def __init__(self):
        self.stack = []

    def push(self, patient):
        self.stack.append(patient)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()

    def is_empty(self):
        return len(self.stack) == 0


emergency_room = EmergencyRoomPatientPriority()

emergency_room.push("John")
emergency_room.push("Maria")
emergency_room.push("David")
emergency_room.push("Sarah")

print("Patients waiting for medical attention:")

while not emergency_room.is_empty():
    patient = emergency_room.pop()
    print("Attending patient:", patient)