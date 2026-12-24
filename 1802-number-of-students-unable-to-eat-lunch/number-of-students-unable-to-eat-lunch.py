class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        stud = 0
        while stud != len(students):
            curr_stud = students.pop(0)
            if curr_stud == sandwiches[0]:
                sandwiches.pop(0)
                stud = 0
            else:
                students.append(curr_stud)
                stud += 1
        return len(students)