import singal_object

s=singal_object.Singleton("1")
s2=singal_object.Singleton("2")
print(s is s2)
print(s)
print(s2)