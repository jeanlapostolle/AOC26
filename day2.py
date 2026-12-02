from collections import Counter

from input import openFile

wp_value = {
	'r':0,
	'o':1,
	'y':2,
	'g':3,
	'b':4,
	'v':5
}

def c(n):
	return (n-1)%6 +1

f = openFile("day2.txt")
program = f.readline().strip()

def program_to_distance(program):
	total_distance = c(wp_value[program[0]])
	for waypointA, waypointB in zip(program[:-1], program[1:]):
		distance = wp_value[waypointB] - wp_value[waypointA]
		total_distance += c(distance)
	return total_distance

print(program_to_distance(program))

d = Counter(program)
new_program = ''.join([x*d[x] for x in "rvbgyo"])
print(program_to_distance(new_program))


