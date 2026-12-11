class Solution:
    def encode(self, strs: List[str]) -> str:
        sender_message = ''
        for word in strs:
            sender_message += str(len(word))
            sender_message += '#'
            sender_message += word
        return sender_message
  

    def decode(self, s: str) -> List[str]:
        i = 0
        message = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            if s[j] == '#':
                word_length = int(s[i:j])
                word = s[j+1: j+1 + word_length]
                message.append(word)
                i = j+1+word_length

        
        return message