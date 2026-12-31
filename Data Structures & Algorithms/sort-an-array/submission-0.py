class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge_array(left, right):
            # expects both left and right to be sorted
            result = []
            i,j = 0,0
            n,m = len(left),len(right)

            while i<n and j<m:
                if left[i]<=right[j]:
                    result.append(left[i])
                    i+=1
                else:
                    result.append(right[j])
                    j+=1

                # once an array is exhausted
                if i >= n:
                    result += right[j:]
                if j>=m:
                    result += left[i:]

            return result


        def merge_sort(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr)//2
            left_arr = arr[:mid]
            right_arr = arr[mid:]

            left = merge_sort(left_arr)
            right = merge_sort(right_arr)

            return merge_array(left,right)

        return merge_sort(nums)
    
        