from student import read_student_data,write_data
from operations import add_data,update_marks

#file path for read
inputPath = "studentData.txt"
#file path for write
outputPath="studentOutput.txt"


processed_data = read_student_data(inputPath)



#input to add data 
studentId = input("Enter student ID: ").lower().strip()
StudentName = input("Enter student name: ").lower().strip()
marks = input("Enter marks: ").strip()

#add data to the file
add_data(processed_data,studentId,StudentName,marks)


#update mark of specific student
name = input("Enter the name whose marks you want to update" ).lower().strip()
marks = int(input("Enter the mark that you want to update" )).strip()
update_marks(processed_data, name, marks)


#write function call
write_data(outputPath, processed_data)

