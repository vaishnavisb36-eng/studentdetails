def student_details(name, usn, college, city):
    return{
        "name":name,
        "usn":usn,
        "college":college,
        "city":city,
    }
if __name__=="__main__":

    name=input("Enter Student name:")
    usn=input("Enter USN:")
    college=input("Enter College name:")
    city=input("Enter City name:")

    print("\n ---Student Details--")
    print(student_details(name, usn, college, city))