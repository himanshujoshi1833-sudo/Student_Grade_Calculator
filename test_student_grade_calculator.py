import unittest
from Student_Grade_Calculator import Student  # Ensure correct import based on your file structure

class TestStudentMethods(unittest.TestCase):
    # The test passed, and the average and grade were correctly calculated (First Test)
    def test_add_marks(self):
        """Test the add_marks method to ensure marks are added correctly and average is updated"""
        student = Student("John Doe", "1001")
        student.add_marks(1, [85, 90, 78])  # Valid marks for year 1
        self.assertAlmostEqual(student.compute_average(), 84.33, places=2, msg="Average should be 84.33")
        self.assertEqual(student.assign_grade(), "B", "Grade should be 'B' for average 84.33")

    # The test passed, and the grade was correctly assigned (Second Test)
    def test_assign_grade(self):
     """Test assigning grades based on average"""
     student = Student("John Doe", "1001")
     student.add_marks(1, [85, 90, 78])  # Marks for year 1
     self.assertEqual(student.assign_grade(), "B", "Grade should be 'B' for average 84.33")

if __name__ == '__main__':
    unittest.main()