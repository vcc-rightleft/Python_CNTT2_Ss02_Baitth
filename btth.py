import datetime

name = input('Nhập vào tên bệnh nhân: ')
year = int(input('Nhập vào năm sinh: '))
date = int(input("Nhập vào số ngày bị bệnh: "))
temperature = float(input('Nhập vào nhiệt độ cơ thể: '))
price = int(input('Nhập vào chi phí khám bệnh: '))

if name == '':
    print('Tên không được để trống')
if year < 1900 or year > datetime.datetime.now().year:
    print('Năm sinh không hợp lệ')
if date < 0:
    print('Số ngày bị bệnh phải lớn hơn 0')
if temperature < 30 or temperature > 45:
    print('Nhiệt độ cơ thể phải trong khoảng 30 đến 45 ')
if price < 0:
    print('Chi phí khám bệnh phải lớn hơn 0')

age = datetime.datetime.now().year - year
surcharge = price * 10 / 100
total_cost = price + surcharge

status = 'Bình thường'
if temperature >= 38 and date > 3:
    status = 'Nguy hiểm'
elif temperature >= 38:
    status = 'Sốt cao'
elif temperature >= 37.5:
    status = 'Sốt nhẹ'

prioritize = 'Bình thường'
if status == 'Nguy hiểm' and age > 60:
    prioritize = 'Cấp cứu'
elif status == 'Nguy hiểm':
    prioritize = 'Ưu tiên cao'
else:
    prioritize = 'Bình thường'

evaluate = 'Thấp'
if total_cost > 500_000:
    evaluate = 'Cao'

print('---KẾT QUẢ---')
print('Tên: ', name)
print('Tuổi: ', age)
print('Nhiệt độ cơ thể: ', temperature)
print('Số ngày bị bệnh: ', date)
print('==============================')
print('Tình trạng: ', status)
print('Mức độ ưu tiên: ', prioritize)
print('Tổng chi phí: ', total_cost)
print('Mức chi phí: ', evaluate)