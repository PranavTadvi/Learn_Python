d1 = {"a": 250, "b": 400, "c": 350}
d2 = {"a": 250, "b": 100, "d": 500}

res = {}


for key, value in d1.items():

    if key not in res:
        res[key] = value

for key, value in d2.items():
    if key in res:
        res[key] = res[key] + value
    else:
        res[key] = value

for i in range(0, len(d1)):
    print(d1[i])
print(res)
