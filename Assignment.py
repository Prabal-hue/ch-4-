#Creat a dictionary storying meaning of 3 english words 
#Creat a set of numbers and show union and intersection with another set 
# Try to add both integer 9 and float 9.0 to a set and observae what happens 

dictionary = {
  "neet": "scame",
  "jee": "engineering exam",
  "airplain": "ship fly in sky",
}

for word, meaning in dictionary.items():
    print(f"{word}: {meaning}")
    
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print("Union:",set_a | set_b)
print("Intersection:", set_a & set_b)    
        
s=set()          
s.add(9) 
s.add(9.0)      
print(s)
print(type(s.add))
