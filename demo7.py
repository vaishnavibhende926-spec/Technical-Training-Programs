print(complex(3)) #3+0j
print(complex(12.5)) #12.5+0j
print(complex(True)) #1+0j
print(complex(False)) #0j
print(complex("5")) #5+0j
print(complex("5.6")) #5.6+0j
print(complex(5,-1)) #5-1j

print(bool(0)) #False
print(bool(15)) #True
print(bool(3.4)) #True
print(bool(0.0)) #false
print(bool(1+2)) #True
print(bool(0+0)) #False
print(bool(-1)) #True
print(bool(False)) #False
print(bool(True)) #True
print(bool()) SyntaxError: invalid syntax
print(bool(-1)) #True