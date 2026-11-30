
import sys
def student_details(name, usn, college, city, email):
    return{
        "name":name,
        "usn":usn,
        "college":college,
        "city":city,
        "email":email
    }
if __name__=="__main__":

    name=sys.argv[1]
    usn=sys.argv[2]
    college=sys.argv[3]
    city=sys.argv[4]
    email=sys.argv[5]

    
    print("\n ---Student Details--")
    print("Name:",name)
    print("USN:",usn)
    print("College:",college)
    print("city:",city)
    print("Email:",email)
