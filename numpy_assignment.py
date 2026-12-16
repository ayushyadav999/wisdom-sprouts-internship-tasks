# Question 1: How do you create a NumPy array from the list [1, 2, 3, 4, 5]?
arr1 = np.array([1, 2, 3, 4, 5])
print("1.", arr1)


# Question 2: What is the output of np.array([10, 20, 30, 40])[2]?
arr2 = np.array([10, 20, 30, 40])
print("2.", arr2[2])


# Question 3: Create a NumPy array containing integers from 1 to 10.
arr3 = np.arange(1, 11)
print("3.", arr3)


# Question 4: Create a NumPy array containing five zeros.
arr4 = np.zeros(5, dtype=int)
print("4.", arr4)


# Question 5: Create a 3 x 3 NumPy array containing only ones.
arr5 = np.ones((3, 3), dtype=int)
print("5.\n", arr5)


# Question 6: What is the shape of np.array([[1, 2, 3], [4, 5, 6]])?
arr6 = np.array([[1, 2, 3], [4, 5, 6]])
print("6.", arr6.shape)


# Question 7: What is the number of dimensions of np.array([[1, 2], [3, 4], [5, 6]])?
arr7 = np.array([[1, 2], [3, 4], [5, 6]])
print("7.", arr7.ndim)


# Question 8: Extract the elements from index 1 to index 3.
arr8 = np.array([10, 20, 30, 40, 50])
print("8.", arr8[1:4])


# Question 9: Multiply every element by 10.
arr9 = np.array([1, 2, 3, 4, 5])
print("9.", arr9 * 10)


# Question 10: Find the sum, mean, maximum, and minimum.
arr10 = np.array([12, 5, 8, 20, 15])
print("10. Sum:", np.sum(arr10))
print("   Mean:", np.mean(arr10))
print("   Maximum:", np.max(arr10))
print("   Minimum:", np.min(arr10))


# Question 11: Extract only the even numbers.
arr11 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("11.", arr11[arr11 % 2 == 0])


# Question 12: Sort the array in ascending order.
arr12 = np.array([5, 2, 8, 1, 9, 3])
print("12.", np.sort(arr12))


# Question 13: Find the indices of elements greater than 50.
arr13 = np.array([10, 60, 30, 80, 45, 90])
print("13.", np.where(arr13 > 50)[0])


# Question 14: Reshape the array into a 2 x 3 array.
arr14 = np.array([1, 2, 3, 4, 5, 6])
print("14.\n", arr14.reshape(2, 3))


# Question 15: Perform element-wise addition, subtraction, multiplication, and division.
arr15a = np.array([1, 2, 3])
arr15b = np.array([4, 5, 6])
print("15. Addition:", arr15a + arr15b)
print("    Subtraction:", arr15a - arr15b)
print("    Multiplication:", arr15a * arr15b)
print("    Division:", arr15a / arr15b)


# Question 16: Perform matrix multiplication on the two matrices.
arr16a = np.array([[1, 2], [3, 4]])
arr16b = np.array([[5, 6], [7, 8]])
print("16.\n", np.matmul(arr16a, arr16b))


# Question 17: Find the transpose of the matrix.
arr17 = np.array([[1, 2, 3], [4, 5, 6]])
print("17.\n", arr17.T)


# Question 18: Replace all values greater than 3 with 100.
arr18 = np.array([1, 2, 3, 4, 5])
arr18[arr18 > 3] = 100
print("18.", arr18)


# Question 19: Create a 5 x 5 array containing 1 to 25.
# Extract the second row and the third column.
arr19 = np.arange(1, 26).reshape(5, 5)
print("19. Matrix:\n", arr19)
print("    Second row:", arr19[1, :])
print("    Third column:", arr19[:, 2])


# Question 20: Find row sums, column sums, overall mean, and values greater than 45.
arr20 = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("20. Row sums:", np.sum(arr20, axis=1))
print("    Column sums:", np.sum(arr20, axis=0))
print("    Overall mean:", np.mean(arr20))
print("    Values greater than 45:", arr20[arr20 > 45])


# Question 21: Create an array containing all even numbers from 2 to 20.
arr21 = np.arange(2, 21, 2)
print("21.", arr21)


# Question 22: Create 10 equally spaced values between 0 and 1.
arr22 = np.linspace(0, 1, 10)
print("22.", arr22)


# Question 23: Find the index of the maximum value.
arr23 = np.array([3, 7, 2, 9, 4, 8])
print("23.", np.argmax(arr23))


# Question 24: Reverse the array.
arr24 = np.array([10, 20, 30, 40, 50])
print("24.", arr24[::-1])


# Question 25: Find the unique values in the array.
arr25 = np.array([1, 2, 2, 3, 4, 4, 5])
print("25.", np.unique(arr25))


# Question 26: Count how many elements are greater than 25.
arr26 = np.array([10, 30, 15, 40, 25, 50])
print("26.", np.sum(arr26 > 25))


# Question 27: Convert the 1D array into a 3 x 3 array.
arr27 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print("27.\n", arr27.reshape(3, 3))


# Question 28: Flatten the 2D array into a 1D array.
arr28 = np.array([[1, 2], [3, 4], [5, 6]])
print("28.", arr28.flatten())


# Question 29: Concatenate the two arrays.
arr29a = np.array([1, 2, 3])
arr29b = np.array([4, 5, 6])
print("29.", np.concatenate((arr29a, arr29b)))


# Question 30: Split the array into three equal parts.
arr30 = np.array([1, 2, 3, 4, 5, 6])
print("30.", np.split(arr30, 3))


# Question 31: Find the standard deviation.
arr31 = np.array([10, 20, 30, 40, 50])
print("31.", np.std(arr31))


# Question 32: Find the variance.
arr32 = np.array([2, 4, 6, 8, 10])
print("32.", np.var(arr32))


# Question 33: Calculate the cumulative sum.
arr33 = np.array([1, 2, 3, 4, 5])
print("33.", np.cumsum(arr33))


# Question 34: Calculate the cumulative product.
arr34 = np.array([1, 2, 3, 4, 5])
print("34.", np.cumprod(arr34))


# Question 35: Replace all odd numbers with -1.
arr35 = np.array([1, 2, 3, 4, 5, 6, 7])
arr35[arr35 % 2 != 0] = -1
print("35.", arr35)


# Question 36: Find the maximum value in each row.
arr36 = np.array([[1, 5, 3], [8, 2, 6], [4, 9, 7]])
print("36.", np.max(arr36, axis=1))


# Question 37: Find the minimum value in each column.
arr37 = np.array([[5, 2, 8], [1, 7, 3], [6, 4, 9]])
print("37.", np.min(arr37, axis=0))


# Question 38: Create a 4 x 4 identity matrix.
arr38 = np.eye(4, dtype=int)
print("38.\n", arr38)


# Question 39: Generate a 3 x 3 matrix of random integers between 1 and 20.
# The upper limit in randint is not included, so 21 is used.
arr39 = np.random.randint(1, 21, size=(3, 3))
print("39.\n", arr39)


# Question 40: Find the elements that are common to both arrays.
# Sample arrays are used because the question does not provide specific arrays.
arr40a = np.array([1, 2, 3, 4, 5])
arr40b = np.array([3, 4, 5, 6, 7])
print("40.", np.intersect1d(arr40a, arr40b))


# ------------------------------------------------------------
# Exercises - Student Data
# ------------------------------------------------------------
# The assignment asks questions about a student matrix, but the
# actual matrix/data is not included in the PDF. The sample data
# below is only for demonstrating the solutions.
#
# Columns: [Age, Math Marks, Science Marks]

students = np.array([
    [18, 85, 78],
    [19, 92, 88],
    [18, 76, 69],
    [20, 95, 91],
    [17, 82, 74]
])


# Exercise 1: Get the shape of the matrix.
print("\nExercise 1. Shape:", students.shape)


# Exercise 2: Find the average age of students.
print("Exercise 2. Average age:", np.mean(students[:, 0]))


# Exercise 3: Extract the Math marks of all students.
print("Exercise 3. Math marks:", students[:, 1])


# Exercise 4: Find the highest Science mark.
print("Exercise 4. Highest Science mark:", np.max(students[:, 2]))


# Exercise 5: Get the details of students who scored more than 90 in Math.
print("Exercise 5. Students scoring above 90 in Math:")
print(students[students[:, 1] > 90])


# Exercise 6: Increase the Math marks of all students by 5.
students[:, 1] = students[:, 1] + 5
print("Exercise 6. Updated student data:")
print(students)


# Exercise 7: Find how many students are younger than 19.
print("Exercise 7. Students younger than 19:", np.sum(students[:, 0] < 19))


# Exercise 8: Calculate the average marks in each subject (column-wise mean).
# Columns 1 and 2 contain Math and Science marks; age is not included.
print("Exercise 8. Average Math and Science marks:",
      np.mean(students[:, 1:3], axis=0))


# Exercise 9: Get the data of students who scored at least 80 in both subjects.
condition = (students[:, 1] >= 80) & (students[:, 2] >= 80)
print("Exercise 9. Students scoring at least 80 in both subjects:")
print(students[condition])


# Exercise 10: Replace all Science marks below 75 with 0.
students[students[:, 2] < 75, 2] = 0
print("Exercise 10. Updated student data:")
print(students)
