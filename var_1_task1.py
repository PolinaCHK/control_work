class Lift:

	def __init__(self,height):
		if not isinstance(height,int) or isinstance(height, bool):
			raise TypeError("Высота должна быть числом")
		if height > 300	or height < 0:
			raise ValueError("Высота должна быть  от 0 до 300 см")
		self.height = height

	def move(self, delta):
		if not isinstance(delta, int):
			raise TypeError("Изменение высоты должно быть числом")

		if  (self.height + delta) < 0:
			self.height = self.height
			raise ValueError("Невозможный сдвиг")

		else:
			self.height = self.height + delta 




