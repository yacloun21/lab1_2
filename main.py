def bubble_sort(arr, reverse=False):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if not reverse:
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
            else:
                if arr[j] < arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]



numbers = []
print("Введите числа для сортировки, для завершения ввода введите 'stop'")

while True:
    user_input = input("Число: ")
    if user_input == 'stop':
        break
    else:
        num = int(user_input)
        numbers.append(num)


zapros = input("Введите порядок сортировки ('возрастание' для возрастания, 'убывание' для убывания): ")
if zapros == 'возрастание':
    bubble_sort(numbers)
    print("Отсортированный список по возрастанию:", numbers)
elif zapros == 'убываение':
    bubble_sort(numbers, reverse=True)
    print("Отсортированный список по убыванию:", numbers)
else:
    print("Неверный ввод. Сортировка не выполнена.")


