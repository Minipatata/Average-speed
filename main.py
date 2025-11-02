#Three cyclists are riding at the speed of 10,20,30 km/h. find the average and 
#compare which cyclist is riding slower than the average speed?
cyclist_1=int(input("Enter a number"))
cyclist_2=int(input("Enter a second number"))
cyclist_3=int(input("Enter a third number"))
average=(cyclist_1+cyclist_2+cyclist_3)/3
if cyclist_1<average:
    print("cyclist_1 is slower than the others")
elif cyclist_2<average:
    print("cyclist_2 is slower than the others")
else:
    print("cyclist_3 is slower than the others")