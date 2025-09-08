import numpy as np

#arithmetic operations
# 1. Addition

a = np.array([5,72,13,100])
b = np.array([2,5,10,30])

solution1 = np.add(a,b)
print("solution of addition is : ",solution1)

# 2.multiplication
c = np.array([6,70,19,150])
d = np.array([8,2,19,50])

solution2 = np.multiply(c,d)
print("solution of multiplication is : ",solution2)

# 3.power

e = np.array([4,32,16,50])
f = np.array([2,5,4,3])
solution3 = np.power(e,f)
print("solution of power is : ",solution3)

# Linear Algebra operations
# 1. Dot Product

product = np.dot(6,8)
print("Dot product of  values is : ",product)

m = 5 + 2j
n = 3 + 4j

product = np.dot(m,n)
print("Dot Product : ",product)

# 2. linalg.solve() method
p = np.array([[3,1], [1,2]])
q = np.array([9,8])
print(" Solution of linear equations is : ",np.linalg.solve(p,q))

# 3. linalg.det() method
r = np.array([[3,4,2],[6,1,3],[2,5,7]])

print(" Determinant of the matrix is : ",np.linalg.det(r))

# Random Generations and statistics

# 1.random.randint() method

random_num = np.random.randint(1,100,10)
print(random_num)

# 2.percentile() method
data = np.array([4,8,15,16,23,42])

percentil_25 = np.percentile(data,25)
percentil_10 = np.percentile(data,10)

print("25th Percentile is : ",percentil_25)
print("10th Percentile is : ",percentil_10)

# 3.variance() method
data2 = np.array([90,65,14,10,6])
variance = np.var(data2)
print("Variance of the data is : ",variance)

