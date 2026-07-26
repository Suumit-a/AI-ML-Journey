# 25 july 2026 - doing some practice for the projects 

groceries = ["tamato", "onion", "satyam bhai","yuvraj bhai"]
print(groceries[0])


                    # # # 26 july 2026            

##list function

lucky_number = [4,5,6,7,8,9,10,11,12,13]
friends = [ "sumit", "yuvraj" , "satyam" , "shubham" , "abhay bhaiya"]
# friends.extend(lucky_number)
# friends.append("creed")
# friends.insert(2,"kartik")
# friends.remove("abhay bhaiya")
print(friends.count("sumit"))

##tuples

coordinates = (4, 5)

##funtions 

def say_hi(name , age):
    print("hello " + name +", you are " + str(age ))

say_hi("sumit" , 17 )
say_hi("yuvraj", 21)

def cube(num):
   return num*num*num
result = cube(4)
print(result)
is_male = False
is_tall = True
if is_male or is_tall:
    print("you are a male or tall or both")
else:
    print("you neighter male or tall ")  

is_male = True
is_tall = False

if is_male and is_tall:
    print("You are a tall male ") 

elif is_male and not(is_tall):
    print("You are not a male but are tall")
else: 
    print("You are either not male or not tall or btoh")        