def cubes(number):
    return number*number*number
def  by_3(number):
    if number %3 == 0:
        return cubes(number)
    else:
        return False
print(by_3(9))
print(by_3(16))