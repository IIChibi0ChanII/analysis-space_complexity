m = int(input())
def sum(n):
    return n*(n+1)/2
print(sum(m))
def sum2(n):
    result = 0
    for i in range(1, n+1):
        result+=i
    return result
print(sum2(m))
def sum_recursion(n):
    if n <= 0:
        return 0
    return n + sum_recursion(n-1)
print(sum_recursion(m))