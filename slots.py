from datetime import datetime, timedelta

from pymongo.errors import DuplicateKeyError

from database import save, booked_times, remove

start = datetime(2027, 1, 2, 9, 0)
end = datetime(2027, 1, 2, 13, 0)


def free_slots(start, end, minutes, booked):
    gap = timedelta(minutes=minutes)
    free = []
    while start < end:
        time = start.strftime("%H:%M")
        if time not in booked:
            free.append(time)
        start = start + gap
    return free


def book(date: str, time: str, name: str, phone: str) -> str:
    """Books an appointment. Date looks like 2027-01-04, time looks like 10:00."""
    slot = date + " " + time
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    if slot < now:
        return "Sorry, that time has already passed"
    if len(phone) != 10 or not phone.isdigit():
        return "Please give a valid mobile number"

    not_available = "Sorry, " + time + " on " + date + " is not available"
    free = free_slots(start, end, 15, booked_times(date))
    if time not in free:
        return not_available
    try:
        save(date, time, name, phone)
    except DuplicateKeyError:       
        return not_available
    return time + " on " + date + " is booked for " + name


def cancel(date: str, time: str, phone: str) -> str:
    """Cancels a booking. Date looks like 2027-01-04, time looks like 10:00."""
    count = remove(date, time, phone)
    if count == 1:
        return "Your booking is cancelled"
    return "No booking found with that date, time and phone number"
