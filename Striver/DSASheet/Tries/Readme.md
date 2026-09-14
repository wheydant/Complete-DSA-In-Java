# [TUF Sheet](https://takeuforward.org/dsa/strivers-a2z-sheet-learn-dsa-a-to-z)

## Problems - 

1. [X] [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/description/)

	Clean Explanation [NeetCode](https://www.youtube.com/watch?v=oobqoCJlHA0)

2. [X] [Trie Implementation and Advanced Operations](https://takeuforward.org/data-structure/implement-trie-ii)
3. [X] [Longest Word with All Prefixes](https://www.youtube.com/watch?v=AWnBa91lThI&list=PLgUwDviBIf0pcIDCZnxhv0LkHf5KzG9zp&index=4)
4. [X] [Number of distinct substrings in a string](https://takeuforward.org/data-structure/number-of-distinct-substrings-in-a-string-using-trie)

	Very clever use of Trie

5. [X] [Bit PreRequisites for TRIE Problems](https://www.youtube.com/watch?v=5iyuU4hQFrw&feature=youtu.be)
6. [X] [Maximum XOR of two numbers in an array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/description/)

	Using Just dictionary creates a Memory Exceed Exception better solution is to use `__slots__`
	```md

		It tells Python: **“Instances of this class have these specific attributes.”**

		Normally, a Python object stores its attributes in an instance dictionary called `__dict__`:

		```python
		class TrieNode:
			def __init__(self):
				self.zero = None
				self.one = None

		node = TrieNode()
		print(node.__dict__)
		# {'zero': None, 'one': None}
		```

		That dictionary lets you add new attributes dynamically:

		```python
		node.extra = 10  # Allowed
		```

		With `__slots__`, Python reserves dedicated storage for the named attributes instead of creating an instance dictionary:

		```python
		class TrieNode:
			__slots__ = ("zero", "one")

			def __init__(self):
				self.zero = None
				self.one = None

		node = TrieNode()
		node.zero = TrieNode()  # Allowed
		node.extra = 10         # AttributeError
		```

		| Behavior                 | Normal class               | This class with `__slots__` |
		| ------------------------ | -------------------------- | --------------------------- |
		| Store `zero` and `one`   | In an attribute dictionary | In dedicated slots          |
		| Add arbitrary attributes | Allowed                    | Rejected                    |
		| Instance `__dict__`      | Present                    | Absent                      |
		| Memory per instance      | Higher                     | Lower                       |

		**Why it helped your trie:** you create many `TrieNode` objects, so avoiding a dictionary for every node saves considerable memory. Our change also removed the separate `child` dictionary by using `zero` and `one` directly.

		One detail: `__slots__` declares the attribute names, but **doesn’t initialize their values**—that is why we still assign `None` in `__init__`.

	```

	>**Note :** range(start, end, increment), Bitwise OR Operation `xor |= 1 << i`

7. [X] [Maximum Xor Queries | Trie](https://leetcode.com/problems/maximum-xor-with-an-element-from-array/description/)

	Very cheeky solution