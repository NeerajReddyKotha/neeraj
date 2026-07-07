class solution :
 def SingleNumber(self,nums): 
    result = 0
    for num in nums:
      result^= num
      return result

sol = solution()
nums = [4,1,2,1,2]
print(sol.SingleNumber(nums))
      