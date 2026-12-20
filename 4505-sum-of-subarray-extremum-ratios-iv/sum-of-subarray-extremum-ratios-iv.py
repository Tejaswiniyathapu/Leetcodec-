
class Solution:
    def extremumRatioSum(self, nums: List[int]) -> int:
        n = len(nums)
        mx = max(nums)

        left = [-1] * n
        right = [n] * n

        # Previous smaller element
        st = []
        for i in range(n):
            while st and nums[st[-1]] > nums[i]:
                st.pop()
            left[i] = st[-1] if st else -1
            st.append(i)

        # Next smaller element
        st = []
        for i in range(n - 1, -1, -1):
            while st and nums[st[-1]] > nums[i]:
                st.pop()
            right[i] = st[-1] if st else n
            st.append(i)

        # Fenwick Tree
        bit = [0] * (n + 1)

        def update(i):
            i += 1
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        def kth(k):
            idx = 0
            step = 1 << (n.bit_length() - 1)

            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < k:
                    idx = nxt
                    k -= bit[nxt]
                step >>= 1

            return idx

        # Store indices for each multiple of nums[i]
        buckets = [[] for _ in range(mx + 1)]
        pos = [-1] * (mx + 1)

        ans = 0

        for i, x in enumerate(nums):
            pos[x] = i

            # Contribution for ratio >= 1
            ans += (i - left[i]) * (right[i] - i)

            for t in range(2 * x, mx + 1, x):
                buckets[t].append(i)

        # Process thresholds from largest to smallest
        total = 0

        for t in range(mx, 1, -1):

            # Activate positions having value >= t
            if pos[t] != -1:
                update(pos[t])
                total += 1

            for i in buckets[t]:

                lc = query(i)

                # Nearest active position on left
                p = kth(lc) if lc else -1

                # Nearest active position on right
                q = kth(lc + 1) if lc < total else n

                # Subarrays with maximum < t
                L = max(left[i], p)
                R = min(right[i], q)

                excluded = (i - L) * (R - i)

              
                ans += ((i - left[i]) * (right[i] - i)
                        - excluded)

        return ans
