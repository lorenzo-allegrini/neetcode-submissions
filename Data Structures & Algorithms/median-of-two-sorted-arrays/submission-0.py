class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        new_list = []

        while nums1 and nums2:
            if nums1[0] <= nums2[0]:
                new_list.append(nums1[0])
                nums1 = nums1[1:]
            else:
                new_list.append(nums2[0])
                nums2 = nums2[1:]
        if nums1:
            for number in nums1:
                new_list.append(number)
        else:
            for number in nums2:
                new_list.append(number)

        if len(new_list) / 2 != int(len(new_list) / 2):
            right_pos = (len(new_list) + 1) // 2
            return new_list[right_pos - 1]     
        else:
            p1 = int((len(new_list) / 2)) 
            return ((new_list[p1 - 1]  + new_list[p1]) / 2) 