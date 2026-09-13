"""Pick two lines that hold the most water."""

class Solution:
    def maxArea(self, h: List[int]) -> int:
        l, r = 0, len(h) - 1 
        ans = 0

        while l < r:
            if h[l] < h[r]:
            	# area = height x width(r-l calculate width between two points)
                area = h[l] * (r - l)
                l += 1
            else:
                area = h[r] * (r - l)
                r -= 1

            if area > ans:
                ans = area

        return ans


if __name__ == "__main__":
    height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

    solution = Solution()
    result = solution.maxArea(height)
    print("Maximum area:", result)

	# Output: Maximum area: 49



