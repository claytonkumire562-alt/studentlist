#list of the students
students = ["brenda","busa","musa","cecilia","clayton",
             "bandile","lungile","thabo","fadzai","simphiwe",
             "sambulo","mehluli","nkosi","pelagia","thembi",
             "munyae","mngcini","sandile","theo","richie"]

#making a variable
name = input("what is your name: ")

#if and else(then)statement,variable and index(position)
if name in students:
    position = students.index(name) + 1
    print(name,"is number",position,"in the students")
else:
    print("student not found,please check in the list")