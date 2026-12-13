# CSCI 3212 Lab 1

## Fibonacci numbers

Source: https://en.wikipedia.org/wiki/Fibonacci_sequence  

The Fibonacci sequence is a sequence of numbers where:  
1. The first and second numbers are both ``1``, that is, ``fibonacci(1) = fibonacci(2) = 1``
2. The numbers that follow are the sum of the previous TWO numbers, so  
``fibonacci(3) = fibonacci(2) + fibonacci(1) = 1 + 1 = 2``  
``fibonacci(4) = fibonacci(3) + fibonacci(2) = 2 + 1 = 3``.

```
TODO: Answer the following questions:
fibonacci(5) = 5
fibonacci(6) = 8
fibonacci(7) = 13
fibonacci(8) = 21
fibonacci(9) = 34
```

## Basic implementation

Let's take a look at an implementation:
```python
def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)
```
You can also find this in ``algorithms-labs-gw26/lab1/fibonacci.py``, and run it: 
```bash
cd algorithms-labs-gw26/lab1
python fibonacci.py
```
The code version also tells you how much time does it take to complete each calculation.
```
TODO:
1. Explain what the code above is doing.
A: It adds the two previous Fibonacci numbers until it reaches a base case.
2. What happens if we remove the "if ... return ..." and only keep the last line?
A: It recurses until Python raises RecursionError.
3. What is fibonacci(20)? how much time did it take to calculate that?
A: 6,765 in about 0.00052 seconds.
4. What is fibonacci(30)? how much time did it take to calculate that?
A: 832,040 in about 0.065 seconds.
5. How much time did it take you to calculate fibonacci(40)? (this might take a while...)
A: About 8.12 seconds (102,334,155).
```

## How many function calls?

Modify ``fibonacci_counting.py`` so that it does the same calculation as ``fibonacci.py``, but it also counts how many times the function ``fibonacci(n)`` had to be called. Then answer the following:
```
TODO:
1. How many function calls does fibonacci(1) take?
2. How many function calls does fibonacci(5) take?
3. How many function calls does fibonacci(10) take?
4. Why is it so slow? Where does the complexity come from?
5. Is this O(n)? is this O(2^n)? Why?
6. Is this Ω(n)? Why?

1. 1 call.
2. 15 calls.
3. 177 calls.
4. Two branches repeatedly solve the same subproblems.
5. No to O(n). Yes to O(2^n), since there are at most two branches per level.
6. Yes. The n-1 branch alone takes n calls.
```

## Memoization Optimization

Take a look at ``fibonacci_memoized.py``, where memoization is used.
```
TODO:
1. How is this one different from the previous one?
2. How much time does it take to calculate fibonacci(30)?
3. Why is it often faster?
4. Also modify this file to count: how many times the function had to be called for fibonacci(30)?
5. Is this O(n)? is this O(2^n)? Why?
6. Is this Ω(n)? is this Ω(2^n)? Why?

1. It caches previously computed Fibonacci values.
2. About 0.000037 seconds on this run.
3. Each non-base subproblem is computed only once.
4. 59 calls with an empty cache, including cache hits.
5. O(n), and therefore also O(2^n) as a looser upper bound.
6. Ω(n), since the first calculation reaches each index. It grows too slowly for Ω(2^n).
```

## Extension: Staircase Problem

Implement ``fibonacci_threeway.py``, where:
1. The first, second, and third numbers are ``1``.
2. The numbers afterwards are the sum of the previous **THREE** numbers, instead of two.
3. Your implementation should be optimized, taking less than 1 second to calculate ``fibonacci_threeway(50)``.

`fibonacci_threeway(50)` returned `4045078385041` in about 0.000011 seconds.

## Optional, challenge problems
1. Instead of recursion, implement ``fibonacci(n)`` using iteration instead.
2. ``fibonacci_memoized.py`` fails if you give it a very large input number such as one million - why? Try fixing it.
3. There is an even faster way to calculate fibonacci numbers, in (almost) O(1) time. Read Wikipedia and try to implement it, or if you like a big challenge, implement it without looking it up.

1. Iteration keeps two running values and avoids recursion:

   ```python
   def fibonacci_iterative(n):
       a, b = 0, 1
       for _ in range(n):
           a, b = b, a + b
       return a
   ```

2. Recursive memoization reaches Python’s recursion limit. The iterative version handles one million. Inspect its bit length to avoid Python’s limit on converting huge integers to decimal strings.
3. Fast doubling computes the result with O(log n) doubling steps. Arithmetic on the growing integers still takes time.

   ```python
   def fibonacci_fast(n):
       if n <= 0:
           return 0
       a, b = 0, 1
       for bit in bin(n)[2:]:
           even = a * (2 * b - a)
           odd = a * a + b * b
           if bit == "0":
               a, b = even, odd
           else:
               a, b = odd, even + odd
       return a
   ```
