def strassen(A, B):
    # Extract elements of matrix A
    a = A[0][0]
    b = A[0][1]
    c = A[1][0]
    d = A[1][1]

    # Extract elements of matrix B
    e = B[0][0]
    f = B[0][1]
    g = B[1][0]
    h = B[1][1]

    # Calculate P1 to P7
    P1 = a * (f - h)
    P2 = (a + b) * h
    P3 = (c + d) * e
    P4 = d * (g - e)
    P5 = (a + d) * (e + h)
    P6 = (b - d) * (g + h)
    P7 = (a - c) * (e + f)

    # Calculate C11, C12, C21, C22
    C11 = P5 + P4 - P2 + P6
    C12 = P1 + P2
    C21 = P3 + P4
    C22 = P1 + P5 - P3 - P7

    # Return result matrix
    return [[C11, C12],
            [C21, C22]]

# Input matrices
A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

# Multiply matrices
result = strassen(A, B)

print("Result Matrix:")
for row in result:
    print(row)