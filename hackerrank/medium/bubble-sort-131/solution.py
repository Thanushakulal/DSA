# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))[:n]
for i in range(n):
    for j in range(n-i-1):
        if arr[j]>=arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print(*arr)

            
