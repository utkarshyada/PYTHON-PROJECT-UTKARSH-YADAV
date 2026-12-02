"""
Matrix Operations Toolkit
Author: Utkarsh Yadav
Description: Menu-driven Python program to perform addition, subtraction,
             multiplication, and transpose on matrices using nested lists.
"""

# Tuple of tuples storing fixed menu options
MENU_OPTIONS = (
    ("1", "Add Two Matrices"),
    ("2", "Subtract Two Matrices"),
    ("3", "Multiply Two Matrices"),
    ("4", "Transpose a Matrix"),
    ("5", "Exit"),
)


def get_dimensions(matrix_name):
    """Prompt the user for valid row and column counts and return them as a tuple."""
    while True:
        try:
            rows = int(input(f"Enter number of rows for {matrix_name}: "))
            cols = int(input(f"Enter number of columns for {matrix_name}: "))
            if rows > 0 and cols > 0:
                return (rows, cols)
            print("Rows and columns must be positive integers. Try again.")
        except ValueError:
            print("Invalid input! Please enter whole numbers only.")


def input_matrix(matrix_name):
    """Build and return a matrix as a nested list from user input."""
    rows, cols = get_dimensions(matrix_name)
    matrix = []

    print(f"\nEnter elements for {matrix_name} ({rows}x{cols}):")
    for i in range(rows):
        row = []
        for j in range(cols):
            while True:
                try:
                    val = float(input(f"  Element [{i + 1}][{j + 1}]: "))
                    if val.is_integer():
                        val = int(val)
                    row.append(val)
                    break
                except ValueError:
                    print("  Invalid number! Please enter a numeric value.")
        matrix.append(row)

    return matrix


def get_shape(matrix):
    """Return the (rows, cols) shape of a matrix as a tuple."""
    return (len(matrix), len(matrix[0]))


def display_matrix(matrix, title="Result Matrix"):
    """Display a matrix in a neat aligned grid using string formatting."""
    header = f"--- {title.upper()} ---"
    print(f"\n{header}")
    for row in matrix:
        formatted_row = "  ".join(f"{str(val):>6}" for val in row)
        print(f"| {formatted_row} |")
    print("-" * len(header))




def add_matrices(matrix_a, matrix_b):
    """Add two matrices of identical dimensions."""
    shape_a = get_shape(matrix_a)
    shape_b = get_shape(matrix_b)

    if shape_a != shape_b:
        print(f"\nError: Cannot add matrices of shapes {shape_a} and {shape_b}.")
        print("Both matrices must have the exact same dimensions.")
        return None

    rows, cols = shape_a
    result = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(matrix_a[i][j] + matrix_b[i][j])
        result.append(row)

    return result


def subtract_matrices(matrix_a, matrix_b):
    """Subtract matrix_b from matrix_a."""
    shape_a = get_shape(matrix_a)
    shape_b = get_shape(matrix_b)

    if shape_a != shape_b:
        print(f"\nError: Cannot subtract matrices of shapes {shape_a} and {shape_b}.")
        print("Both matrices must have the exact same dimensions.")
        return None

    rows, cols = shape_a
    result = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(matrix_a[i][j] - matrix_b[i][j])
        result.append(row)

    return result
