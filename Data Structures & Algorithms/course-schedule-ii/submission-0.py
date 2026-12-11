class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        dependents = [[] for _ in range(numCourses)]
        remaining = [0] * numCourses

        for course, prereq in prerequisites:
            dependents[prereq].append(course)
            remaining[course] += 1

        ready = deque(subj for subj in range(numCourses) if remaining[subj] == 0)

        output = []

        while ready:
            subj = ready.pop()
            output.append(subj)

            for latter_c in dependents[subj]:
                remaining[latter_c] -= 1

                if remaining[latter_c] == 0:
                    ready.append(latter_c)
        
        if len(output) == numCourses:
            return output
        else:
            return []