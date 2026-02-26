class stack:
    def __init__(self,list1=None):
        self.list1=list1 if list1 is not None else []

    def push(self,var1):
        self.list1.append(var1)
    
    def pop(self):
        if not self.list1:
            return None  # or raise exception
        return self.list1.pop()

class queue:
    def __init__(self,list1=None):
        self.list1=list1 if list1 is not None else []
        
    def push(self,var1):
        self.list1.append(var1)

    def pop(self):
        if not self.list1:
            return None  # or raise exception
        return self.list1.pop(0)
    

def maxLength(arr):
    n=len(arr)
    firstSeen={}
    firstSeen[0]=-1
    prefixSum=0
    maxLen=-1
    for i in range(len(arr)):
        prefixSum+=arr[i]
        if prefixSum in firstSeen:
            length=i-firstSeen[prefixSum]
            maxLen=max(maxLen,length)

        else:
            firstSeen[prefixSum]=i
    
    return maxLen

def maxLengthK(arr,k):
    n=len(arr)
    firstSeen={}
    firstSeen[0]=-1
    prefixSum=0
    maxLen=-1
    for i in range(len(arr)):
        prefixSum+=arr[i]
        if prefixSum-k in firstSeen:
            length=i-firstSeen[prefixSum-k]
            maxLen=max(maxLen,length)

        if prefixSum not in firstSeen:
            firstSeen[prefixSum]=i
    
    return maxLen

print(maxLengthK([10, 5, 2, 7, 1, -10],15))