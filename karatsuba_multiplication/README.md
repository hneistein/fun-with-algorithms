# Coding a Recursive Algorithm using Karatsuba Multiplication

*NOTE: this is purely a learning exercise, used to become familiar with thinking through algorithms and coding them in Python. In reality, the Karatsuba multiplication recursive algorithm does not save clock cycles versus the way we learned how to multiply large numbers in elementary school until the integers reach around 35 digits. Also, CPython handles the decision to multiply two large integers automatically, picking between elementary math and Karatsuba multiplication, and running the math directly in machine code. So, the function that is written for this exercise is not an example of the speed benefits of Karatsuba multiplication per se (due to the overhead of recursion and translating Python to bytecode in every recursive loop versus using the built-in * which translates into, and does everything, in machine code in one pass), it's just an exercise in coding algorithms.*

Input: 2 large positive integers, x and y (script does not handle negative integers)
Output: product of x * y, using Karatsuba multiplication
Karatsuba formula: x * y = 10<sup>n</sup>ac + 10<sup>n/2</sup>(ad+bc) + bd
Return value formula of the karatsuba recursive script: (p1 * (10 ** (2 * m))) + (middle * power_of_10) + p2
Variable definitions:
- x = first integer entered by user
- y = second integer entered by user
- n = the length of the longer integer entered
- m = the midpoint of the longer integer entered
- power_of_10 = 10<sup>m</sup>
- a = the first part of x
- b = the second part of x
- c = the first part of y
- d = the second part of y
- p1 = the first recursive multiplication, passing in a and c (calculates ac in the formula)
- p2 = the second recursive multiplication, passing in b and d (calculates bd in the formula)
- p3 = the third recursive multiplication, passing in a + b and c + d (used in the middle calc)
- middle = p3 - p1 - p2 (used with the power_of_10 to calculate the middle part of the karatsuba formula)

### Example:

x = 5678, y = 1234

Split x and y into n/2-digit numbers (find the midpoint): a = 56, b = 78, c = 12, d = 34

1.  If x = 567890 and y = 1234, pre-pend y with zeros to make it the same size as x: 001234. Then a = 567, b = 890, c = 001, d = 234). 
2. If x and y are odd numbers, you would round the midpoint either up or down, using the same midpoint for both numbers. 
	 - Rounding up example (given a 7-digit number, m = 4): 
		- Upper half (a) = 123 (3 digits)
		- Lower half (b) = 4567 (4 digits)
	- Rounding down example (m = 3):
		- Upper half (a) = 1234 (4 digits)
		- Lower half (b) = 567 (3 digits)

### Code Walkthrough:

1. Recursive functions always have a base case to start. In this case, if x or y are less than 10, then the function returns x * y, no (more) recursion needed.
2. Find n and m: You will always find the midpoint of the largest integer, rounding down using floor division in Python, coded as *max(len(str(x)), len(str(y))) // 2* (max() finds the largest item of an iterable - list, tuple, or string - or the largest of two or more individual values; len finds the length of a string; str() converts the integer to a string value; // 2 divides the result of max(len(str(x)), len(str(y))) by 2, rounding down to the nearest integer)
3. Split x into a and b, and y into c and d using divmod and the calculated power_of_10 (which is 10 to the m power - m being the value found in step 4 above). So for x: divides x by 10<sup>m</sup> and returns the quotient in a and the remainder in b. Coded as *a, b = divmod(x, 10 ** m)*
4. Recursively call the karatsuba algorithm in three parts. Each part is executed until it hits the base case, then the next part is called:
	1. p1 = passing in a and c
	2. p2 = passing in b and d
	3. p3 = passing in a + b and c + d

![Recursive calls walkthrough](image.png)

5. Once the recursions are complete, the results are used to calculate the *middle*. Coded as *middle = p3 - p1 - p2*
6. We now have all the pieces to properly calculate the product using the katasuba algorithm, coded as: *(p1 * (10 ** (2 * m))) + (middle * power_of_10) + p2*

