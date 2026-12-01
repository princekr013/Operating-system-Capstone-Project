
import unittest

from modules.scheduler import fcfs, sjf, srtf, round_robin
from modules.memory import page_replacement
from modules.deadlock import bankers_safety
from modules.disk import disk_scheduling


class TestOSim(unittest.TestCase):

    def setUp(self):
        self.processes = [
            {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
            {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
            {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3}
        ]

    def test_fcfs(self):
        result = fcfs(self.processes)
        self.assertEqual(len(result["results"]), 3)

    def test_sjf(self):
        result = sjf(self.processes)
        self.assertEqual(len(result["gantt"]), 3)

    def test_srtf(self):
        result = srtf(self.processes)
        self.assertEqual(len(result["results"]), 3)

    def test_round_robin(self):
        result = round_robin(self.processes, 2)
        self.assertEqual(len(result["results"]), 3)

    def test_fifo_page_replacement(self):
        pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
        result = page_replacement(pages, 3, "FIFO")
        self.assertEqual(result["faults"], 10)

    def test_lru_page_replacement(self):
        pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
        result = page_replacement(pages, 3, "LRU")
        self.assertEqual(result["faults"], 9)

    def test_opt_page_replacement(self):
        pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
        result = page_replacement(pages, 3, "OPT")
        self.assertEqual(result["faults"], 7)

    def test_bankers_algorithm(self):
        available = [3, 3, 2]
        maximum = [
            [7, 5, 3], [3, 2, 2], [9, 0, 2],
            [2, 2, 2], [4, 3, 3]
        ]
        allocation = [
            [0, 1, 0], [2, 0, 0], [3, 0, 2],
            [2, 1, 1], [0, 0, 2]
        ]

        result = bankers_safety(available, maximum, allocation)
        self.assertTrue(result["safe"])
        self.assertEqual(result["sequence"], [1, 3, 4, 0, 2])

    def test_disk_fcfs(self):
        requests = [98, 183, 37, 122, 14, 124, 65, 67]
        result = disk_scheduling(requests, 53)
        self.assertEqual(result["FCFS"]["total_movement"], 640)

    def test_disk_sstf(self):
        requests = [98, 183, 37, 122, 14, 124, 65, 67]
        result = disk_scheduling(requests, 53)
        self.assertEqual(result["SSTF"]["total_movement"], 236)


if __name__ == "__main__":
    unittest.main()
