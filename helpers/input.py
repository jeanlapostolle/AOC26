from pathlib import Path


def openFile(filename, test=False):
	if test:
		return open(Path("test/") / filename)
	else:
		return open(Path("input/") / filename)

