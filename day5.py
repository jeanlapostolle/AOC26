from collections import defaultdict

from itertools import product

class Microwave:
	value = 0
	def __init__(self,value=0):
		self.value = value

	def add(self,value):
		return int(str(self.value) + str(value))

	def mult(self,value):
		return self.value * value

	def div(self,value):
		return self.value // value

	def change(self,x, y):
		return int(str(self.value).replace(x,y))

	def backspace(self):
		return self.value // 10

	def oct(self):
		return int(oct(self.value)[2:])


	def do(self, command):
		new_value = 0
		if command == "oct":
			new_value = self.oct()
		elif command == "bksp":
			new_value = self.backspace()
		elif "*" in command:
			new_value = self.mult(int(command.replace("*","")))
		elif "/" in command:
			new_value = self.div(int(command.replace("/","")))
		elif "->" in command:
			x,y = command.split("->")
			new_value = self.change(x, y)
		else:
			new_value = self.add(int(command))

		if new_value < 10000 or new_value == self.value:
			self.value = new_value

	def __repr__(self):
		return "M(" + str(self.value)+ ")"
	def __str__(self):
		return "M(" + str(self.value)+ ")"


commands = ["9", "*9", "/2", "1->9", "oct", "bksp"]
d_res = defaultdict(list)
for i in range(1,4):
	for program in product(commands, repeat=i):
		m = Microwave(0)
		for instruction in program:
			m.do(instruction)
		d_res[m.value].append(program)

print(sum(d_res))



commands = ["9", "*9", "/2", "1->9", "oct", "bksp"]
paths = [([i], Microwave(0)) for i in commands]
for a, (i,m) in enumerate(paths):
	m.do(*i)
print(paths)

d_res = set([0])

while paths != []:

	path, m = paths.pop()


	for instruction in commands:
		mi = Microwave(m.value)
		mi.do(instruction)
		if mi.value not in d_res:
			paths.append([path + [instruction], mi])
			d_res.add(mi.value)

print(sum(d_res))

