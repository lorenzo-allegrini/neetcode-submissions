class Solution:
    def encode(self, strs: List[str]) -> str:
        sent_message = ''
        for word in strs:
            sent_message += str(len(word))
            sent_message += '#'
            sent_message += word
        
        return sent_message

    def decode(self, s: str) -> List[str]:
        output = []
        i = 0

        while i < len(s):
            j = i

            # Find the '#'
            while s[j] != '#':
                j += 1

            # Length is everything from i to j
            length = int(s[i:j])

            # Word starts immediately after '#'
            word = s[j + 1 : j + 1 + length]
            output.append(word)

            # Move i to the start of the next encoded string
            i = j + 1 + length

        return output

        
        
            


        
                

                
