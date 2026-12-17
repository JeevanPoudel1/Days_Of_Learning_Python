def mystry(n):
    if n <= 1:
        return n

    return mystry(n-1)+ mystry(n-2)

print(mystry(5))