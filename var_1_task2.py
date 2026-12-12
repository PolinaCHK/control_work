class Ticket:
	def __init__(self,price):
		if  not isinstance(price, int):
			raise TypeError("Цена должна быть целым числом")

		if price <= 0:
			raise ValueError("Цена должна быть  больще нуля")

		self.price = price


	def cost(self):
		return self.price

class BalconyTicket(Ticket):
	def __init__(self, price, surcharge):
		if  not isinstance(price, int):
			raise TypeError("Цена должна быть целым числом")

		if price <= 0:
			raise ValueError("Цена должна быть  больще нуля")
		
		if  not isinstance(surcharge, int):
			raise TypeError("Наценка должна быть целым числом")

		if surcharge <=0:
			raise ValueError("Наценка должна быть положительной")

		super().__init__(price)
		self.surcharge = surcharge

	def cost(self):
		return self.price + self.surcharge


class GroupTicket(Ticket):
	def __init__(self, price, count):
		if  not isinstance(price, int):
			raise TypeError("Цена должна быть целым числом")

		if price <= 0:
			raise ValueError("Цена должна быть  больще нуля")
		
		if  not isinstance(count, int):
			raise TypeError("Количство должно быть целым числом")

		if count <=0:
			raise ValueError("Количество должно быть положительной")



		super().__init__(price)
		self.count = count

	def cost(self):
		return self.price * self.count


class BoxOffice:
	def __init__(self):
		self.tickets = []

	def add(self, ticket):
		self.tickets.append(ticket)

	def costs(self):
		rez = []
		for ticket in self.tickets:
			rez.append(ticket.cost())
		return rez


