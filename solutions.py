def is_pallindrom(vstring):
    vstring = "".join(filter(str.isalnum, vstring))
    vstring = vstring.lower()
    if vstring == vstring[::-1]:
        return True
    return False


def sum_number(number):
    total = 0

    while number != 0:
        digit = number % 10
        total = total + digit

        number //= 10
    return total


def reverse_number(number):
    rnumber = 0

    while number != 0 :
        digit = number % 10
        rnumber = rnumber * 10 + digit

        number //= 10
    return rnumber


def get_factors(number):
    factors = [1]

    for i in range(2, number// 2 + 1):
        if number % i == 0:
            factors.append(i)

    return factors

def is_perfect_number(number):
    # perfect number is number where factor of number sums number
    # 28 = 1 2 4 7 14 = 28
    # 6  = 1 2 3 = 6

    return sum(get_factors(number)) == number


def fibo_series(n):
    series = [0,1]
    while n > 0:
        series.append(series[-1] + series[-2])
        n -= 1

    return series

def factorial(n):
    total = 1

    while n != 1:
        total *= n
        n -= 1

    return total

def rfactorial(n):
    if n < 2:
        return 1

    return n * rfactorial(n - 1)


def second_max_with_index(numbers):

    if len(numbers) < 2:
        return numbers

    highest = numbers[0]
    second_highest = highest
    second_highest_index = 0

    for index, number in enumerate(numbers[1:], start=1):
        if number > highest:
            second_highest = highest
            second_highest_index = second_highest_index
            highest = number

        elif number > second_highest and number < highest:
            second_highest = number
            second_highest_index = index

    return second_highest_index, second_highest


def nearest_small(dlist):
    smaller_list = []
    for i, num in enumerate(dlist):
        pv = i - 1
        while pv >= 0 :
            if dlist[pv] < num:
                smaller_list.append(dlist[pv])
                break
            pv -= 1
        if pv < 0 :
            smaller_list.append(-1)
    return smaller_list

def logest_common_prefix(strs: list[str]) -> str:
    prefix = ""
    if strs == []:
        return prefix

    strs.sort()
    prefix = strs[0]
    for word in strs[1:]:
        for i, ch in enumerate(word):
            if i < len(prefix) and ch == prefix[i]:
                continue
            else:
                prefix = prefix[:i]
                break
    return prefix

def reverse_list_in_place(js):
    lft_index, rgt_index = 0, len(js) - 1
    while lft_index < rgt_index:
        js[lft_index], js[rgt_index] = js[rgt_index], js[lft_index]
        lft_index += 1
        rgt_index -= 1

def add_one_to_list(digits: list[int]) -> list[int]:
    carry = 1
    for i in range(len(digits) - 1, -1, -1):
        s = digits[i] + carry
        digits[i] = s % 10
        carry = s // 10
    
    if carry:
        digits = [1] + digits

    return digits


