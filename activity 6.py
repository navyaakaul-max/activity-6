#ACTIVITY 1 
A = 2
B = 3
C = 10
D = 5 
E = 8
G = (C-D)* (E-B)
print(" Value of (C-D)* (E-B) is ", G)

#ACTIVITY 2 
print("Enter A number (Numerator): ")
numn = int(input())
print("Enter a number (denominator): ")
numd = int(input())
if numn%numd==0:
    print("\n" +str(numn)+" is divisble by" +str(numd))
else: 
    print("\n" +str(numn)+" is not divisble by" +str(numd))

#ACTIVITY 4
a = 10 
b = 20
c = 30
avg = (a + b + c )/3 
print("avg =", avg)
if avg > a and avg > b and avg > c: 
    print("all of them are riding slower than average ")
elif avg > a and avg > c: 
    print(" a and c are riding slower than average")
elif avg > b and avg > c: 
    print(" B and c are riding slower than average")
elif avg > a: 
    print (" a is riding slower than average")
elif avg > b: 
    print(" b is riding slower than average")
else:
    print(" c is riding slower than the average")

#ACTIVITY 3 
mean1 = 38
wrongnumber = 36 
correctnumber = 56 
total_number = 40 
sum = mean1*total_number 
print("sum of 40 numbers : ", sum)
num2=sum-((wrongnumber)-(correctnumber))
print("sum : ", num2)
mean2=num2/total_number
print(mean2)