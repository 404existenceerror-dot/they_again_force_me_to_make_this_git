# Test 1

def even_numbers(numbers):
    result = []
    for num in numbers:
        if num % 2 == 0:
            result.append(num)
    return result

# Test 3
def sort_dict_by_values(d):
    sorted_items = sorted(d.items(), key=lambda item: item[1])
    return dict(sorted_items)


