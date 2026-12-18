# DSA Problems in Python

A collection of Data Structures and Algorithms (DSA) practice problems implemented in Python. This repository is a hands-on learning space for understanding common problem-solving patterns through small, readable programs.

## Repository Structure

```text
DSA-PROBLEMS/
├── arrays/
│   ├── Richest_customer.py
│   ├── Running_sum.py
│   ├── Two_sum.py
│   ├── flatten_array.py
│   └── product_array.py
├── strings/
│   ├── palindrome.py
│   └── reverse_string.py
└── LICENSE
```

## Topics Covered

### Arrays
| File | Problem / Concept | What it practices |
|---|---|---|
| `Richest_customer.py` | Richest Customer Wealth | Summing nested lists and finding the maximum |
| `Running_sum.py` | Running Sum of a 1D Array | Cumulative sum / prefix-sum idea |
| `Two_sum.py` | Two Sum II – Input Array Is Sorted | Two-pointer technique on a sorted array |
| `flatten_array.py` | Flatten an Array | Combining top-level list elements and sorting the result |
| `product_array.py` | Product of Array Except Itself | Nested iteration and multiplication |

### Strings
| File | Problem / Concept | What it practices |
|---|---|---|
| `palindrome.py` | Validating a Palindrome | Comparing characters from both ends with two pointers |
| `reverse_string.py` | Reversing a String | In-place-style character swapping using two pointers |

## Getting Started

### Requirements
- Python 3.9 or later is recommended.
- No third-party packages are required for the current examples.

### Clone the repository

```bash
git clone https://github.com/jillasrivardhan/DSA-PROBLEMS.git
cd DSA-PROBLEMS
```

### Run a solution

Run an individual Python file from the repository root:

```bash
python arrays/Running_sum.py
python arrays/Two_sum.py
python strings/palindrome.py
```

You can also open a file, change its sample input, and run it again to experiment with different cases.

## Learning Approach

1. Read the problem description and identify the input and expected output.
2. Trace the code manually with a small example.
3. Run the program and test additional inputs.
4. Try implementing the solution without looking at the existing code.
5. Consider edge cases such as empty inputs, repeated values, negative numbers, and single-element lists.

## Notes

- These files are learning exercises and include simple demonstrations.
- Some scripts print results using hard-coded sample inputs.
- The current `flatten_array.py` handles a list with one level of nested lists; it is not a recursive flattener.
- The current `product_array.py` compares values rather than indices, so repeated equal values can affect its result. Treat it as an exercise to improve.
- The `Two_sum.py` implementation assumes the input array is sorted and returns the pair of indices using zero-based indexing.

## Contributing

Suggestions and improvements are welcome.

1. Fork the repository.
2. Create a branch for your change.
3. Add a solution or improve an existing one.
4. Test your code with relevant examples.
5. Open a pull request with a short explanation of the change.

When adding a problem, use a descriptive filename and include a short comment describing the problem, approach, and any important assumptions.

## License

See the [`LICENSE`](LICENSE) file for license details.

---

Happy coding and keep practicing!
