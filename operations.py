



def add_data(processed_data,studentId,StudentName,marks):
    processed_data.append(
        {"StudentId":studentId,
         "Name":StudentName,
         "marks": int(marks)
         })

    

def update_marks(processed_data,name,marks):
        for each in processed_data:
            if each["Name"] == name:
                each["marks"] = marks
                return "Update successfully"
        return "Student not found"

