def f(a, b=2, *args, **kwargs):
    print(a, b, args, kwargs)


f(1)
f(1, 5, 6, 7)
f(1, x=10)
f(*[1, 2, 3], **{"y": 4})
