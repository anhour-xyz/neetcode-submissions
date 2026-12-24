class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        n = len(A) + len(B)
        half = n // 2
        if len(A) > len(B):
            A, B = B, A
        l, r = 0, len(A) - 1
        while True:
            i = (l+r) // 2
            j = half - i - 2
            Aleft = nums1[i] if i >= 0 else float('-inf')
            Aright = nums1[i+1] if i + 1 < len(nums1) else float('inf') 
            Bleft = nums2[j] if j >= 0 else float('-inf')
            Bright = nums2[j+1] if j + 1 < len(nums2) else float('inf')
            if Aleft <= Bright and Bleft <= Aright:
                if n % 2:
                    return min(Aright,Bright)
                return (max(Aleft,Bleft) + min(Aright, Bright)) / 2.0

            elif Aleft > Bright:
                r = i - 1
            else:
                l = i + 1