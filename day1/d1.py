from collections import Counter

# Load the data from the file
file_path = "day1/input.txt"  # Replace with the actual file path
with open(file_path, 'r') as f:
    line = f.readlines()

sum=50
previous_sum=50
def parse_dial(line: str) -> int:
    line = line.strip()          # remove whitespace
    direction = line[0]          # 'L' or 'R'
    value = int(line[1:])        # remaining digits -> int


    if direction == 'L':
        return -value
    elif direction == 'R':
        return value
    else:
        raise ValueError(f"Invalid direction: {direction}")


def pass_zero(sum, previous_sum):
    diff = sum-previous_sum
    times = abs(diff//100)
    times = int(times)
    return times



zero1 = 0
zero2 = 0

for i in line:
#    print (parse_dial(i))
    zero2 += pass_zero(parse_dial(i), sum) # count how many times we passed zero and add them together for part 2
    print(parse_dial(i), zero2)
    sum += parse_dial(i) 
 #   sum2 =  sum % 100 # check if we sum is 0 or multiple of 100 (i.e. the dialer is on position 0)
    #zero_string +=str(pass_zero(sum, previous_sum))
    sum = sum% 100
 #   previous_sum = sum
    # print (sum)
    
    if sum == 0:
        zero1 += 1
print ('The answer foor part 1 is', zero1)
print ('Times passing zero is', zero2)

a= zero2+zero1
print ('Answer to part 2 is ', a)
#print ('Answer to part 2 is ', len(zero_string2)+len(zero_string)))

#print (zero_string)