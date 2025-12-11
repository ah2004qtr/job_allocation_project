# main.py

from job import Job
from job_manager import JobManager
import csv
import os 
from typing import List, Dict, Any

def setup_test_data():
    
    print("\n--- Setup jobs.csv")
    
    data: List[List[Any]] = [
        ['Name', 'Category', 'Rate', 'Hours', 'Date'],
        ['Abdulla', 'Computer Scientist', '26.0', '6', '12/11/2025'] 
    ]
    
    try:
        if os.path.exists('jobs.csv'):
            os.remove('jobs.csv')

        with open('jobs.csv', mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)
        print("Created jobs.csv with one initial job.")
    except Exception as e:
        print(f"Error creating jobs.csv: {e}")

def run_program():
    
    setup_test_data()
    manager = JobManager()
    
    print("\n 1. Loading the Data")
    manager.load_from_file('jobs.csv')
    print(manager) 
    
    print("\n 2. Testing 8 Hours Daily Limit and Adding New Job")
    
    try:
        # Correct order: (name, category, rate, hours, date)
        failed_job = Job("Abdulla", "Research", 30.0, 3, "12/11/2025") 
        manager.add_job(failed_job)
        print("ERROR: This line should not execute.")
    except ValueError as e:
        print(f"Validation Check SUCCESS: {e}")
        
    # Correct order: (name, category, rate, hours, date)
    successful_job = Job("Abdulla", "Tutoring", 20.0, 2, "12/11/2025")
    try:
        manager.add_job(successful_job)
        print("Validation Check SUCCESS: Added second job, bringing total to 8 hours.")
    except ValueError as e:
        print(f"Validation Check FAILED: {e}") 
        
    print("\n 3. Searching by Name and Date")
    abdulla_jobs = manager.search_by_name_and_date("Abdulla", "12/11/2025")
    print(f"Jobs for Abdulla on 12/11: {[str(j) for j in abdulla_jobs]}") 
    
    print("\n 4. Searching by the given Rate")
    rate_jobs = manager.search_by_rate(26.0)
    print(f"Jobs with rate 26.0: {[j.get_name() for j in rate_jobs]}") 

    print("\n 5. Calculating The Total Cost")
    workers_to_check = ["Abdulla"]
    costs = manager.get_total_cost_per_name(workers_to_check)
    print(f"Total Costs: {costs}")
    
    print("\n 6. Calculating Your Category Count")
    category_report = manager.get_category_count_per_name()
    print(f"Category Report: {category_report}")

    print("\n 7. Saving Updated Data")
    manager.save_to_file('updated_jobs.csv')

if __name__ == "__main__":
    run_program()