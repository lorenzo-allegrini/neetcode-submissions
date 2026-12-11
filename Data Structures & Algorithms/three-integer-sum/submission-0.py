class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        v_and_index = {}
        output = []
        for index, number in enumerate(nums):
            v_and_index[number] = v_and_index.get(number, [])
            v_and_index[number].append(index)

        for o_key, o_val in v_and_index.items():
            for i_key, i_val in v_and_index.items():
                if i_key != o_key:
                    target = -o_key - i_key
                    if target != o_key and target != i_key: # all 3 different
                        potential_addition = sorted([o_key, i_key, target])
                        if target in v_and_index and potential_addition not in output:
                            output.append(potential_addition)
                    if (target == o_key or target == i_key) and len(v_and_index[target]) > 1: # target = i_key or o_key
                        potential_addition = sorted([o_key, i_key, target])
                        if target in v_and_index and potential_addition not in output:
                            output.append(potential_addition)

                if i_key == o_key and len(o_val) > 1:
                    target = -o_key - i_key
                    if target != o_key:
                        potential_addition = sorted([o_key, i_key, target])
                        if target in v_and_index and potential_addition not in output:
                            output.append(potential_addition)
                    if target == o_key and len(o_val) > 2:
                        potential_addition = sorted([o_key, i_key, target])
                        if target in v_and_index and potential_addition not in output:
                            output.append(potential_addition)


        return output
                

