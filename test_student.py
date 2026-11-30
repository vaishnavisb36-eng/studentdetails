from student import student_details
def test_student_details():
    assert student_details("Vaishnavi","01FE25BCA157","KLE TECH","Hubli")=={
        "name":"Vaishnavi",
        "usn":"01FE25BCA157",
        "college":"KLE TECH",
        "city":"Hubli"
    }

    def test_student_name():
        assert student_details("Riya","01Fe25BCA199","ABC college","Gadag")["name"]=="Riya"

        def test_student_usn():
                assert student_details("Riya","01Fe25BCA199","ABC college","Gadag")["usn"]=="01FE25BCA199"

                def test_student_college():
                        assert student_details("Riya","01Fe25BCA199","ABC college","Gadag")["college"]=="Gadag"