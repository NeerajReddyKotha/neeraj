class solution:
    def climbing_stairs(self,n:int)->int:
        if n<=2:
            return n
        a,b = 1,2
        for _ in range(3,n+1):
         a,b = b,a+b
        return b
sol = solution()
print(sol.climbing_stairs(2))