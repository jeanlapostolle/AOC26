from input import openFile

f = openFile("day3.txt")

maps = [line.strip() for line in f.readlines()]

def count_square_in(pos, maps):
	squares = 0
	row = maps[pos[0]]
	for j, terrain in enumerate(row[pos[1]:]):
		if terrain == "#":
			square_size = j
			if square_size == 0:
				continue
			if pos[0] + square_size >= len(maps):
				continue
			if pos[1] + square_size >= len(row):
				continue
			if maps[pos[0]+square_size][pos[1]+square_size] == "#" and maps[pos[0]+square_size][pos[1]] == "#":
				squares += 1
	return squares




total_squares = 0
for i, row in enumerate(maps):
	for j, terrain in enumerate(row):
		if terrain == "#":
			total_squares += count_square_in((i, j), maps)

print(total_squares)

# part b


def count_rotated_square(pos, maps):
	squares = 0
	for i, row in enumerate(maps[pos[0]+1:]):
		for j, terrain in enumerate(row[pos[1]+1:]):
			if terrain != "#":
				continue

			tr = (i + 1, j + 1)
			A = pos[0] + tr[0], pos[1] + tr[1]
			B = pos[0] + tr[0] + tr[1], pos[1] - tr[0] + tr[1]
			C = pos[0] + tr[1], pos[1] - tr[0]


			if B[0] >= len(maps) or B[0] < 0 or B[1] >= len(maps[0]) or B[1] < 0:
				continue
			if C[0] >= len(maps) or C[0] < 0 or C[1] >= len(maps[0]) or C[1] < 0:
				continue

			if maps[B[0]][B[1]] == "#" and maps[C[0]][C[1]] == "#":
				squares += 1
	return squares







for i, row in enumerate(maps):
	for j, terrain in enumerate(row):
		if terrain == "#":
			total_squares += count_rotated_square((i, j), maps)

print(total_squares)