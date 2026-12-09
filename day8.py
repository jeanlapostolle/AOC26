

password = seed

step = 1
while len(password) < start+length:
	password += password[step-1:step+step-1][::-1]
	step += 1

print(password[start-1:start+length-1])