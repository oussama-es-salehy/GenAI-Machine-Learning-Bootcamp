#1
list=[1,2,3,4]
item=9
index=2
list.insert(index,item)

#2
name="oussama es salehy"
n_count=name.count(" ")
print (n_count)

#3
text = "Hello World"
upper = 0
for c in text:
     if c.isupper():
          upper+=1
lower = 0
for c in text:
     if c.islower():
          lower+=1
print(upper, lower)

#4
def my_sum(lst):
    total = 0
    for n in lst:
        total += n
    return total

print(my_sum([1, 5, 4, 2]))

#5
def find_max(lst):
    max_val = lst[0]
    for n in lst:
        if n > max_val:
            max_val = n
    return max_val

print(find_max([0, 1, 3, 50]))

#6
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(4))

#7
def list_count(lst, item):
    count = 0
    for i in lst:
        if i == item:
            count += 1
    return count

print(list_count(['a', 'a', 't', 'o'], 'a'))


#8
import math
def norm(lst):
    return math.sqrt(sum(x ** 2 for x in lst))
print(norm([1, 2, 2]))

#8
def is_mono(lst):
    if lst == sorted(lst) or lst == sorted(lst, reverse=True):
        return True
    else:return False

print(is_mono([7, 6, 5, 5, 2, 0]))
print(is_mono([2, 3, 3, 3]))
print(is_mono([1, 2, 0, 4]))

#9
def longest_word(lst):
    return max(lst, key=len)
def longest_word2(lst):
    max_word=lst[0]
    for word in lst:
        if len(word)>len(max_word):
            max_word=word
    return max_word

print(longest_word2(["one", "three", "seventeen"]))


#11
data = [1, "hello", 3, "world", 5]
ints = [x for x in data if isinstance(x, int)]
strings = [x for x in data if isinstance(x, str)]
print(ints, strings)

#12
def is_palindrome(s):
    s = s.lower()
    for i in range(int(len(s)/2)):
        if s[i]==s[len(s)-1-i]:
            continue
        else :return False
    return True

print(is_palindrome("radar"))
print(is_palindrome("John"))

#13
def sum_over_k(sentence, k):
    return sum(1 for w in sentence.split() if len(w) > k)

print(sum_over_k("Do or do not there is no try", 2))

#14
def dict_avg(d):
    return sum(d.values()) / len(d)

print(dict_avg({'a': 1, 'b': 2, 'c': 8, 'd': 1}))

#15
def common_div(x,y):
    return [i for i in range(2, min(x, y) + 1) if x%i==0 and y%i==0]


print(common_div(10,20))

#16
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(11))

#17
def weird_print(lst):
    return [val for idx, val in enumerate(lst) if idx % 2 == 0 and val % 2 == 0]

print(weird_print([1, 2, 2, 3, 4, 5]))

#######18
def type_count(**kwargs):
    counts = {}
    for key in kwargs:
        vtype = type(kwargs[key]).__name__
        if vtype in counts:
            counts[vtype] += 1
        else:
            counts[vtype] = 1
    return counts

print(type_count(a=1, b='string', c=1.0, d=True, e=False))


#19
def my_split(s, sep=" "):
    parts = []
    word = ""
    for ch in s:
        if ch == sep:
            if word:
                parts.append(word)
                word = ""
        else:
            word += ch
    if word:
        parts.append(word)
    return parts

print(my_split("oussama es salehy"))

#20
def hide_password(pwd):
    return "*" * len(pwd)

print(hide_password("mypassword"))


