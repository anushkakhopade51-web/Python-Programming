f=open("demo.txt","w")
f.write("Hello Anushka")
f.close()

f=open("demo.txt","r")
print(f.read())
f.close()