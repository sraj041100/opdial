from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["clinic"]
appointments = db["appointments"]

appointments.create_index([("date", 1), ("time", 1)], unique=True)

def save(date, time, name, phone):
    appointment = {"date": date, "time": time, "name": name, "phone": phone}
    appointments.insert_one(appointment)

def booked_times(date):
    times = []
    for a in appointments.find({"date": date}):
        times.append(a["time"])
    return times
def remove(date, time, phone):
    result = appointments.delete_one({"date": date, "time": time, "phone": phone})
    return result.deleted_count