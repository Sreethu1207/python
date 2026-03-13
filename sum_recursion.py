def rec_sum(numbers):
    if len(numbers)==0:
        return 0
    else:
        total=numbers[0]+rec_sum(numbers[1:])
        return total


print(rec_sum([10,15,20,25]))
