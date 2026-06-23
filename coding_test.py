# Coding Q1 - Count of Smaller Numbers After Self


def count_smaller_num(nums):
    n = len(nums)
    ans = [0] * n
    arr = list(enumerate(nums))

    def merge_sort(l,r):
        if r-l <=1:
            return
        m = (l+r)//2
        merge_sort(l,m)
        merge_sort(m,r)

        temp = []
        i , j = l , m
        right_count = 0
        while i < m and j < r:
            if arr[j][1] < arr[i][1]:
                temp.append(arr[i])
                right_count+=1
                j+=1
            else:
                ans[arr[i][0]] += right_count
                temp.append(arr[i])
                i+=1
        while i < m :
            ans[arr[i][0]] += right_count
            temp.append(arr[i])
            i+=1
        while j < r:
            temp.append(arr[j])
            j+=1
        arr[l:r] = temp
    merge_sort(0,n)
    return ans


# Coding Q2 - Longest Repeating Character Replacement

def char_replacement(s,k):
    freq = [0]*26
    l = 0
    maxcount = 0
    maxlen = 0

    for r in range(len(s)):
        freq[ord(s[r]) - ord('A')] +=1 
        maxcount = max(maxcount,freq[ord(s[r]) - ord('A')])
        while (r-l+1)-maxcount >k:
            freq[ord(s[r]) - ord('A')] -=1
            l+=1
            maxlen = max(maxlen,r-l+1)
    return maxlen


# Coding Q3 - Subarray Sum Equals K

def subarraysum(nums,k):
    freq = {0:1}
    curr_sum = 0
    ans = 0
    for num in nums:
        curr_sum += num
        if curr_sum -k in freq:
            ans += freq[curr_sum-k]

        freq[curr_sum] = freq.get(curr_sum,0)+1
    return ans 