def capitalize(para):
	words = para.split()
	paragraph = ""
	for word in words:
		paragraph += word.capitalize()+" "

	return paragraph

print(capitalize("hello trevor    wamy! ."))
