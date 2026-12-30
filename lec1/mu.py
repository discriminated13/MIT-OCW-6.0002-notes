#mu -> my understanding
class Stolen(object) :
	def __init__ (self, name, space, price):
		self.n = name
		self.s = space
		self.p = price
	def get_name(self) :
		return self.n
	def get_space(self) :
		return self.s
	def get_price(self) :
		return self.p
	def get_value(self) :
		return (self.p / self.s)
	def __str__(self) :
		return self.n + ": <[" + str(self.s) + ", " + str(self.p) + "]>"

def build_list(name, space, sp) :
	"""
	name is a list of strings
	space and sp is the list on ints
	returns list of stolen objects
	"""
	s = []
	if len(name) == len(sp) :
		for i in range(len(sp)) :
			s.append(Stolen(name[i], space[i], sp[i]))

	return s

def greedy (stolen, keyfn, maxspace) :
	"""
	stolen is a list of Stolen object
	keyfn is a function which is used to sort names
	max space is the space in the bag
	"""
	items = sorted(stolen, key = keyfn, reverse = True)
	totalPrice = 0
	ttlSpace = 0
	r = []
#	for i in items :
#		print(i)
	for i in range(len(items)) :
		if (items[i].get_space() + ttlSpace) <= maxspace :
			ttlSpace = ttlSpace + items[i].get_space()
			totalPrice = totalPrice + items[i].get_price()
			r.append(items[i])
#	print(len(r))
	return r, totalPrice

def test_greedy (stolen, ms) :
	items, profit = greedy(stolen, Stolen.get_price, ms)
	print("Total Profit:", profit)
	for i in range(len(items)) :
		print(items[i])


to_steal = ["Fan", "Light", "Jewelery", "Cash", "Phone", "Laptop"]
space = [180, 220, 20, 30, 40, 80]
sp = [50, 20, 1000, 500, 500, 700]

stolen = build_list(to_steal, space, sp)

test_greedy(stolen, 200)
