# Python Assignments

## 1. Student Marks Management (`student_marks_management.py`)
Manages students as `(student_id, name, marks)` tuples stored in a
dictionary keyed by `student_id`. Supports adding a student, displaying
all students, searching by ID, calculating the average marks, listing
students above a given mark, and finding the top scorer. Invalid IDs
(non-positive), duplicate IDs, and out-of-range marks (not 0-100) are
rejected with a clear message.

Run interactively:
    python3 student_marks_management.py

Run tests (14 cases — normal, boundary, invalid input, duplicate ID,
empty dictionary, highest marks, average calculation):
    python3 -m unittest test_student_marks_management.py -v

## 2. Product Inventory Management (`product_inventory_management.py`)
Manages products as `(product_id, product_name, price, quantity)`
tuples stored in a dictionary keyed by `product_id`. Supports adding,
displaying, searching, updating quantity, calculating total inventory
value (price × quantity), listing low-stock products, finding the most
expensive product, and deleting a product. Invalid IDs, duplicate IDs,
negative prices/quantities are rejected with a clear message.

Run interactively:
    python3 product_inventory_management.py

Run tests (19 cases — successful operations, duplicate IDs, invalid
IDs, zero quantity, empty inventory, updating quantity, deleting
products, and boundary values):
    python3 -m unittest test_product_inventory_management.py -v

## Verification
Both test suites were run and all cases pass:
- Student Marks Management: 14/14 tests passed
- Product Inventory Management: 19/19 tests passed
