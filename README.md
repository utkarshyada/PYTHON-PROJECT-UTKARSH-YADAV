# PYTHON-PROJECT-UTKARSH-YADAV

# Matrix Operations Toolkit (Python)

A menu-driven Python program that performs core matrix operations—**Addition, Subtraction, Multiplication, and Transpose**—using nested lists and modular functions.

**Student Name:** Utkarsh Yadav  
**Project:** First-Year Python Assignment (#16)

## Features
- **Matrix Addition (`A + B`)**: Validates matching dimensions before adding corresponding elements.
- **Matrix Subtraction (`A - B`)**: Validates matching dimensions before subtracting corresponding elements.
- **Matrix Multiplication (`A x B`)**: Checks that columns of Matrix A equal rows of Matrix B, then computes the dot product.
- **Matrix Transpose**: Converts rows into columns for any `m x n` matrix.
- **Input Validation**: Prevents crashes when invalid dimensions or non-numeric entries are typed.

## Python Concepts Used
- **Functions**: Modular functions for input, validation, display, and each mathematical operation.
- **Nested Lists**: Represent 2D matrices as lists of rows.
- **Tuples**: Store menu choices (`MENU_OPTIONS`) and return matrix dimensions `(rows, cols)`.
- **Loops & Conditionals**: `while` and nested `for` loops with `if/elif/else` menu routing and dimension checks.
- **Strings**: Formatted grid alignment and menu headers.

## How to Run

### Option 1: Using Python on your computer
1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Run the script in your terminal:
   ```bash
   python matrix_operations.py
   ```

### Option 2: Run in Browser (No installation needed)
1. Copy the code from `matrix_operations.py`.
2. Paste it into an online Python compiler (such as Programiz or OnlineGDB) and click **Run**.

## Sample Output

```text
Welcome to the Python Matrix Operations Program!

==============================
   MATRIX OPERATIONS MENU
==============================
  1. Add Two Matrices
  2. Subtract Two Matrices
  3. Multiply Two Matrices
  4. Transpose a Matrix
  5. Exit
==============================
Select an option (1-5): 1

[Matrix Addition]
Enter number of rows for Matrix A: 2
Enter number of columns for Matrix A: 2

Enter elements for Matrix A (2x2):
  Element [1][1]: 1
  Element [1][2]: 2
  Element [2][1]: 3
  Element [2][2]: 4
Enter number of rows for Matrix B: 2
Enter number of columns for Matrix B: 2

Enter elements for Matrix B (2x2):
  Element [1][1]: 5
  Element [1][2]: 6
  Element [2][1]: 7
  Element [2][2]: 8

--- MATRIX A ---
|      1       2 |
|      3       4 |
----------------

--- MATRIX B ---
|      5       6 |
|      7       8 |
----------------

--- SUM (A + B) ---
|      6       8 |
|     10      12 |
-------------------

==============================
   MATRIX OPERATIONS MENU
==============================
  1. Add Two Matrices
  2. Subtract Two Matrices
  3. Multiply Two Matrices
  4. Transpose a Matrix
  5. Exit
==============================
Select an option (1-5): 4

[Matrix Transpose]
Enter number of rows for Matrix: 2
Enter number of columns for Matrix: 3

Enter elements for Matrix (2x3):
  Element [1][1]: 1
  Element [1][2]: 2
  Element [1][3]: 3
  Element [2][1]: 4
  Element [2][2]: 5
  Element [2][3]: 6

--- ORIGINAL MATRIX ---
|      1       2       3 |
|      4       5       6 |
-----------------------

--- TRANSPOSED MATRIX ---
|      1       4 |
|      2       5 |
|      3       6 |
-------------------------

==============================
   MATRIX OPERATIONS MENU
==============================
  1. Add Two Matrices
  2. Subtract Two Matrices
  3. Multiply Two Matrices
  4. Transpose a Matrix
  5. Exit
==============================
Select an option (1-5): 5

Exiting program. Thank you!
```
