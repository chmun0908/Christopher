#File: homework1.py
# 3.1 Variables and Data Types 
a=10
print(a)
print(type(a))
b=1.5
print(b)
print(type(b))
c=3j
print(c)
print(type(c))
d="Hello"
print(d)
print(type(d))
e=[1, 2, 3]
print(e)
print(type(e))
f={"name": "Ellen", "favorite fruit": "Strawberry"}
print(f)
print(type(f))
g = (1, 2)
print(g)
print(type(g))
h = ["apple", "banana", "strawberry"]
print(h)
print(type(h))
i = True
print(i)
print(type(i))
j = None
print(j)
print(type(j))
k = [True, "blue", 12]
print(k)
print(type(k))
l = str(14)
print(l)
print(type(l))
m = 1e4
print(m)
print(type(m))
#1. I found total 9 different types of classes
#2. int, float, complex, str, list, dict, tuple, bool, NoneType
#3. e, h, k are lists. d, l are strings. b and m are floats.
#4. It is string due to str() which is responsible for converting any type of objects to a string representation. 
#5. We can define new variable n which is a complex number. 
n = 1+2j
print(n)
print(type(n))
# 3.2 Booleans
print(10 > 9) # True, 10 is greater than 9
print(10 == 9) # False, 10 is not equal to 9
print(10 <= 9) # False, 10 is not less than 9
print(bool("abc")) # True, non-empty string
print(bool(123)) # True, non-zero number
print(bool(["apple", "cherry", "banana"])) # True, non-empty list
print(bool(True)) # True, the value is True
print(bool(False)) # False, the value is False
print(bool("")) # False, empty string
print(bool(" ")) # True, non-empty string (space character)
print(bool(())) # False, empty tuple
print(bool([])) # False, empty list
print(bool({})) # False, empty dictionary
print(bool(True and False)) # False, both operands need to be True
print(bool(True or False)) # True, at least one operand is True
print(bool(False and False)) # False, both operands are False
print(bool(True or False)) # True, at least one operand is True
print(bool(True or True)) # True, both operands are True
print(bool(False or False)) # False, both operands are False
print(bool(not (False))) # True, negation of False is True
print(bool(not (True)))  # False, negation of True is False
#1. For equality and inequality, the True and False values are returned based on whether the comparison is true or false. For bool() function, the True and False values are returned based on whether there exist an object between bracket or "". But if there exist True or False between them, then it will return the same value. And, or, not works same as conditional statements.
#2. I was surprise by first three lines as I thought bool is mandatory for computing True or False.
print(11 >= 8 and (not(False))) #3
print(bool(True or not(True))) #4
# 3.3 Operators
# 3.3.1 Arithmetic Operators
print(10 + 5) # Addition, outputs 15
print(10 - 5) # Subtraction, outputs 5
print(2 * 4) # Multiplication, outputs 8
print(6 / 3) # Division, outputs 2.0
print(5 % 2) # Modulus, outputs 1
print(3 ** 2) # Exponentiation, outputs 9
print(15 // 2) # Floor Division, outputs 7
# 3.3.2 Comparison Operators
print(5 == 2) # Equal, outputs False
print(10 != 5) # Not Equal, outputs True)
print(2 < 5) # Less than, outputs True
print(12 > 5) # Greater than, outputs True
print(5 <= 6) # Less than or Equal to, outputs True
print(1 >= 10) # Greater than or Equal to, outputs False
# 3.3.3 Assignment Operators
x = 5
x += 5 # Equivalent to x = x + 5
print(x) 
x -= 4 
print(x)# Equivalent to x = x - 3
x *= 3
print(x) # Equivalent to x = x * 2
# 3.3.4 Logical Operators
# and does compute True only when both object are true or otherwise its false. For example, bool(True and True) is True but bool(True and False) is False.
# or does compute True when at least one object is true or otherwise its false. For example, bool(True or False) is True but bool(False or False) is False.
# not does compute the negation of the object. For example, bool(not(True)) is False but bool(not(False)) is True.
# 3.3.5 Extra questions
# 1. The difference between / and // is that / is a division operator which returns float value whereas // is a floor division operator which returns the largest integer value less than or equal to the result.
# 2. The difference between % and // is that % is a modulus operator which returns the remainder of the division whereas // is a floor division operator which returns the largest integer value less than or equal to the result.
# 3. If I have to find the remainder when dividing two numbers, I will use % operator.
# 4. For =, it assigns value to a variable and for other assignment operator like +=, -=, *= performs the calculation. 
my_string = "Hello"
print(my_string)
print(my_string[0])
print(my_string[1])
print(my_string[2])
print(my_string[3])
print(my_string[4])
print(my_string[-1])
print(my_string[1:3])
print(my_string[0:5:2])
print(len(my_string))
print(my_string + "goodbye")
print(my_string * 7)
# 3.4.1 Questions
# 1. Slicing is a way to extract a portion of a string by specifying a range of indices. We write [:] behind the variable we suggested and we assign the number n on either front or back of :. For n>0, it means the first n character and for n<0, it means the last n character. Putting n on the front drop n character while putting n on the back take n character. 
name="Oski"
print("Hello, my name is", name)
print(f"Hello, my name is {name}")
# For second line, the variable name is embedded within the string using curly braces {} and prefixed with f to indicate that it is a formatted string literal.
# 3.5.1 Terminal Commands
# 1. cd which stands for change directory is used to move between different directories in the terminal. e.g) cd ./desktop
# 2. ls which stands for list is used to list all files and directories in the current directory. e.g) homework1 % ls gives hw1_folder
# 3. ls -a is similar to ls but it also shows hidden files and directories that start with a dot (.) e.g) homework1 % ls -a gives homework1.py and hw1_folder
# 4. mkdir which stands for make directory is used to create a new directory. e.g) homework1 % mkdir hw1_folder creates a new folder named hw1_folder inside homework1 directory.
# 5. cat which stands for concatenate is used to display the contents of a file in the terminal. e.g) homework1 % cat homework1.py displays the content of homework1.py file.
# 6. pwd which stands for print working directory is used to display the current directory path in the terminal. e.g) homework1 % pwd gives /Users/christophermun/desktop/python_decal_fa25/homework1
# 7. cd .. is used to move up one directory level in the terminal. e.g) homework1 % cd .. moves from homework1 to python_decal_fa25
# 8. cd . is used to stay in the current directory. e.g) homework1 % cd . stays in homework1 directory.
# 9. cd ~ is used to move to the home directory of the user. e.g) homework1 % cd ~ moves to /Users/christophermun. 
# 10. cp which stands for copy is used to copy files or directories from one location to another. e.g) homework1 % cp homework1.py hw1_folder copies homework1.py file into hw1_folder directory.
# 11. mv which stands for move is used to move or rename files or directories. e.g) homework1 % mv homework1.py hw1_folder moves homework1.py file into hw1_folder directory.
# 12. rm which stands for remove is used to delete files or directories. e.g) homework1 % rm homework1.py deletes homework1.py file from homework1 directory. Instead of deleting, I tested with dummy_file. 
# 13. clear is used to clear the terminal screen. e.g) homework1 % clear clears all previous commands and outputs from the terminal screen.
# 14. grep which stands for global regular expression print is used to search for a specific pattern or string within files or output. e.g) homework1 % grep "print" homework1.py searches for the word "print" in homework1.py file and displays the lines containing that word.
# Extra commands
# 1. Three commandes not listed above are rmdir, touch, nano.
# 1) rmdir - remove directory is used to delete empty directories. e.g) homework1 % rmdir hw1_folder deletes the empty directory named hw1_folder. 
# 2) touch - create an empty file or update the timestamp of an existing file. e.g) homework1 % touch dummy_file creates an empty file named dummy_file in homework1 directory.
# 3) nano - open a simple text editor in the terminal to create or edit files. e.g) homework1 % nano dummy_file opens the dummy_file in nano text editor for editing.
# 2. The difference between ls and ls -a is that ls lists all files & directories in the current directory except hidden files while ls -a lists all files & directories including hidden files start with a dot (.).
# 3. The hidden files are not shown by default when using ls command as they are system or configuration files that users don't need to see or modify frequently. 
# 4. Three flags other than -a are -l, -h, -r. -l for long format displays detailed infor about files & directories such as permissions, ownership, size, and modification date. -h for human-readable displays file sizes in a more readable format using units such as KB, MB, GB instead of bytes. -r for reverse lists files & directories in reverse order. They can be written along with other commands such as ls or rm.

