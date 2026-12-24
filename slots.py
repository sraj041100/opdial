from datetime import datetime, timedelta
from database import save, booked_times, remove

def free_slots(start, end, minutes, booked):
    gap = timedelta(minutes=minutes)
    free = []
    while start < end:
        time = start.strftime("%H:%M")
        if time not in booked:
            free.append(time)
        start = start + gap
    return free

start = datetime(2027,1,2,9,0)
end = datetime(2027,1,2,13,0)

def book(date: str, time: str, name: str, phone: str) -> str:
    """Books an appointment. Date looks like 2027-01-04, time looks like 10:00."""
    slot = date + " " + time
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    if slot < now:
        return "Sorry, that time has already passed"
    if len(phone) != 10 or not phone.isdigit():
        return "Please give a valid mobile number"
    booked = booked_times(date)
    free = free_slots(start, end, 15, booked)
    if time in free:
        save(date, time, name, phone)
        return time + " on " + date + " is booked for " + name
    return "Sorry, " + time + " on " + date + " is not available"

#print(book("2027-01-04", "10:00", "Meena", "9988776655"))
#print(book("2027-01-05", "10:00", "Ravi", "9123456780"))
#print(book("2027-01-04", "10:00", "Asha", "9876543210"))
def cancel(date: str, time: str, phone: str) -> str:
    """Cancels a booking. Date looks like 2027-01-04, time looks like 10:00."""
    count = remove(date, time, phone)
    if count == 1:
        return "Your booking is cancelled"
    return "No booking found for this phone number"

