#My imports
import math
#User input here
while True:
  try:
    data_input = input('Insert data here: ')
    data_strip = data_input.replace(',', '').replace('\n', '')
    data_set = [int(x) for x in data_strip.split()]
    data_set_len = len(data_set)
    if data_set_len < 2:
      print('Data should be more than that')
      continue
    else:
      break
  except IndexError:
    print('Data should be more than that')
  except ValueError:
    print('PLEASE PUT A CORRECT DATA!!')
    continue
#data_set details
print(f'[min: {min(data_set)}] [max: {max(data_set)}]')
print(f'Items: {data_set_len}')
#Check digit here
one_digits = [value for value in data_set if value >= 1 and value <= 9]
two_digits = [value for value in data_set if value >= 10 and value <= 99]
three_digits = [value for value in data_set if value >= 100 and value <= 999]
four_digits = [value for value in data_set if value >= 1000 and value <= 9999]
five_digits = [value for value in data_set if value >= 10000 and value <= 99999]
six_digits = [value for value in data_set if value >= 100000 and value <= 999999]
select_digits = len(one_digits), len(two_digits), len(three_digits), len(four_digits), len(five_digits), len(six_digits)
if max(select_digits) == select_digits[0]:
  rounded = 10 ** 0
if max(select_digits) == select_digits[1]:
  rounded = 10 ** 1
if max(select_digits) == select_digits[2]:
  rounded = 10 ** 1
if max(select_digits) == select_digits[3]:
  rounded = 10 ** 2
if max(select_digits) == select_digits[4]:
  rounded = 10 ** 2
if max(select_digits) == select_digits[5]:
  rounded = 10 ** 3
#Ask for both lowest and highest
while True:
  #Ask for lowest data possible
  while True:
    ask_lowest = (input('Put lowest data:  {press "Enter" for auto}'))
    try:
      lowest = (int(ask_lowest))
      break
    except ValueError:
      try:
        if ask_lowest == '':
          lowest = math.floor(min(data_set) / rounded) * rounded
          break
      except ValueError:
        print('Please put a number')
        continue
  #Ask for highest data possible
  while True:
    ask_highest = input('Put highest data:  {press "Enter" for auto}')
    try:
      highest = int(ask_highest)
      break
    except ValueError:
      try:
        if ask_highest == '':
          highest = math.ceil(max(data_set) / rounded) * rounded
          break
      except ValueError:
        print('Please put a number')
        continue
  if lowest >= highest:
    print('PLEASE PUT A CORRECT DATA!!')
  else:
    break
print('\n \n')
#Put distance and interval class. Reapeat if both none
while True:
  got_distance = False
  got_intervalclass = False
  #Ask for distance here
  while True:
    distance = input('Put distance:  {press "Enter" for none}')
    try:
      distance = int(distance)
      if distance <= 0:
        print('number should be above 0')
        continue
      else:
        got_distance = True
        break
    except ValueError:
      try:
        if distance == '':
          got_distance = False
          break
      except ValueError:
        print('Please put a number')
        continue
  #Ask for class interval here
  while True:
    interval_class = input('How many interval class?  {press "Enter" for none}')
    try:
      interval_class = int(interval_class)
      if interval_class <= 0:
        print('number should be above 0')
        continue
      else:
        got_intervalclass = True
        break
    except ValueError:
      try:
        if interval_class == '':
          got_intervalclass = False
          break
      except ValueError:
          print('Please put a number')
          continue
  if got_distance == False and got_intervalclass == False:
    print('\n \n Please put atleast a data of {distance} or {class interval}')
    continue
  else:
    break
#find distance if no interval class and vice versa
if got_distance == True:
  interval_class = [i for i in range(lowest, highest, distance)]
  interval_class = len(interval_class)
elif got_intervalclass == True:
  distance = (highest - lowest) // interval_class
  distance = math.floor(distance)
#Analystic
class_num = [n for n in range(1, interval_class+1)]
first_data = [a for a in range(lowest, highest, distance+1)]
final_data = [b for b in range(lowest+distance, highest+distance, distance+1)]
num_in_class = [[x for x in data_set if a <= x <= b] for a, b in zip(first_data, final_data)]
frequency = [len(f) for f in num_in_class]
#Analystic Interface
for n, a, b, f in zip(class_num, first_data, final_data, frequency):
  print(f'{n} [{a}]-[{b}] --> {f}')
#Ask to find a certain number
key2 = True
key3 = True
while key2:
  ask_find = input('Find the amount of data:  {press "Enter" for no} or {type "y" for yes}')
  if ask_find == '':
    break
  elif ask_find == 'y':
    key3 = True
    while key3:
      ask_lowest_value = input('Put the lowest value:').strip()
      try:
        ask_lowest_value = int(ask_lowest_value)
        lowest_value = ask_lowest_value
        while key3:
          ask_highest_value = input('Put the highest value:')
          try:
            ask_highest_value = int(ask_highest_value)
            highest_value = ask_highest_value
            if lowest_value >= highest_value or lowest_value <= 0 or highest_value <= 0:
              break
            else:
              found_num = [value for value in data_set if value <= highest_value and value >= lowest_value]
              found_num_items = len(found_num)
              found_num_percent = round(found_num_items / len(data_set), 5) * 100
              print(sorted(found_num))
              print(f'number of item: {found_num_items}/{data_set_len} --> {found_num_percent}%')
              key3 = False
          except ValueError:
            print('PLEASE PUT A CORRECT NUMBER!!')
            continue
      except ValueError:
        print('PLEASE PUT A CORRECT NUMBER!!')
        continue
  else:
    continue

#Credits
print('\n \n')
print(*f'Thank You For Using My Calculator!')
print(*f'This code is made by: Hzian')
print('Instagram: @hxznium')


