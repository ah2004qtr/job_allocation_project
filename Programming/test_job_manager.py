# test_job_manager.py

import unittest
from job_manager import JobManager
from job import Job
import os

class TestJobManager(unittest.TestCase):
    # test stuff for job manager class

    def setUp(self):
        # abdulla's two jobs and zayn's one job, one extra job is needed for test 
        
        
        self.j1 = Job("Abdulla", "Computer Scientist", 26.0, 6, "12/11/2025") # job 1 is 6 hrs
        
        # job is 1 hour to keep total hours 7 for rule checking
        self.j2 = Job("Abdulla", "Research", 15.0, 1, "12/11/2025") # job 2 (1 hr, same day and person for totaling)
        
        self.j_zayn = Job("Zayn", "Teaching", 20.0, 6, "01/11/2026") # job 3 (different person for checking cost per person)
        
        self.mgr = JobManager([self.j1, self.j2, self.j_zayn]) # mgr is short for manager

    # 8hr rule checks

    def test_add_job_exceeds_day_limit(self):
        # check adding job that goes over 8 hrs should not succeed 
        # abdulla has 7 hrs. adding 2 (total 9) this shouldn't pass 
        job_exceed = Job("Abdulla", "IT Support", 15.0, 2, "12/11/2025")
        with self.assertRaises(ValueError):
            self.mgr.add_job(job_exceed)

    def test_add_job_equals_day_limit(self):
        # check adding job that 8 hrs exactly passes
        # abdulla has 7 hrs. adding 1 (total 8) must pass
        job_max = Job("Abdulla", "IT Support", 15.0, 1, "12/11/2025")
        self.mgr.add_job(job_max)
        self.assertEqual(len(self.mgr.get_jobs()), 4) # 3 records setup + 1 record added = 4 total

    # search checks

    def test_search_name_date_mult_res(self):
        # check search for name and date finds both records (j1 and j2)
        results = self.mgr.search_by_name_and_date("Abdulla", "12/11/2025")
        self.assertEqual(len(results), 2)
        self.assertIn(self.j1, results)
        self.assertIn(self.j2, results)

    def test_search_rate_mult_res(self):
        # check search by rate 26 finds just j1
        results = self.mgr.search_by_rate(26.0)
        self.assertEqual(len(results), 1)
        self.assertIn(self.j1, results)
        
    def test_search_cat_single_res(self):
        # check search by category 'teaching' finds just zayn's record
        results = self.mgr.search_by_category("Teaching")
        self.assertEqual(len(results), 1)
        self.assertIn(self.j_zayn, results)

    # reports
    
    def test_get_total_cost_per_nm(self):
        # check total cost calculation for both abdulla and zayn
        # abdulla costs: (6 hrs * £26.0) + (1 hr * £15.0) = £171.0
        # zayn costs: (6 * £20.0) = £120.0
        names_to_chk = ["Abdulla", "Zayn"]
        expected_costs = {"Abdulla": 171.0, "Zayn": 120.0}
        
        costs = self.mgr.get_total_cost_per_name(names_to_chk)
        self.assertEqual(costs, expected_costs)

    def test_get_cat_count_per_nm(self):
        # check category count for both workers
        expected_report = {
            "Abdulla": {"Computer Scientist": 1, "Research": 1},
            "Zayn": {"Teaching": 1}
        }
        report = self.mgr.get_category_count_per_name()
        self.assertEqual(report, expected_report)
        
    # file io check
    
    def test_save_load_file(self):
        # check save records to file then load back works
        test_file = 'temp_test_save.csv'
        
        # 1. save data
        self.mgr.save_to_file(test_file)
        self.assertTrue(os.path.exists(test_file))
        
        # 2. load data into new manager
        new_mgr = JobManager()
        new_mgr.load_from_file(test_file)
        
        # 3. verify counts are same
        self.assertEqual(len(new_mgr.get_jobs()), len(self.mgr.get_jobs()))
        
        # cleanup
        os.remove(test_file)
        
if __name__ == '__main__':
    unittest.main()