student_names=["Puneeth G S","Akhilesh","Sagar","Yashwanth","Varun","Rahul","Shrinivas","Harsha","Darshan","Azam","Prajwal"];
print(student_names)
print("------------")
print(student_names[1])
print("------------")
print(student_names[-1])
student_names[-1]="babu"
print(student_names)
student_names.append("babu")
print(f" added baba:{student_names}")

student_names.append("Varun")
print(f" added Gokul:{student_names}")

student_names.remove("Akhilesh")
student_names.remove("Rahul")
print(f" Remove Akhilesh  and Rahul:{student_names}")

student_names.insert(1,"Akhilesh")
student_names.insert(2,"Varun")
student_names.insert(6,"Jashwanth")
student_names.insert(7,"Prajju")
student_names.insert(9,"Gowri")
print(student_names)
student_names.pop(1)
print(student_names)

print(f"Length of list :{len(student_names)}")
print(student_names.reverse())

