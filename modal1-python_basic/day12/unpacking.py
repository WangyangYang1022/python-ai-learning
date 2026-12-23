application=['zs',15,19000]
name,age,amount=application
print(name)
print(age)
print(amount)

application2=('zs',15,'a.pdf','b.pdf','c.pdf')
name,age,*files=application2
print(name)
print(age)
print(files)