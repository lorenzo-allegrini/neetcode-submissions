class Solution:
    def encode(self, strs: List[str]) -> str:
        string_without_spaces = ""
        for word in strs:
            string_without_spaces += word
            string_without_spaces += 'wearesobreakinglol'
        return string_without_spaces

    def decode(self, s: str) -> List[str]:
        og = []
        waiting = ''
        for char in s:
            waiting += char
            if waiting[-len('wearesobreakinglol'):] == 'wearesobreakinglol' and len(waiting) >= len('wearesobreakinglol'):
                waiting = waiting[:-len('wearesobreakinglol')]
                og.append(waiting)
                waiting = ''


            
        return og

                

                
