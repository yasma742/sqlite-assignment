import sqlite3
db=sqlite3.connect("students.db")
cursor=db.cursor()

#need to do the tables now 
cursor.execute("create table if not exists student (studentID INTEGER PRIMARY KEY,name TEXT, age INTEGER)")
cursor.execute("CREATE TABLE IF NOT EXISTS registered_courses (studentID INTEGER, courseID INTEGER)")
cursor.execute("CREATE TABLE IF NOT EXISTS grades (studentID INTEGER, courseID INTEGER, grade REAL)")

# after we did the tables, need to insert data
cursor.execute("INSERT INTO student VALUES (1, 'Yasma', 20)")
cursor.execute("INSERT INTO student VALUES (2, 'Dany', 21)")

cursor.execute("INSERT INTO registered_courses VALUES (1, 101)")
cursor.execute("INSERT INTO registered_courses VALUES (1, 102)")
cursor.execute("INSERT INTO registered_courses VALUES (2, 101)") #need to find the average also

cursor.execute("INSERT INTO grades VALUES (1, 101, 85)")
cursor.execute("INSERT INTO grades VALUES (1, 102, 92)")
cursor.execute("INSERT INTO grades VALUES (2, 101, 78)")

db.commit() #ensures that the data is saved

# get maximum grade per student
cursor.execute("SELECT studentID, MAX(grade) FROM grades GROUP BY studentID")
print("Maximum grade per student:")
print(cursor.fetchall())

# get average grade for student 1
cursor.execute("SELECT AVG(grade) FROM grades WHERE studentID = 1")
print("Average grade for student 1:")
print(cursor.fetchone())

db.close()