from input import openFile


def is_x_modulable_by(t, i):
	for j in range(0,i):
		f = set()
		for k in t[j::i]:
			f.add(k)
		if "?" in f: f.remove("?")
		if len(f) > 1: return False
	return True

def sequence_max(t):
	for i in range(1, len(t)+1):
		if not is_x_modulable_by(t, i):
			continue
		return i

f = openFile("day4.txt")
lines = f.readlines()
s = 0
for line in lines:
	print(line, sequence_max(line.strip()))
	s += sequence_max(line.strip())

print(s)

line = "".join(lines)
line = "".join(line.split("\n"))
print(sequence_max(line))


