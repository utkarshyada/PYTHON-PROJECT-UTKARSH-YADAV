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


def multiply_matrices(matrix_a, matrix_b):
    """Multiply matrix_a by matrix_b using row-by-column dot product."""
    rows_a, cols_a = get_shape(matrix_a)
    rows_b, cols_b = get_shape(matrix_b)

    if cols_a != rows_b:
        print(f"\nError: Cannot multiply ({rows_a}x{cols_a}) by ({rows_b}x{cols_b}).")
        print("Columns of Matrix A must equal rows of Matrix B.")
        return None

    result = []
    for i in range(rows_a):
        row = []
        for j in range(cols_b):
            cell_sum = 0
            for k in range(cols_a):
                cell_sum += matrix_a[i][k] * matrix_b[k][j]
            row.append(cell_sum)
        result.append(row)

    return result


def transpose_matrix(matrix):
    """Return the transpose of a matrix by swapping rows and columns."""
    rows, cols = get_shape(matrix)
    result = []

    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(matrix[i][j])
        result.append(new_row)

    return result


def display_menu():
    """Print the menu options stored in MENU_OPTIONS."""
    print("\n==============================")
    print("   MATRIX OPERATIONS MENU")
    print("==============================")
    for key, label in MENU_OPTIONS:
        print(f"  {key}. {label}")
    print("==============================")


def main():
    """Run the interactive menu loop."""
    print("Welcome to the Python Matrix Operations Program!")

    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            print("\n[Matrix Addition]")
            mat_a = input_matrix("Matrix A")
            mat_b = input_matrix("Matrix B")
            result = add_matrices(mat_a, mat_b)
            if result is not None:
                display_matrix(mat_a, "Matrix A")
                display_matrix(mat_b, "Matrix B")
                display_matrix(result, "Sum (A + B)")

        elif choice == "2":
            print("\n[Matrix Subtraction]")
            mat_a = input_matrix("Matrix A")
            mat_b = input_matrix("Matrix B")
            result = subtract_matrices(mat_a, mat_b)
            if result is not None:
                display_matrix(mat_a, "Matrix A")
                display_matrix(mat_b, "Matrix B")
                display_matrix(result, "Difference (A - B)")

        elif choice == "3":
            print("\n[Matrix Multiplication]")
            mat_a = input_matrix("Matrix A")
            mat_b = input_matrix("Matrix B")
            result = multiply_matrices(mat_a, mat_b)
            if result is not None:
                display_matrix(mat_a, "Matrix A")
                display_matrix(mat_b, "Matrix B")
                display_matrix(result, "Product (A x B)")

        elif choice == "4":
            print("\n[Matrix Transpose]")
            mat = input_matrix("Matrix")
            result = transpose_matrix(mat)
            display_matrix(mat, "Original Matrix")
            display_matrix(result, "Transposed Matrix")

        elif choice == "5":
            print("\nExiting program. Thank you!")
            break

        else:
            print("\nInvalid choice! Please select a number between 1 and 5.")


if __name__ == "__main__":
    main()
