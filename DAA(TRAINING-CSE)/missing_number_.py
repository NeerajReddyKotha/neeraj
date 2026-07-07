class solution :
    def missingNumber(self,nums)-> int:
        n = len(nums)
        expected  = n*(n+1)//2
        actual = sum(nums)

        return expected - actual 
    
sol = solution()
nums = [2,0,1]
print("missing number:",sol.missingNumber(nums))