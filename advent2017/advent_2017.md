# Advent of Code 2017
Tags : #python

code it like Joel Gruss

# Day 01

**Compare two contiguous values from a list**
```
zip(l, l[1:])
```
Then address base case (compare head and tail of the list, which is not included in the zip above)

**Compare a value in a list with a value N steps ahead.**
Fixed length search, e.g. such as halfway ahead in an even-sized list. This piece of code wraps around the list :

```
for i, d1 in enumerate(l):
	d2 = l[(i + steps) % len(l)]
```

```
l=[1, 2, 1, 3, 1, 4, 1, 5], steps=4, len(l)=8

i=0, (i+steps)=4 ((i + steps) % len(l))=4
d1=1 && d2=1

i=1, (i+steps)=5 ((i + steps) % len(l))=5
d1=2 && d2=4

i=2, (i+steps)=6 ((i + steps) % len(l))=6
d1=1 && d2=1

i=3, (i+steps)=7 ((i + steps) % len(l))=7
d1=3 && d2=5

i=4, (i+steps)=8 ((i + steps) % len(l))=0
d1=1 && d2=1

i=5, (i+steps)=9 ((i + steps) % len(l))=1
d1=4 && d2=2

i=6, (i+steps)=10 ((i + steps) % len(l))=2
d1=1 && d2=1

i=7, (i+steps)=11 ((i + steps) % len(l))=3
d1=5 && d2=3
```

Joel's way : loop from the position of the list element until the end of the loop. Since this is "halfway", just double the final result (There is A -> B ; then looping over is implicit when doubling, B--> end of list --> start of list --> A)
# Day 02
For each row (list) take compute the minmax difference; then sum all minmaxes together
2nd part : find the two numbers on each line that are divisible (list all combinations, loop through them)

Joel's way : no need to have all combinations, just loop over the list elements (nested for loop, check a,b and b,a pairs)
# Day 03
Numbers are added in a spiral fashion over a Grid. Find the manhatthan distance for N to the center.

Option 1 : Build the grid with all the points and value. Return abs(x) + abs(y)

Joel's way : approximate the target number with square approximation as the bottom right diagonal is composed of odd numbers squares (9, 25, 49 ...) then add proper square length to the target

# Day 04

Valid passhrases are a list of words that cannot be repeated.Given a list of passphrases, how many valid passphrases can you count ?

Just compare the length of the list with the length of the set of the list. If not equals, then it's not valid (as there are duplicates) and counter is not incremented.

Part 2 : make sure there are no anagrams in the list of words. Compare `sorted(w1) == sorted(w2) for w1, w3 in itertools.combinations(words, 2)`

Joel's way: same idea to detect anagrams but used:
```python
num_words = len(words) # bac bldsfk abc
non_anagrams = {tuple(sorted(word)) for words in words}

"""
can't have sets with mutable values inside 

In [1]: set([1,2])
Out[1]: {1, 2}

In [2]: set([[1,2], [2, 3]])
------------------------------------------
TypeError                                 Traceback (most recent call last)
Input In [2], in <cell line: 1>()
----> 1 set([[1,2], [2, 3]])

TypeError: unhashable type: 'list'
"""
```

# Day 05

List of int (instructions), need to jump around :
- positive value to the rights
- negative value to the left
- int of the position = value of the jump
- everytime an index is visited, the value increases by 1
- stop when out of bounds (length of list)

Challenge: changing the list content while looping over it can end up with wrong values.

```python
pos, steps, next_position= 0, 0, 0

while 0 <= pos < len(instructions):

	if instructions[pos] == 0:
	# update instructions and stay at current position
		instructions[pos] += 1
		steps += 1
	
	else:
	# update instructions and move to next position
	next_position = instructions[pos]
	instructions[pos] += 1
	pos += next_position

steps += 1
```

# Day 06
Key ideas :
- copy the list before using it (updating it) to avoid messing up multiple function calls referring to the same input list
- use modulo to wrap around the list using indexes
- keep track of seen items with a `set()`
	- Joel's changes the set to a dict ; I added the dict on top, a bit more cluncky but works
	- remember that lists are not hashable so need to turn them as tuple
Reallocation memory routine.
Input : list of integers, representing memory blocks at each index, with a number of blocks inside. Take max blocks, then redistribute over all memory blocks one at a time

I didn't checked for the tie rule.

Joel's way
```python 
#https://github.com/joelgrus/advent2017/blob/master/day06_redistribution.py
def redistribute(memory: List[int]) -> None:
    NUM_BANKS = len(memory)

    max_blocks = max(memory)
    take_from = min(i for i, value in enumerate(memory) if value == max_blocks)

```
check argmax, if there are multiple value == max_blocks (e.g. 1, 7, 7, 4), then take the lowest index

Also cleaner way to wrap over the list:
``` python   
	num_to_redistribute = max_blocks
    memory[take_from] = 0

    idx = (take_from + 1) % NUM_BANKS

    for _ in range(num_to_redistribute):
        memory[idx] += 1
        idx = (idx + 1) % NUM_BANKS
```
vs
```python
max_index = memory_banks.index(max(memory_banks))
max_value = memory_banks[max_index]

memory_banks[max_index] = 0
for i in range(max_value):
	# cycle over the memory banks list
	memory_banks[(max_index + i + 1) % len(memory_banks)] += 1
```

He used itertools to have an infinite count (called cycle here) 
`for cycle in itertools.count(1): ...`


# Day 07
# Day 08
# Day 09
# Day 10
# Day 11
# Day 12
# Day 13
# Day 14
# Day 15
# Day 16

# Day 17
# Day 18
# Day 19
# Day 20
# Day 21
# Day 22
# Day 23
# Day 24
# Day 25
# Day 26
# Day 27
# Day 28
# Day 29
# Day 30

