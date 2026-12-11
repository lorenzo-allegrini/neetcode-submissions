class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        dependents = [[] for _ in range(numCourses)]
        remaining = [0] * numCourses
        for course, prereq in prerequisites:
            dependents[prereq].append(course)
            remaining[course] += 1
        
        ready = deque(subj for subj in range(numCourses) if remaining[subj] == 0)

        completed = 0

        while ready:
            subj = ready.pop()
            completed += 1

            for latter_c in dependents[subj]:
                remaining[latter_c] -= 1
            
                if remaining[latter_c] == 0:
                    ready.append(latter_c)
        
        return completed == numCourses
        