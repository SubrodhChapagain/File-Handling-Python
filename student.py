


def read_student_data(inputPath):
    #student_dic = {"StudentId":"","Name":"","marks":0}
    student_list = []
    with open (inputPath,"r") as file:
        lines = file.readlines()

        for each in lines:
            eachLine = each.strip().split(',')
            #print(eachLine)
            student_dic = {#new dictionary each time
                "StudentId": eachLine[0],
                "Name": eachLine[1],
                "marks": int(eachLine[2])}            
            student_list.append(student_dic)

            #print(student_list)
    return student_list
#processed_data = read_student_data(inputPath)
#print(processed_data)



def write_data(outputPath,processed_data):
    with open(outputPath,"w") as file:
        file.write("Student details: \n")
        for each in processed_data:
            file.write(f"Student Id: {each['StudentId']}, "
                f"Name: {each['Name']}, "
                f"Marks: {each['marks']}\n")


