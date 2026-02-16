### CS 22B Module 01 - Homework 1
### Name: Wesley Kieu

### This template is for Homework #01 reviewing the material we covered in Module 01 Essentials for CS 22B.

### root folder if applicable
# root='/path/to/folder/'

##### Problem 1: Trim adapter reads and validate bases
## 1. Write a script that reads in adapter_reads.txt line by line and remove the first 14 base pair (characters) that are the adapters. 
## 2. Validate if the read is valid by ensuring that all the characters are in {A,T,C,G}. ie., Not another character eg N.
## 3. Write the valid trimmed reads to a new file, clean_reads.txt, and the invalid reads in another new file,  bad_reads.txt. 
## 4. Print as output, the number of valid and invalid reads. 

with open('adapter_reads.txt', 'r') as infile:
    reads = infile.readlines()

valid_count = 0
invalid_count = 0

valid_reads = []
invalid_reads = []

for read in reads:
    trimmed_read = read.strip()[14:]
    valid_bases = set('ATCG')
    if all(base in valid_bases for base in trimmed_read):
        valid_reads.append(trimmed_read)
        valid_count += 1
    else:
        invalid_reads.append(trimmed_read)
        invalid_count += 1

with open('clean_reads.txt', 'w') as clean_file:
    for read in valid_reads:
        clean_file.write(read + '\n')

with open('bad_reads.txt', 'w') as bad_file:
    for read in invalid_reads:
        bad_file.write(read + '\n')

print(f"Number of valid reads: {valid_count}")
print(f"Number of invalid reads: {invalid_count}")



##### Problem 2: List comprehension statistic
## 1. Using the valid trimmed reads from problem 1, create a list comprehension command that returns the length of each valid read. 
## 2. Create a second list comprehension command that returns the GC% of each valid read (ie., GC.count/length). 
## 3. Print as output, the minimum length, max length, and average length of your valid trimmed reads. Additionally, print the average GC% rounded to 3 decimals.


read_lengths = [len(read) for read in valid_reads]

gc_percentages = [(read.count('G') + read.count('C')) / len(read) * 100 for read in valid_reads] # 2

# 3
print(f"\nMinimum length: {min(read_lengths)}")
print(f"Maximum length: {max(read_lengths)}")
print(f"Average length: {sum(read_lengths) / len(read_lengths)}")
print(f"Average GC%: {round(sum(gc_percentages) / len(gc_percentages), 3)}")

##### Problem 3: Dictionary
## 1. Using the valid trimmed reads from problem 1, build a dictionary called 'base_counts' that has the total counts of A, T, C, G across all valid reads. 
## 2. Use a loop that iterates over the dictionary and compute and print the product of the four counts (A*C*T*G).

base_counts = {'A': 0, 'T': 0, 'C': 0, 'G': 0}

for read in valid_reads:
    for base in read:
        base_counts[base] += 1

product = 1
for base, count in base_counts.items():
    product *= count
    print(f"{base}: {count}")

print(f"\nProduct of all base counts (A*T*C*G): {product}")


#### Problem 4: Function and asserts
## 1. Write a function that returns the percentage of any nt (A,T,C,G) in a sequence, rounded to 2 significant figure. 
## 2. Include 3 asserts to test your code including a known case (eg "AATT" with "A" returning 50.00) and a case with 0%.

def nt_percentage(sequence, nt):
    if len(sequence) == 0:
        return 0.0
    count = sequence.count(nt)
    percentage = (count / len(sequence)) * 100

    return round(percentage, 2)


assert nt_percentage("AATT", "A") == 50.0, "Test case 1 failed: AATT with A should be 50.0"
assert nt_percentage("AATT", "C") == 0.0, "Test case 2 failed: AATT with C should be 0.0"
assert nt_percentage("ATCG", "G") == 25.0, "Test case 3 failed: ATCG with G should be 25.0"

print("\nAll asserts passed!")

## Use this sequence as your test sequence
sequence = "TTATAAGCCGATTATAAGCCCGTAACCGGTTAG"

# Test 
print(f"\nTest sequence: {sequence}")
print(f"T percentage: {nt_percentage(sequence, 'T')}%")
print(f"A percentage: {nt_percentage(sequence, 'A')}%")
print(f"C percentage: {nt_percentage(sequence, 'C')}%")
print(f"G percentage: {nt_percentage(sequence, 'G')}%")
