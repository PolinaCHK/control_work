class Plant:
	def __init__(self, pot_id, slots):
		if not  isinstance(slots, int) or slots <= 0:
			raise ValueError("Количество мест должно быть положительным ")
		self.pot_id = pot_id
		self.slots = slots 


class Shelf:
	def __init__(self, capacity):
		if not  isinstance(capacity, int) or capacity <= 0:
			raise ValueError("Вместимость должна быть положительной ")
		self._capacity = capacity
		self.plants = []


	@property
	def capacity(self):
		return self._capacity

	@property
	def used_slots(self):
		total = 0
		for plant in self.plants:
			total += plant.slots

		return total


	def add(self, plant):
		for existing in self.plants:
			if existing.pot_id == plant.pot_id:
				raise ValueError("Растение с таким ID уже есть ")

			if self.used_slots + plant.slots > self.capacity:
				raise ValueError("Недостаточно места")

		self.plants.append(plant)

	def remove(self, poy_id):
		for plant in self.plants:
			if plant.pot_id == pot_id:
				self.plants.remove(plant)
				return plant
		raise ValueError("Горшок не найден")
	


class Grinhouse:
	def __init__(self, capacity):
		if not  isinstance(capacity, int) or capacity <= 0:
			raise ValueError("Вместимость должна быть положительной ")
		self.shelf = Shelf(capacity)

	def put(self, plant):
		self.shelf.add(plant)

	def take(self, pot_id):
		return self.shelf.remove(pot_id)

