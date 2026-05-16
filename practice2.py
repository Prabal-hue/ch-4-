#Your given a list of programming language 
#[python,Java,C++,Python, Java, C]
#Convert it into a set and print how many uniques language Divya knows

ProgrammingList=["python","Java","C++","python","Java","C"]
print(type(ProgrammingList))

#How to conver a list into a set 
programingset= set(ProgrammingList)
print(type(programingset))
print("Divya knows these many language:", len(programingset))