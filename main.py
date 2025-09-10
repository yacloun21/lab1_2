def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]



numbers = []
print("Введите числа для сортировки, для завершения ввода введите stop")
while True:
    us_input = input("Число: ")
    if us_input== 'stop':
        break
    else:
        num = int(us_input)
        numbers.append(num)


bubble_sort(numbers)
print("Отсортированный список по возрастанию:", numbers)

