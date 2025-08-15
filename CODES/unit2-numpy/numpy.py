import numpy as np

# 1. Create a DataFrame from a NumPy array with custom column names
data = np.toarray([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
df = pd.DataFrame(data, columns=['A', 'B', 'C'])
print("DataFrame from NumPy array:\n", df)

# 2. Calculate the cumulative sum of a NumPy array and store the results in a new Pandas DataFrame column
df['Cumulative_Sum'] = df['A'].cumsum()
print("\nDataFrame with cumulative sum column:\n", df)

# 3. Perform matrix multiplication using NumPy
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
result = np.dot(A, B)  # Matrix multiplication
print("\nMatrix Multiplication Result:\n", result)

# 4. Create a NumPy array with random values and find the unique values
rand_array = np.random.randint(1, 10, size=10)
unique_values = np.unique(rand_array)
print("\nRandom Array:", rand_array)
print("Unique Values:", unique_values)

# 5. Create a new DataFrame by transposing an existing one
df_transposed = df.T
print("\nTransposed DataFrame:\n", df_transposed)

# 6. Create a 3x3 matrix with values ranging from 2 to 10
matrix_3x3 = np.arange(2, 11).reshape(3, 3)
print("\n3x3 Matrix with values from 2 to 10:\n", matrix_3x3)

# 7. Create a null vector of size 10 and update the sixth value to 11
null_vector = np.zeros(10)
null_vector[6] = 11
print("\nNull Vector with updated value:\n", null_vector)

# 8. Create an array with values ranging from 12 to 38
array_12_38 = np.arange(12, 38)
print("\nArray with values from 12 to 38:\n", array_12_38)

# 9. Find common values between two arrays
array1 = np.array([0, 10, 20, 40, 60])
array2 = np.array([10, 30, 40])
common_values = np.intersect1d(array1, array2)
print("\nCommon values between two arrays:", common_values)

# 10. Find the set difference between two arrays
array1 = np.array([0, 10, 20, 40, 60, 80])
array2 = np.array([10, 30, 40, 50, 70, 90])
set_difference = np.setdiff1d(array1, array2)
print("\nSet difference between two arrays:\n", set_difference)

# 11. Compare two arrays element-wise
a = np.array([1, 2])
b = np.array([4, 5])
print("\nElement-wise comparison:")
print("a > b:", a > b)
print("a >= b:", a >= b)
print("a < b:", a < b)
print("a <= b:", a <= b)

# 12. Create a 3-D array with ones on a diagonal and zeros elsewhere
identity_matrix = np.eye(3)
print("\n3x3 Identity Matrix:\n", identity_matrix)

# 13. Find the 4th element of a specified array
specified_array = np.array([[2, 4, 6], [6, 8, 10]])
fourth_element = specified_array.flatten()[3]  # Index 3 (0-based)
print("\nFourth element of the array:", fourth_element)

# 14. Convert 1-D arrays as columns into a 2-D array
array1 = np.array([10, 20, 30])
array2 = np.array([40, 50, 60])
array_2d = np.column_stack((array1, array2))
print("\nConverted 2D Array:\n", array_2d)

# 15. Multiply every element of a (3,4) shaped array by 3
array_3x4 = np.arange(12).reshape(3, 4)
multiplied_array = array_3x4 * 3
print("\nOriginal array elements:\n", array_3x4)
print("New array elements after multiplying by 3:\n", multiplied_array)



#concatenations,stacks

import numpy as np

arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

# Concatenating along rows
result = np.concatenate((arr1, arr2), axis=0)
print(result)

# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]

# Concatenating along columns
result = np.concatenate((arr1, arr2), axis=1)
print(result)

# [[1 2 5 6]
#  [3 4 7 8]]

# Stacking arrays vertically (along rows)
result = np.vstack((arr1, arr2))
print(result)

# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]

# Stacking arrays horizontally (along columns)
result = np.hstack((arr1, arr2))
print(result)

# [[1 2 5 6]
#  [3 4 7 8]]

import numpy as np

arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

# Stack along the third axis (depth)
result = np.dstack((arr1, arr2))
print(result)

# [[[1 5]
#   [2 6]]

#  [[3 7]
#   [4 8]]]


arr = np.array([[1, 2, 3], [4, 5, 6]])

# Split the array into 2 parts along axis 1 (columns)
result = np.split(arr, 3, axis=1)
print(result)

# [array([[1], [4]]), array([[2], [5]]), array([[3], [6]])]


arr = np.array([1, 2, 3, 4, 5])

# Replace values greater than 3 with 0, else keep the original value
result = np.where(arr > 3, 0, arr)
print(result)

# [1 2 3 0 0]

arr = np.array([[1, 2, 3], [4, 5, 6]])

# Attempt to split into 2 parts along axis 0 (rows)
result = np.split(arr, 2, axis=0)  # This will work because there are exactly 2 rows
print(result)

# [array([[1, 2, 3]]), array([[4, 5, 6]])]
