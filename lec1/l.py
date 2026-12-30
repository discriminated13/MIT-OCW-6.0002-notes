#while the backpack is not full put the best available in bag

class food(object) :
	def __init__ (self, name, value, calorie) :
		self.n = name
		self.v = value
		self.c = calorie
	def get_name(self) :
		return self.n
	def get_value(self) :
		return self.v
	def get_calorie(self) :
		return self.c
	def get_density(self) :
		return (round(self.get_value() / self.get_calorie(), 2))
	def __str__ (self) :
		return self.n + ": <[" + str(self.v) +", "+str(self.c) + "]>"

def build_menu(names, values, calories) :
	"""
	names is a list of strs
	values & calories are the list of ints
	returns a list of food object
	"""
	m = []
	if len(names) == len(values) :
		for i in range(len(names)) :
			m.append(food(names[i], values[i], calories[i]))
	return m

def greedy(items, maxCost, keyFunction) :
	"""
	items is a list
	maxCost >= 0 & keyFunction maps elems of items to nums
	"""
	icopy = sorted(items, key = keyFunction, reverse = True)

	res = []
	tv = 0
	tc = 0

	for i in range(len(icopy)) :
		if (tc + icopy[i].get_calorie()) <= maxCost :
			res.append(icopy[i])
			tc = tc + icopy[i].get_calorie()
			tv = tv + icopy[i].get_value()

	return (res, tv)

def test_greedy(items, constraint, keyfn) :
	taken, val = greedy(items, constraint, keyfn)
	print("Total value of items taken =", val, "max calorie count:",constraint)
	for i in taken :
		print("" , i)

def test_greedeis(item, m) :
	print("By Value:")
	test_greedy(item, m, food.get_value)
	print("-----------------------------------")
	print("By Calorie:")
	test_greedy(item, m, inv_calorie)
	print("-----------------------------------")
	print("By Density:")
	test_greedy(item, m, food.get_density)

def inv_calorie(x) :
	return 1 / x.get_calorie()

names = ["wine", "beer", "pizza", "burger", "fries", "cola", "apple", "donut"]
values = [10, 20, 30, 40, 50, 60, 70, 80]
calories = [1, 2, 3, 4, 5, 6, 7, 8]
menu = build_menu(names, values, calories)

#for i in menu :
#	test_greedy(names, 750, i.get_calorie())
#	print(i.get_name())
#print(greedy(names, 800, values))
#d = food(["wine"], [89], [123])
#print(food.get_calorie(d))
test_greedeis(menu, 10)
