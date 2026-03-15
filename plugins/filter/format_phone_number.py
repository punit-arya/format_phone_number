def format_phone_number(number):
	return f"({number[:3]}) {number[3:6]} - {number[6:]}"


class FilterModule(object):

	def filters(self):
		return {"format_phone_number": format_phone_number}
