
def assign_timeslot(course, available_slots):
    if not course:
        raise ValueError("Course name cannot be empty")
    
    if not isinstance(available_slots, list):
        raise TypeError("Available slots must be a list")
    
    if len(available_slots) == 0:
        return None
    
    return available_slots[0]