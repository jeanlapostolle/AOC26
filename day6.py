from input import openFile
from collections import defaultdict

lines = openFile("day6.txt").readlines()

d_count = defaultdict(list)
for line in lines:
	line = line.strip()
	x, ys = line.split("-")
	d_count[x] += ys.split(",")


def define_non_dir_count(count, blacklist):
	non_directionnel_count = defaultdict(int)

	for d in count:
		if d not in blacklist:
			for x in count[d]:
				non_directionnel_count[d] += 1 if x not in blacklist else 0


	for k, v in count.items():
		if k in blacklist:
			continue
		for i in v:
			if i not in blacklist:
				non_directionnel_count[i] += 1
	return non_directionnel_count


def value_in_tour(count):
	tour = []
	for k, v in count.items():
		if v <= 3:
			tour.append(k)
	return tour


ndc = define_non_dir_count(d_count, [])
tour = value_in_tour(ndc)
blacklist = set()
i = 0
while len(tour) > 1:
	i += 1
	if '1' in tour: print(f"ID 1 in couche {i}")
	if '2' in tour: print(f"ID 2 in couche {i}")
	if '3' in tour: print(f"ID 3 in couche {i}")
	if '2026' in tour: print(f"ID 2026 in couche {i}", len(tour), ndc)


	blacklist= blacklist.union(set(tour))
	ndc = define_non_dir_count(d_count, blacklist)
	tour = value_in_tour(ndc)

print(ndc)

