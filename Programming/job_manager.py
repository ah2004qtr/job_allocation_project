# job_manager.py

from job import Job
import csv
from typing import List, Dict, Optional, Any

class JobManager:
    """This class will be used to manage job objects and apply the rules."""
    
    def __init__(self, jobs: Optional[List[Job]] = None):
        """This is use to initialize JobManager."""
        self._jobs = jobs if jobs is not None else []

    # now we use helper method 
    def _calc_day_hrs(self, name: str, date: str) -> int:
        """Calculates total hours allocated to a worker on a specific date."""
        total_hrs = 0 # Shorter variable name
        for job in self._jobs:
            if job.get_name() == name and job.get_date() == date:
                total_hrs += job.get_hours()
        return total_hrs

    # methods for representation 
    def get_jobs(self) -> List[Job]:
        return self._jobs

    def __str__(self) -> str:
        return f"JobManager managing {len(self._jobs)} job(s)."

    def __repr__(self) -> str:
        return f"JobManager(jobs={repr(self._jobs)})"

    # management methods 

    def add_job(self, job: Job):
        """Adds job after verifying 8 hour daily limit."""
        current_hrs = self._calc_day_hrs(job.get_name(), job.get_date()) # Use new helper name
        
        if current_hrs + job.get_hours() > 8:
            raise ValueError(
                f"Cannot add job: Worker {job.get_name()} takes more than 8 hours on {job.get_date()}."
            )
        self._jobs.append(job)

    def remove_job(self, job: Job):
        """removes a job if found in the list."""
        if job in self._jobs:
            self._jobs.remove(job)
        else:
            raise ValueError("Job not found in manager.")

    def edit_job(self, old_job: Job, new_job: Job):
        """replaces an old job with a new one, re checking 8 hour rule."""
        try:
            old_idx = self._jobs.index(old_job) # Shorter variable name
        except ValueError:
            raise ValueError("Old job not found.")
            
        # Calculate net hours without the old job 
        current_hrs_net = self._calc_day_hrs(old_job.get_name(), old_job.get_date()) - old_job.get_hours() # Use new helper name
        
        if current_hrs_net + new_job.get_hours() > 8:
            raise ValueError(
                f"Cannot edit job: New hours nare more than 8 hour limit for {new_job.get_name()} on {new_job.get_date()}."
            )

        # Apply the editing 
        self._jobs[old_idx] = new_job

    # search methods 

    def search_by_category(self, category: str) -> List[Job]:
        """Returns jobs matching the specified category."""
        return [job for job in self._jobs if job.get_category() == category]

    def search_by_rate(self, rate: float) -> List[Job]:
        """Returns jobs matching the specified rate."""
        return [job for job in self._jobs if job.get_rate() == rate]

    def search_by_name_and_date(self, name: str, date: str) -> List[Job]:
        """Returns jobs matching the specified name and date."""
        return [job for job in self._jobs if job.get_name() == name and job.get_date() == date]

    # Reporting Methods

    def get_total_cost_per_name(self, names: List[str]) -> Dict[str, float]:
        """Calculates total cost for a list of specified workers."""
        costs: Dict[str, float] = {name: 0.0 for name in names}
        
        for job in self._jobs:
            if job.get_name() in costs:
                cost = job.get_rate() * job.get_hours()
                costs[job.get_name()] += cost
                
        return costs

    def get_category_count_per_name(self) -> Dict[str, Dict[str, int]]:
        """counts jobs by their category"""
        report: Dict[str, Dict[str, int]] = {}
        
        for job in self._jobs:
            name = job.get_name()
            category = job.get_category()
            
            if name not in report:
                report[name] = {}
                
            report[name][category] = report[name].get(category, 0) + 1
            
        return report

    # input output methods 

    def load_from_file(self, file_name: str):
        """Loads jobs from a CSV file, also handling errors."""
        try:
            with open(file_name, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header row
                
                for row in reader:
                    if len(row) != 5:
                        print(f"Skipping malformed row: {row}")
                        continue
                        
                    name, category, rate_str, hours_str, date = row
                    
                    try:
                        rate = float(rate_str)
                        hours = int(hours_str)
                        
                        # order is (name, cat, rate, hours, date)
                        new_job = Job(name, category, rate, hours, date) 
                        self.add_job(new_job)
                        
                    except (ValueError, IndexError, TypeError) as e:
                        print(f"Skipping job from row {row}. Error: {e}")
                        
        except FileNotFoundError:
            print(f"File '{file_name}' not found. Starting with empty list.")
        except Exception as e:
            print(f"Error during file loading: {e}")


    def save_to_file(self, file_name: str):
        """Writes all current jobs to a CSV file."""
        header = ['Name', 'Category', 'Rate', 'Hours', 'Date']
        try:
            with open(file_name, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(header)
                
                for job in self._jobs:
                    writer.writerow([
                        job.get_name(),
                        job.get_category(),
                        job.get_rate(),
                        job.get_hours(),
                        job.get_date()
                    ])
            print(f"Successfully saved {len(self._jobs)} job(s) to '{file_name}'.")
        except Exception as e:
            print(f"Error occurred during file saving: {e}")