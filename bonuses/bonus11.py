def get_temperatures():
    temp = []
    with open('data.txt','r') as file:
        temp = file.readlines()

    return temp

def get_average(data):
    total = 0
    count = 0

    for temp in data:
        if temp.strip('\n').isdigit():
            total += float(temp.strip('\n'))
            count += 1

    return total / count

data = get_temperatures()

print(get_average(data))