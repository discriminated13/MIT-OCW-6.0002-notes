def factorial(n) :
	"""
	n is a number
	returns n!
	"""
	if n == 0 :
		return 1
	elif n == 1 :
		return 1
	elif n == 2 :
		return 2
	else :
		return n * factorial(n - 1)

def ramanujan(n) :
	"""
	n is the number of iterations
	returns values of pi
	"""
	c = 2 * (2 ** 0.5)
	c1 = c / 9801

	rpi = 0
	for i in range(n + 1) :
		rpi = rpi + (((factorial(4 * i)) * (1103 + 26390 * i)) / ((factorial(i) ** 4) * (396 ** (4 * i))))
#		print((24 * (1103 + 26390 *  i)))
#		print("")
#		print(((factorial(n) ** 3) * (396 ** (4 * i))))
#		print("")
#		print((396 ** (4 * i)))

	xpi = rpi * c1
	pi = 1 / xpi
	return pi

def traditional(n) :
	"""
	n is the no. of iters
	returns pi
	"""
	pi = 0
	for i in range(n + 1) :
		pi = pi + (((-1) ** i) / ((2 * i) + 1))

	pi = 4 * pi
	return pi

n = 1000000
print(ramanujan(1))
print(traditional(n))
