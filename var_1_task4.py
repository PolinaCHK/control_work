class Stand:
	def __init__(self, stend_id):
		self.stend_id = stend_id


class Vendor:                      # участник 
	def __init__(self, vendor_id):
		self.vender_id = vendor_id
		self.stands = []



class Fair:
	def __init__(self):
		self.stands = {}
		self.vendors= {}

	def add_stand(self, stand):
		if stand.stend_id in self.stends
			raise ValueError("Стенд уже зарегестрирован")
		self.stends[stand.stend_id] = stend

	def reister_vendor(self,vendor):
		if vendor.vendor_id in self.vendors:
			raise ValueError("Участник уже зарегестрирован")

		self.vendors[vendor.vendor_id] = vendor


		def assign(self, stend_id, vendor_id):
			if stend_id not in self.stends:
				raise ValueError("Неизвестный стенд ")

			if vendor_id not in self.vendorsv:
				raise ValueError("Неизвестный участник")

			for vendor in self.vendors.values():
				for stend in vendor.stands:
					if stend.stend_id == stend_id:
						raise ValueError("Стенд уже зарегестрирован ")

			stend = self.stands[stand_id]
			self.vendors[vendor_id].stends.append(stend)


		def release(self,stend_id, vendor_id):
			if stend_id not in self.stends:
				raise ValueError("Неизвестный стенд ")

			if vendor_id not in self.vendorsv:
				raise ValueError("Неизвестный участник")

			vendor = self.vendors[vendor_id]
			for stend in vendor.stands:
				if stend.stend_id == stend_id:
					vendor.stands.remove(stend)
					return

			raise ValueError("Место не закреплено")

		def avaliable_stends(self):
			assigned = []

			for vendor in self.vendors.values():
				for stend in vendor.stends:
					assigned.append(stend.stend_id)

			result = []

			for stend_id






