#dutch flag
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        low=0
        mid=0
        n=len(nums)
        high=n-1
        while high>=mid:
            if nums[mid]==0:
                nums[mid],nums[low]=nums[low],nums[mid]
                mid=mid+1
                low=low+1
            elif nums[mid]==1:
                mid=mid+1
            elif nums[mid]==2:
                nums[mid],nums[high]=nums[high],nums[mid]
                high=high-1

#majority element n/2 occurance in n
#Moore Voting Algorithm
#Intuition:
#The intuition behind the Moore's Voting Algorithm is based on the fact that if there is a majority element in an array, 
#it will always remain in the lead, even after encountering other elements.
#Explanation of Correctness:
#The algorithm works on the basis of the assumption that the majority element occurs more than n/2 times in the array. This assumption guarantees that even if the count is reset to 0 by other elements, 
#the majority element will eventually regain the lead.
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count=0
        element=nums[0]
        for i in nums:
            if count==0:
                element=i
                count+=1
            elif element==i:
                count+=1
            else:
                count-=1
        return element
    
#kadane max subarray
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sum=0
        maxSum=min(nums)
        for i in nums:
            sum+=i
            if sum>maxSum:
                maxSum=sum
            if sum<0:
                sum=0
        return maxSum

# 2 sum
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict={}
        for i in range(len(nums)):
            diff=target-nums[i]
            if dict.get(diff)!=None:
                return [i,dict[diff]]
            dict[nums[i]]=i
        return []
    
#3sum
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans=[]
        for i in range(len(nums)):
            j=i+1
            k=len(nums)-1
            while k>j:
                sum=nums[i]+nums[j]+nums[k]
                if sum==0:
                    ans.append([nums[i],nums[j],nums[k]])
                    break
                if sum>0:
                    k-=1
                if sum<0:
                    j+=1
        return ans

class Solution:
    def reverseWords(self,s: str) -> str:
        string=''
        words=[]
        for i in s:
            if i!=' ':
                string+=i
            elif i==' ':
                if string!='':
                    words.append(string)
                    string=''
        if string!='' and string!=' ':
            words.append(string)
        ans=''
        n=len(words)
        for i in range(n):
            ans+=words[n-1-i]
            if i+1<n:
                ans+=' '
        return ans
    
class Solution:
    def myAtoi(self, s: str) -> int:
        s=s.strip()

        if not s:
            return 0
        
        sign=1
        i=0
        ans=0
        if s[0]=='-':
            sign=-1
            i+=1
        elif s[0]=='+':
            i+=1
        while i<len(s) and s[i].isdigit()==True:
            ans=ans*10+int(s[i])
            i+=1
        
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31 
        if sign==1 and ans>INT_MAX:
            return INT_MAX
        elif sign==-1 and -ans<INT_MIN:
            return INT_MIN
        
        return ans*sign
        
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low=0
        high=len(nums)-1
        while low<=high:
            mid=int((high+low)/2)
            if target==nums[mid]:
                return mid
            elif target>nums[mid]:
                low=mid+1
            elif target<nums[mid]:
                high=mid-1
        return -1

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        ans = []

        first = intervals[0][0]
        sec = intervals[0][1]   # start sec properly

        for i in range(len(intervals) - 1):
            if intervals[i + 1][0] <= sec:      # overlap
                sec = max(sec, intervals[i + 1][1])
            else:                                # no overlap
                ans.append([first, sec])
                first = intervals[i + 1][0]
                sec = intervals[i + 1][1]

        ans.append([first, sec])   # ⭐ append last interval
        return ans
    
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        i=m-1
        j=n-1
        k=n+m-1
        while i>=0 and j>=0:
            if nums1[i]<nums2[j]: #if largest of 2nd list is greater than largest of 1st than it will be largest of both in sorted
                nums1[k]=nums2[j]
                j-=1
                k-=1
            else:
                nums1[k]=nums1[i]
                i-=1
                k-=1
        while j>=0:
            nums1[k]=nums2[j]
            j-=1
            k-=1

from collections import deque
def bfs_graph(graph,start):
    visited=[]
    q=deque([start]) #??

    while q:
        node = q.popleft()
        if node not in visited:
            print(node, " ")
            visited.append(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    q.append(neighbor)

def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited=[]
    visited.append(node)
    print(node, " ")
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph,neighbor,visited)

class Solution:
    def frequencySort(self, s: str) -> str:
        d={}
        for i in s:
            if d.get(i) is None:
                d[i]=1
            else:
                d[i]+=1

        maxCount=0
        ans=""
        maxChar=''
        for i in range(len(d)):
            for j in s:
                if maxCount<d[j]:
                    maxCount=d[j]
                    maxChar=j
                
            if d[maxChar] == 0:
                continue
            ans+=maxChar*maxCount
            d[maxChar]=0
            maxCount=0
        return ans

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort()
        minString=strs[0]
        maxString=strs[-1]
        n=len(minString)
        ans=''
        for i in range(n):
            if minString[i]!=maxString[i]:
                return ans
            ans+=minString[i]
        return ans

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        ds={}
        dt={}
        for i in range(len(s)):
            if ds.find(s[i]) is None:
                ds[s[i]]=i
            if dt.find(t[i]) is None:
                dt[t[i]]=i
            if ds[s[i]]!=dt[t[i]]:
                return False
            return True
    
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        ds = {}
        dt = {}
        
        for i in range(len(s)):
            # Store first occurrence index for each character
            if ds.get(s[i]) is None:
                ds[s[i]] = i
            if dt.get(t[i]) is None:
                dt[t[i]] = i

            # Compare patterns: if mismatch → not isomorphic
            if ds[s[i]] != dt[t[i]]:
                return False

        return True
    
class Solution:
    def beautySum(self, s: str) -> int:
        totalBeauty=0
        n=len(s)
        for i in range(n):  # i = starting index
            freq = {}
            for j in range(i,n): # j = ending index
                freq[s[j]]=freq.get(s[j],0)+1
                if j-i>=2: #substring >= 3
                    max_freq=max(freq.values())
                    min_freq=min(freq.values())
                    totalBeauty+=(max_freq-min_freq)
        
        
        return totalBeauty
    
def convertToBase13(num):
    if num == 0:
        return "0"

    # Digits for base 13
    base13_digits = "0123456789ABC"  
    digits = ""
    positive = abs(num)
    
    while positive > 0:
        # Append digits/letters
        digits += base13_digits[positive % 13]  
        positive = positive // 13

    # Reverse the string at the end
    reversed_digits = digits[::-1]  
    if num < 0:
        return "-" + reversed_digits
    else:
        return reversed_digits
    
def is_same_stripes(matrix): #same number in all diagonal in matrix
    for i in range(1, len(matrix)):  
        for j in range(1, len(matrix[i])):  
        if matrix[i][j]!=matrix[i-1][j-1]:
            return False
    return True

def another_one(digits):
    i = len(digits) - 1
    while i >= 0 and digits[i] == 9:
        digits[i] = 0
        i -= 1
    if i >= 0:
        digits[i] += 1
        return digits
    else:
        return [1] + digits
    

def intersection(a, b):
  ans = []
  for i in b:
    if i in a:
      ans.append(i)
  return ans

https://datalemur.com/questions/python-hill-climbing #fibonnaci series
def climb_stairs(n):
    if n <= 1:
        return 1
    a, b = 1, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

https://datalemur.com/questions/python-weakest-strong-link
def weakest_strong_link(strength):
  for i in range(len(strength[0])):
    col = [row[i] for row in strength] #col= col1 col2 ... col n
    if col:
      max_in_col = col.index(max(col)) #finding max in col
    if col[max_in_col]==min(strength[max_in_col]): #checking if max of col is min of that row
      return col[max_in_col]
  return -1

https://datalemur.com/questions/python-fizz-buzz-sum

def fizz_buzz_sum(target):
  mult_of_3=3
  mult_of_5=5
  mult_of_15=15
  sum=0
  while mult_of_3 < target or mult_of_5 < target:
    if mult_of_3 < target:
      sum+=mult_of_3
      mult_of_3+=3
    if mult_of_5 < target:
      sum+=mult_of_5
      mult_of_5+=5
    if mult_of_15 < target:
      sum-=mult_of_15
      mult_of_15+=15
      
  return sum

https://datalemur.com/questions/python-looping-number

def help(n):
  sum=0
  while n:
    n, d = divmod(n, 10)
    sum+=d*d
  return sum
  
def is_looping(n):
  seen=set()
  while n!=1:
    if n in seen:
      return True
    seen.add(n)
    n=help(n)
  return False
    
#subarray sum = k
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sums =0
        d=dict()
        d[0]=1
        count=0

        for i in nums:
            sums+=i
            count+=d.get(sums-k,0) # running sum = 0 1 2 3 from 0->2 and from 1->3 it get 2 time k and if we sums-k we get 0 and 1 which is present in dict d[0]=1 d[1]=1 if there si [1,1,1,1] 2->4 also and 2 is also present in dict
            d[sums]=d.get(sums,0)+1
        
        return count
    

class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        if k<=1:
            return 0
        right,left,count,product=0,0,0,1
        n=len(nums)
        while right<n:
            product*=nums[right]
            while product>=k:
                product//=nums[left]
                left+=1
            count+=1 + (right-left) # total subarray [left ... right] right-left+1
            right+=1
        
        return count
    
#https://datalemur.com/questions/python-gift-card-satisfaction
def max_satisfaction(expectations, cards):
  expectations.sort()
  cards.sort()
  j=0
  count=0
  for i in cards:
    if j<len(expectations) and i>=expectations[j]:
      count+=1
      j+=1
  return count

#https://datalemur.com/questions/python-video-ads-insertion
def can_insert_ads(feed_items, n):
  count=0
  for i in range(len(feed_items)-1):
    if feed_items[i]==0 and feed_items[i+1]==0:
      count+=1
    
  count+=(feed_items[-1]==0) + (feed_items[0]==0) #ads can come before normal post if it is starting from normal post
  
  if count>=n:
    return True
  return False
  
#https://datalemur.com/questions/python-idle-gpu-days
def gpu_idle_days(days, training_sessions):
  arr = [0] * days
  for i in training_sessions:
    for j in range(i[0],i[1]+1):
      arr[j-1]+=1
	    
  count=0
  for i in arr:
    if i==0:
      count+=1
	  
  return count

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sums =0
        d=dict()
        d[0]=1
        count=0

        for i in nums:
            sums+=i
            count+=d.get(sums-k,0) #running sum = 0 1 2 3 from 0->2 and from 1->3 it get 2 time k and if we sums-k we get 0 and 1 which is present in dict d[0]=1 d[1]=1 if there is [1,1,1,1] 2->4 also and 2 is also present in dict
            d[sums]=d.get(sums,0)+1
        
        return count
    

#https://leetcode.com/problems/longest-balanced-subarray-i/
class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        n = len(nums)
        maxl = 0

        for i in range(n):
            even_freq = defaultdict(int)
            odd_freq = defaultdict(int)
            even_cnt = 0
            odd_cnt = 0

            for j in range(i, n):
                x = nums[j]

                if x % 2 == 0:
                    if even_freq[x] == 0:
                        even_cnt += 1
                    even_freq[x] += 1
                else:
                    if odd_freq[x] == 0:
                        odd_cnt += 1
                    odd_freq[x] += 1

                if even_cnt == odd_cnt:
                    maxl = max(maxl, j - i + 1)

        return maxl
    
    def longestBalanced(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0
        seen = set()
        for i in range(n):
            seen.clear()
            balance = 0
            if res > n - i:
                break
            for j in range(i, n):
                num = nums[j]
                if num not in seen: 
                    if num % 2:
                        balance -= 1
                    else:
                        balance += 1
                    seen.add(num)
                if balance == 0:
                    res = max(res, j - i + 1)
        
        return res
    
#https://leetcode.com/problems/binary-number-with-alternating-bits/
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        x=n^(n>>1)
        if x&(x+1)==0:
            return True
        else:
            return False

#https://leetcode.com/problems/count-binary-substrings/description
class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        currCount=1
        prevCount=0
        n=len(s)
        ans=0
        for i in range(1,n):
            if s[i-1]==s[i]:
                currCount+=1
            else:
                ans+=min(currCount,prevCount)
                prevCount=currCount
                currCount=1

        ans+=min(currCount,prevCount)
        return ans

"""
e.g 00111
prev is 00 curr is 111 total pair is 2(min lenof curr and prev) 
same way iterate to every pair
"""

#https://leetcode.com/problems/prime-number-of-set-bits-in-binary-representation/
class Solution:
    def isprime(self,n):
        if n<2:
            return False
        for i in range(2,int(n**0.5)+1):
            print(n%i)
            if n%i==0:
                return False
        return True

    def countPrimeSetBits(self, left: int, right: int) -> int:
        ans=0
        for i in range(left,right+1): 
            temp=i
            print(temp)
            count=0
            while temp:
                if temp%2==1:
                    count+=1
                    temp//=2
                else:
                    temp=temp/2
            if self.isprime(count):
                ans+=1
        
        return ans

class Solution: #very clever solution
    def countPrimeSetBits(self, left: int, right: int) -> int:
        p = {2, 3, 5, 7, 11, 13, 17, 19}
        r = 0
        for n in range(left,right+1):
            if bin(n).count("1") in p:
                r += 1
        return r        
    

    #sorted(arr, key=lambda x: (property(x), x))
    #i.bit_count() number of 1 in binary version of number