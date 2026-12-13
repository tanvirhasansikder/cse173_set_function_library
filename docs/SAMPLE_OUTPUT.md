# Sample Execution Outputs

These transcripts were produced by running the real program (`toolkit.cli.ToolkitCLI`) with scripted keyboard input. What the user typed appears after each prompt. Nothing here was edited by hand.

## Session 1: Set operations (including invalid input and duplicates)

```text
============================================================
  DISCRETE SET & FUNCTION TOOLKIT
  CSE173 - Discrete Mathematics
============================================================

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 1

First, enter the two sets A and B.
Enter set A (e.g. {1, 2, 3}, or 'back' to cancel): 1, 2, 3
Input error: a set must be written in braces, e.g. {1, 2, 3}. Please try again.
Enter set A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2, 3, 3}
Note: duplicate element(s) 3 removed; a set contains each element only once.
A = {1, 2, 3}
Enter set B (e.g. {1, 2, 3}, or 'back' to cancel): {3, 4, 5}
B = {3, 4, 5}

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 1
------------------------------------------------------------
Union: A ∪ B = {x | x ∈ A or x ∈ B}
Result: A ∪ B = {1, 2, 3, 4, 5}

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 2
------------------------------------------------------------
Intersection: A ∩ B = {x | x ∈ A and x ∈ B}
Result: A ∩ B = {3}

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 3
------------------------------------------------------------
Difference: A − B = {x | x ∈ A and x ∉ B}
Result: A − B = {1, 2}

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 4
------------------------------------------------------------
Reverse difference: B − A = {x | x ∈ B and x ∉ A}
Result: B − A = {4, 5}

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 5
------------------------------------------------------------
Symmetric difference: A △ B = (A − B) ∪ (B − A)
Result: A △ B = {1, 2, 4, 5}

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 6
------------------------------------------------------------
Subset: A ⊆ B  means  every element of A is in B
Result: False

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 7
------------------------------------------------------------
Proper subset: A ⊂ B  means  A ⊆ B and A ≠ B
Result: False

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 10
------------------------------------------------------------
Disjoint: A ∩ B = ∅  means  A and B have no common element
Result: False

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 11
------------------------------------------------------------
Cartesian product: A × B = {(a, b) | a ∈ A and b ∈ B}
Result: A × B = {(1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5), (3, 3), (3, 4), (3, 5)}
|A × B| = |A| · |B| = 3 · 3 = 9

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 12
Power set of which set? Enter A or B: A
------------------------------------------------------------
Power set: P(A) = {S | S ⊆ A}
|P(A)| = 2^3 = 8 subsets:
  ∅
  {1}
  {2}
  {3}
  {1, 2}
  {1, 3}
  {2, 3}
  {1, 2, 3}

============================================================
  SET OPERATIONS    A = {1, 2, 3}    B = {3, 4, 5}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: abc
Invalid choice 'abc'. Please enter one of: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 0.
Enter your choice: 0

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 0
Goodbye!
```

## Session 2: Subset, superset and equality

```text
============================================================
  DISCRETE SET & FUNCTION TOOLKIT
  CSE173 - Discrete Mathematics
============================================================

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 1

First, enter the two sets A and B.
Enter set A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2}
A = {1, 2}
Enter set B (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2, 3}
B = {1, 2, 3}

============================================================
  SET OPERATIONS    A = {1, 2}    B = {1, 2, 3}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 6
------------------------------------------------------------
Subset: A ⊆ B  means  every element of A is in B
Result: True

============================================================
  SET OPERATIONS    A = {1, 2}    B = {1, 2, 3}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 7
------------------------------------------------------------
Proper subset: A ⊂ B  means  A ⊆ B and A ≠ B
Result: True

============================================================
  SET OPERATIONS    A = {1, 2}    B = {1, 2, 3}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 8
------------------------------------------------------------
Superset: A ⊇ B  means  every element of B is in A
Result: False

============================================================
  SET OPERATIONS    A = {1, 2}    B = {1, 2, 3}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 9
------------------------------------------------------------
Equality: A = B  means  A ⊆ B and B ⊆ A
Result: False

============================================================
  SET OPERATIONS    A = {1, 2}    B = {1, 2, 3}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 13
Enter set A (e.g. {1, 2, 3}, or 'back' to cancel): {b, a}
A = {a, b}
Enter set B (e.g. {1, 2, 3}, or 'back' to cancel): {a, b, a}
Note: duplicate element(s) a removed; a set contains each element only once.
B = {a, b}

============================================================
  SET OPERATIONS    A = {a, b}    B = {a, b}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 9
------------------------------------------------------------
Equality: A = B  means  A ⊆ B and B ⊆ A
Result: True

============================================================
  SET OPERATIONS    A = {a, b}    B = {a, b}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 7
------------------------------------------------------------
Proper subset: A ⊂ B  means  A ⊆ B and A ≠ B
Result: False

============================================================
  SET OPERATIONS    A = {a, b}    B = {a, b}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 0

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 0
Goodbye!
```

## Session 3: Function classification

```text
============================================================
  DISCRETE SET & FUNCTION TOOLKIT
  CSE173 - Discrete Mathematics
============================================================

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 2

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 3
No function entered yet. Choose option 1 first.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 1
Enter the domain A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2, 3}
A = {1, 2, 3}
Enter the codomain B (e.g. {1, 2, 3}, or 'back' to cancel): {a, b}
B = {a, b}
Enter the mapping (e.g. 1->a, 2->b, or 'back' to cancel): 1->a, 2->b, 3->a
------------------------------------------------------------
Valid function f: A → B
  A = {1, 2, 3}
  B = {a, b}
  f(1) = a
  f(2) = b
  f(3) = a

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 2
------------------------------------------------------------
Injective? NO
f is NOT injective: different inputs share an output.
  Counterexample: f(1) = f(3) = a, but 1 ≠ 3.
  (Pigeonhole principle: |A| = 3 > |B| = 2, so no function A → B can be injective.)

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 3
------------------------------------------------------------
Surjective? YES
f IS surjective (onto): every element of the codomain is the image of at least one input.
  f(A) = {a, b} = B

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 4
------------------------------------------------------------
Bijective? NO
f is NOT bijective, because it is not injective.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 1
Enter the domain A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2, 3}
A = {1, 2, 3}
Enter the codomain B (e.g. {1, 2, 3}, or 'back' to cancel): {x, y, z}
B = {x, y, z}
Enter the mapping (e.g. 1->a, 2->b, or 'back' to cancel): 1->y, 2->z, 3->x
------------------------------------------------------------
Valid function f: A → B
  A = {1, 2, 3}
  B = {x, y, z}
  f(1) = y
  f(2) = z
  f(3) = x

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 5
------------------------------------------------------------
Injective? YES
f IS injective (one-to-one): no two different inputs share the same output.

Surjective? YES
f IS surjective (onto): every element of the codomain is the image of at least one input.
  f(A) = {x, y, z} = B

Bijective? YES
f IS bijective: it is both injective and surjective.
  Every element of B is paired with exactly one element of A, so |A| = |B| = 3 and f has an inverse.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 0

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 0
Goodbye!
```

## Session 4: Invalid mappings

```text
============================================================
  DISCRETE SET & FUNCTION TOOLKIT
  CSE173 - Discrete Mathematics
============================================================

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 2

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 1
Enter the domain A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2, 3}
A = {1, 2, 3}
Enter the codomain B (e.g. {1, 2, 3}, or 'back' to cancel): {a, b}
B = {a, b}
Enter the mapping (e.g. 1->a, 2->b, or 'back' to cancel): 1->a, 1->b, 2->z, 4->a
------------------------------------------------------------
This mapping is NOT a valid function f: A → B:
  - output z of f(2) is not in the codomain
  - input 4 is not in the domain
  - f(1) is not well-defined: it is mapped to both a and b
  - domain element 3 has no image
Definition: every element of A must be mapped to exactly one element of B.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 1
Enter the domain A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2}
A = {1, 2}
Enter the codomain B (e.g. {1, 2, 3}, or 'back' to cancel): {a}
B = {a}
Enter the mapping (e.g. 1->a, 2->b, or 'back' to cancel): 1 -> a 2 -> a
Input error: '1 -> a 2 -> a' is not a mapping; write each pair as input->output, e.g. 1->a. Please try again.
Enter the mapping (e.g. 1->a, 2->b, or 'back' to cancel): 1->a, 2->a
------------------------------------------------------------
Valid function f: A → B
  A = {1, 2}
  B = {a}
  f(1) = a
  f(2) = a

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 5
------------------------------------------------------------
Injective? NO
f is NOT injective: different inputs share an output.
  Counterexample: f(1) = f(2) = a, but 1 ≠ 2.
  (Pigeonhole principle: |A| = 2 > |B| = 1, so no function A → B can be injective.)

Surjective? YES
f IS surjective (onto): every element of the codomain is the image of at least one input.
  f(A) = {a} = B

Bijective? NO
f is NOT bijective, because it is not injective.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 0

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 0
Goodbye!
```

## Session 5: Example demonstrations (functions)

```text
============================================================
  DISCRETE SET & FUNCTION TOOLKIT
  CSE173 - Discrete Mathematics
============================================================

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 3

============================================================
  EXAMPLE DEMONSTRATIONS
============================================================
   1. All 12 set operations on sample sets
   2. The four kinds of functions (with edge cases)
   3. Invalid mappings (why they are not functions)
   0. Back to main menu
Enter your choice: 2
------------------------------------------------------------
EXAMPLE: Injective but not surjective
(Two inputs, three possible outputs: one output must be missed.)
A = {1, 2}    B = {a, b, c}
Mapping typed: 1->a, 2->b
Valid function f: A → B
  A = {1, 2}
  B = {a, b, c}
  f(1) = a
  f(2) = b

Injective? YES
f IS injective (one-to-one): no two different inputs share the same output.

Surjective? NO
f is NOT surjective: some codomain elements are never reached.
  Unreached elements B − f(A) = {c}
  f(A) = {a, b} ≠ B = {a, b, c}
  (Pigeonhole principle: |A| = 2 < |B| = 3, so no function A → B can be surjective.)

Bijective? NO
f is NOT bijective, because it is not surjective.
------------------------------------------------------------
EXAMPLE: Surjective but not injective
(Three inputs, two outputs: two inputs must share an output.)
A = {1, 2, 3}    B = {a, b}
Mapping typed: 1->a, 2->b, 3->a
Valid function f: A → B
  A = {1, 2, 3}
  B = {a, b}
  f(1) = a
  f(2) = b
  f(3) = a

Injective? NO
f is NOT injective: different inputs share an output.
  Counterexample: f(1) = f(3) = a, but 1 ≠ 3.
  (Pigeonhole principle: |A| = 3 > |B| = 2, so no function A → B can be injective.)

Surjective? YES
f IS surjective (onto): every element of the codomain is the image of at least one input.
  f(A) = {a, b} = B

Bijective? NO
f is NOT bijective, because it is not injective.
------------------------------------------------------------
EXAMPLE: Bijective
(Every output is hit by exactly one input.)
A = {1, 2, 3}    B = {a, b, c}
Mapping typed: 1->c, 2->a, 3->b
Valid function f: A → B
  A = {1, 2, 3}
  B = {a, b, c}
  f(1) = c
  f(2) = a
  f(3) = b

Injective? YES
f IS injective (one-to-one): no two different inputs share the same output.

Surjective? YES
f IS surjective (onto): every element of the codomain is the image of at least one input.
  f(A) = {a, b, c} = B

Bijective? YES
f IS bijective: it is both injective and surjective.
  Every element of B is paired with exactly one element of A, so |A| = |B| = 3 and f has an inverse.
------------------------------------------------------------
EXAMPLE: Neither injective nor surjective
(A constant function on a two-element codomain.)
A = {1, 2}    B = {a, b}
Mapping typed: 1->a, 2->a
Valid function f: A → B
  A = {1, 2}
  B = {a, b}
  f(1) = a
  f(2) = a

Injective? NO
f is NOT injective: different inputs share an output.
  Counterexample: f(1) = f(2) = a, but 1 ≠ 2.

Surjective? NO
f is NOT surjective: some codomain elements are never reached.
  Unreached elements B − f(A) = {b}
  f(A) = {a} ≠ B = {a, b}

Bijective? NO
f is NOT bijective, because it is not injective and not surjective.
------------------------------------------------------------
EXAMPLE: Edge case: the empty function f: ∅ → ∅
(No inputs means no collisions, and nothing needs to be reached.)
A = ∅    B = ∅
Mapping typed: (none)
Valid function f: A → B
  A = ∅
  B = ∅
  (no pairs)

Injective? YES
f IS injective (one-to-one): no two different inputs share the same output.
  (Vacuously true: the domain is empty, so there are no inputs that could collide.)

Surjective? YES
f IS surjective (onto): every element of the codomain is the image of at least one input.
  f(A) = ∅ = B
  (Vacuously true: the codomain is empty, so there is no element that needs to be reached.)

Bijective? YES
f IS bijective: it is both injective and surjective.
  Every element of B is paired with exactly one element of A, so |A| = |B| = 0 and f has an inverse.
  (Both sets are empty: f is the empty function, which is its own inverse.)
------------------------------------------------------------
EXAMPLE: Edge case: f: ∅ → {a}
(Vacuously injective, but 'a' is never reached.)
A = ∅    B = {a}
Mapping typed: (none)
Valid function f: A → B
  A = ∅
  B = {a}
  (no pairs)

Injective? YES
f IS injective (one-to-one): no two different inputs share the same output.
  (Vacuously true: the domain is empty, so there are no inputs that could collide.)

Surjective? NO
f is NOT surjective: some codomain elements are never reached.
  Unreached elements B − f(A) = {a}
  f(A) = ∅ ≠ B = {a}
  (Pigeonhole principle: |A| = 0 < |B| = 1, so no function A → B can be surjective.)

Bijective? NO
f is NOT bijective, because it is not surjective.

============================================================
  EXAMPLE DEMONSTRATIONS
============================================================
   1. All 12 set operations on sample sets
   2. The four kinds of functions (with edge cases)
   3. Invalid mappings (why they are not functions)
   0. Back to main menu
Enter your choice: 3
------------------------------------------------------------
EXAMPLE: Not total (an input has no output)
(Every element of the domain must be mapped.)
A = {1, 2, 3}    B = {a, b}
Mapping typed: 1->a, 2->b
This mapping is NOT a valid function f: A → B:
  - domain element 3 has no image
Definition: every element of A must be mapped to exactly one element of B.
------------------------------------------------------------
EXAMPLE: Not well-defined (an input has two outputs)
(Each input must have exactly one output.)
A = {1, 2}    B = {a, b}
Mapping typed: 1->a, 1->b, 2->b
This mapping is NOT a valid function f: A → B:
  - f(1) is not well-defined: it is mapped to both a and b
Definition: every element of A must be mapped to exactly one element of B.
------------------------------------------------------------
EXAMPLE: Output outside the codomain
(Every output must belong to B.)
A = {1, 2}    B = {a, b}
Mapping typed: 1->a, 2->z
This mapping is NOT a valid function f: A → B:
  - output z of f(2) is not in the codomain
Definition: every element of A must be mapped to exactly one element of B.
------------------------------------------------------------
EXAMPLE: Input outside the domain
(Only elements of A may be mapped.)
A = {1, 2}    B = {a, b}
Mapping typed: 1->a, 2->b, 3->a
This mapping is NOT a valid function f: A → B:
  - input 3 is not in the domain
Definition: every element of A must be mapped to exactly one element of B.
------------------------------------------------------------
EXAMPLE: Non-empty domain, empty codomain
(There is nothing to map to, so no function exists.)
A = {1}    B = ∅
Mapping typed: (none)
This mapping is NOT a valid function f: A → B:
  - no function can exist from a non-empty domain to an empty codomain (there is nothing to map to)
Definition: every element of A must be mapped to exactly one element of B.

============================================================
  EXAMPLE DEMONSTRATIONS
============================================================
   1. All 12 set operations on sample sets
   2. The four kinds of functions (with edge cases)
   3. Invalid mappings (why they are not functions)
   0. Back to main menu
Enter your choice: 0

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 0
Goodbye!
```

## Session 6: Cancelling input, keeping a function, large products

```text
============================================================
  DISCRETE SET & FUNCTION TOOLKIT
  CSE173 - Discrete Mathematics
============================================================

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 1

First, enter the two sets A and B.
Enter set A (e.g. {1, 2, 3}, or 'back' to cancel): back
Cancelled. Returning to the main menu.

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 1

First, enter the two sets A and B.
Enter set A (e.g. {1, 2, 3}, or 'back' to cancel): {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
A = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
Enter set B (e.g. {1, 2, 3}, or 'back' to cancel): {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
B = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}

============================================================
  SET OPERATIONS    A = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}    B = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 11
------------------------------------------------------------
Cartesian product: A × B = {(a, b) | a ∈ A and b ∈ B}
Result: A × B has 100 ordered pairs; showing the first 50 in sorted order:
{(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 9), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (2, 9), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 8), (3, 9), (4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), ...}
|A × B| = |A| · |B| = 10 · 10 = 100

============================================================
  SET OPERATIONS    A = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}    B = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 13
Enter set A (e.g. {1, 2, 3}, or 'back' to cancel): {1}
A = {1}
Enter set B (e.g. {1, 2, 3}, or 'back' to cancel): back
Cancelled. A and B are unchanged.

============================================================
  SET OPERATIONS    A = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}    B = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
============================================================
   1. Union  (A ∪ B)
   2. Intersection  (A ∩ B)
   3. Difference  (A − B)
   4. Reverse difference  (B − A)
   5. Symmetric difference  (A △ B)
   6. Subset  (A ⊆ B)
   7. Proper subset  (A ⊂ B)
   8. Superset  (A ⊇ B)
   9. Equality  (A = B)
  10. Disjoint  (A ∩ B = ∅)
  11. Cartesian product  (A × B)
  12. Power set  (P(A) or P(B))
  13. Enter new sets A and B
   0. Back to main menu
Enter your choice: 0

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 2

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 1
Enter the domain A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2}
A = {1, 2}
Enter the codomain B (e.g. {1, 2, 3}, or 'back' to cancel): {a, b}
B = {a, b}
Enter the mapping (e.g. 1->a, 2->b, or 'back' to cancel): 1->b, 2->a
------------------------------------------------------------
Valid function f: A → B
  A = {1, 2}
  B = {a, b}
  f(1) = b
  f(2) = a

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 1
Enter the domain A (e.g. {1, 2, 3}, or 'back' to cancel): {1, 2}
A = {1, 2}
Enter the codomain B (e.g. {1, 2, 3}, or 'back' to cancel): {a}
B = {a}
Enter the mapping (e.g. 1->a, 2->b, or 'back' to cancel): 1->a
------------------------------------------------------------
This mapping is NOT a valid function f: A → B:
  - domain element 2 has no image
Definition: every element of A must be mapped to exactly one element of B.
The previously entered function is still in use: f(1) = b, f(2) = a.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 1
Enter the domain A (e.g. {1, 2, 3}, or 'back' to cancel): {1}
A = {1}
Enter the codomain B (e.g. {1, 2, 3}, or 'back' to cancel): back
Cancelled. The previously entered function is still in use: f(1) = b, f(2) = a.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 4
------------------------------------------------------------
Bijective? YES
f IS bijective: it is both injective and surjective.
  Every element of B is paired with exactly one element of A, so |A| = |B| = 2 and f has an inverse.

============================================================
  FUNCTION CLASSIFICATION
============================================================
   1. Enter a function f: A → B
   2. Check injective (one-to-one)
   3. Check surjective (onto)
   4. Check bijective
   5. Full classification (all three)
   0. Back to main menu
Enter your choice: 0

============================================================
  MAIN MENU
============================================================
   1. Set operations
   2. Function classification
   3. Example demonstrations
   0. Exit
Enter your choice: 0
Goodbye!
```
