#the for loop
name="soumen"
for i in name:
    print(i)#here end =',' optional if i use end then write print(i,end=',')
    if(i=="u"):#this is use if statement in foor loop
        print("their is something")
#over a list
colours=["red","green","blue"]
for color in colours:
    print(color)
    for i in color:#this is use for loop in foor loop
        print(i)
#in range 1-10 means (0-9)                
for k in range(10):
    print(k)
#this is for 1-10
for k in range(10):
   print(k+1)  
#range for specific length
for k in range(4,10):
    print(k)   
#range for 3 
for k in range(1,12,3):#this is step jump like num 1,4,7
    print(k)   
    