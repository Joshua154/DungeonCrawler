def printtext(text):
	str(text)
	filepath = "ascii_text/" + text + ".txt"
	temptext=open(filepath, mode='r')
	temptext=temptext.readlines()

	for line in temptext:
		print(line)


