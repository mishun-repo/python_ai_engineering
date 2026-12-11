import copy

## две переменные ссылаются на один объект - [1, 2, 3] и соответственно изменяя объект мы меняет и обе переменные
a = [1, 2 , 3]
b = a
print(b)

a.append(4)
print(b)

## с помощью копирования мы копируем данные полностью вместе с вложенностями
original = {
    1: [1, 2, 3]
}
cloned = copy.deepcopy(original)
original[2] = [3, 4, 5]
print(original)
print(cloned)

## просто copy создаёт поверхносную копию, то есть внутри коппи сложенные данные будут сслылаться как и прежде на один источник
data = {1: ["before", "before", "before"]}
shallow_copy_data = data.copy()
data[1].append("after append")
print(shallow_copy_data)