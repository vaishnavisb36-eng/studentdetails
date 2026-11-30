from student import student_details
def test_student_details():
    assert student_details("Vaishnavi","01FE25BCA157","KLE TECH","Hubli", "vaishnavi@gmail.com")=={
        "name":"Vaishnavi",
        "usn":"01FE25BCA157",
        "college":"KLE TECH",
        "city":"Hubli",
        "email":"vaishnavi@gmail.com"
    }

    def test_student_email():
        assert student_details("Riya","01Fe25BCA199","ABC college","Gadag","riya@email.com")["email"]=="riya@gmail.com"

        