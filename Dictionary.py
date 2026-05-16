#Dictionary basics 

student={
    "name":"Prabal Shivam",
    "City":"Guwahati",
    "Age": 20,
    "rollno":68,
    "name":"Saumya dii"     #So in dict if you add any other key similar to the existing one the last one will be shouwn 
}
    
    
print(type(student))    
print(student["name"])
print(student)
student["City"]= "Banglore"   #if want to update 
print(student)
student["Country:"]= "India"
print(student)
student.pop("Country:")
print(student)
print(student.keys())
print(student.values())
print(student.items())