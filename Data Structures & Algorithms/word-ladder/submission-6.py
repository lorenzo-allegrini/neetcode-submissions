from string import ascii_lowercase
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        remaining = set(wordList)
        if endWord not in remaining:
            return 0

        front = {beginWord}
        back = {endWord}
        remaining.discard(beginWord)
        remaining.remove(endWord)
        length = 1

        while front and back:
            if len(front) > len(back):
                front, back = back, front

            next_front = set()

            for word in front:
                for i, original_letter in enumerate(word):
                    prefix = word[:i]
                    suffix = word[i + 1:]

                    for letter in ascii_lowercase:
                        if letter == original_letter:
                            continue

                        candidate = prefix + letter + suffix

                        if candidate in back:
                            return length + 1

                        if candidate in remaining:
                            remaining.remove(candidate)
                            next_front.add(candidate)

            front = next_front
            length += 1

        return 0