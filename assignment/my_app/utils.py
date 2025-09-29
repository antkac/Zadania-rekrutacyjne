import random
from datetime import date

def shuffle(word: str) -> str:
	if len(word) <= 3:
		return word
	middle = list(word[1:-1])
	random.shuffle(middle)
	return word[0] + ''.join(middle) + word[-1] + ' '

def randomize_text(text_file):
	output_text = ''
	for line in text_file:
		for word in line.decode('utf-8').split(' '):
			output_text += shuffle(word)
	return output_text

def calculate_age(month:int):
	if 1 <= month <= 12:
		century = 1900
		return month, centur
	elif 21 <= month <= 32:
		century = 2000
		return month - 20, century
	elif 41 <= month <= 52:
		century = 2100
		return month - 40, century
	elif 61 <= month <= 72:
		century = 2200
		return month - 60, century
	elif 81 <= month <= 92:
		century = 1800
		return month - 80, century
	else:
		raise ValueError('Invalid month')

def validate_pesel(pesel: str) -> bool:
	weights = [1,3,7,9,1,3,7,9,1,3]
	product = [int(number) * weight for number, weight in zip(pesel[:10], weights)]
	control = sum(x%10 for x in product)
	control = int(str(control)[-1])
	if control != 0:
		control = 10 - control
	if control != int(pesel[-1]):
		raise ValueError('Invalid Pesel checksum')

	sex = 'female' if int(pesel[9]) % 2 == 0 else 'male'

	year=int(pesel[0:2])
	mm=int(pesel[2:4])
	month, century =calculate_age(mm)
	day=int(pesel[4:6])
	return {'year': year+century, 'month': month, 'day': day, 'sex': sex}
