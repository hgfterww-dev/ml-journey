class Solution(object):
    def smallestUniqueSubarray(self, nums):
        n = len(nums)
        mod1 = 1000000007
        mod2 = 1000000009
        base = 911382323

        prefix1 = [0] * (n + 1)
        prefix2 = [0] * (n + 1)
        power1 = [1] * (n + 1)
        power2 = [1] * (n + 1)

        for i, value in enumerate(nums):
            value1 = value % mod1
            value2 = value % mod2

            prefix1[i + 1] = (prefix1[i] * base + value1) % mod1
            prefix2[i + 1] = (prefix2[i] * base + value2) % mod2
            power1[i + 1] = power1[i] * base % mod1
            power2[i + 1] = power2[i] * base % mod2

        def has_unique(length):
            counts = {}

            for start in range(n - length + 1):
                end = start + length

                h1 = (prefix1[end] - prefix1[start] * power1[length]) % mod1
                h2 = (prefix2[end] - prefix2[start] * power2[length]) % mod2
                key = h1 * mod2 + h2

                counts[key] = counts.get(key, 0) + 1
                if counts[key] == 1:
                    continue

            return any(count == 1 for count in counts.values())

        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if has_unique(mid):
                right = mid
            else:
                left = mid + 1

        return left