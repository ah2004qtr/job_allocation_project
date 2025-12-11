# job.py

class Job:
    """This is for job allocation"""
    
    def __init__(self, name, category, rate, hours, date):
        
        # checking validation 
        if rate <= 0:
            raise ValueError("Rate must be positive.")
        
        if hours <= 0:
            raise ValueError("Hours must be positive.")
            
        if hours > 6:
            raise ValueError("Hours allocated cannot exceed 6.")
        
        # giving attributes 
        self._nm = name
        self._cat = category
        self._rt = rate
        self._dt = date
        self._hrs = hours

    # getter methods 
    
    def get_name(self):
        return self._nm

    def get_category(self):
        return self._cat

    def get_rate(self):
        return self._rt

    def get_date(self):
        return self._dt

    def get_hours(self):
        return self._hrs

    # methods for utility 
    
    def __str__(self):
        """this will return a readable string for the job"""
        return (f"{self._nm}, {self._cat} (Rate: {self._rt:.2f}, "
                f"Hours: {self._hrs}) on {self._dt}")

    def __repr__(self):
        """this will return formal representation for re creating an object"""
        return (f'Job("{self._nm}", "{self._cat}", {self._rt}, '
                f'"{self._dt}", {self._hrs})')

    def __eq__(self, other):
        """this is to check if jobs are equal based on attributes"""
        if not isinstance(other, Job):
            return NotImplemented
        
        return (self._nm == other._nm and
                self._cat == other._cat and
                self._rt == other._rt and
                self._dt == other._dt and
                self._hrs == other._hrs)

    def __hash__(self):
        """this will return a hash for use in collections like sets or dicts"""
        return hash((self._nm, self._cat, self._rt, self._dt, self._hrs))