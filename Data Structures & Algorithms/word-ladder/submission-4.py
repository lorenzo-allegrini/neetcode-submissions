class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        
        wordList.append(beginWord)
        
        if endWord not in wordList:
            return 0
        
        links = {word : [] for word in wordList}
        for word in wordList:
            for secondary_word in wordList:
                if secondary_word in links[word] or secondary_word == word:
                    continue
                count = 0
                for x in range(len(word)):
                    if word[x:x + 1] == secondary_word[x:x+1]:
                        count +=1
                if count == len(word) - 1:
                    links[word].append(secondary_word)
                    links[secondary_word].append(word)


        def find_path(start, end):
            stack = deque()
            stack.append((start, 1))
            visited = set()
            visited.add(start)
            while stack:
                word, time = stack.popleft()
                for neighbor in links[word]:
                    if neighbor == end:
                        return time + 1
                    else:
                        if neighbor in visited:
                            continue
                        stack.append((neighbor, time + 1))
                        visited.add(neighbor)
            return 0
        
        return find_path(beginWord, endWord)
