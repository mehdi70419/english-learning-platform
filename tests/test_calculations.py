
def calculate_study_duration(start_minutes, end_minutes):
    return end_minutes - start_minutes


def test_calculate_study_duration():
    result = calculate_study_duration(30, 90)

    assert result == 60


def test_register_user(client):
    response = client.post( "/register",

                           json={"username": "niki",
                            "email": "niki_test@example.com",
                              "password": "niki123"} )


    assert response.status_code == 200
    user = response.json()
    assert isinstance(user,dict)
    assert "id" in user
    assert "username" in user
    assert "email" in user
    assert "role" in user
    assert "created_at" in user
    assert "last_activity_at" in user


    assert isinstance(user["id"],int)
    assert isinstance(user["username"],str)
    assert isinstance(user["email"],str)
    assert isinstance(user["role"],str)
    assert isinstance(user["created_at"],str)
    assert isinstance(user["last_activity_at"],str) or user["last_activity_at"] is None





def test_login_user(client):
    response = client.post( "/login",
                            data={  "username": "admin_test",
                                 "password": "testpassword123"})

    assert response.status_code == 200


def test_create_course(client):

        response = client.post("/login",
                               data={"username": "admin_test",
                                 "password": "testpassword123"})
        
        assert response.status_code == 200
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        response = client.post( "/courses",
                            json={"title": "Test Course4",
                                  "description": "Test Description4",
                                  "level": "basic"},
                            headers=headers)
    
        assert response.status_code == 200


def test_read_courses(client):
    response = client.get("/courses")
    
    assert response.status_code == 200

def test_read_course(client):
    response = client.get("/courses/1")
    
    assert response.status_code == 200


def test_update_course(client):
    response = client.post("/login",
                data = { "username": "admin_test","password": "testpassword123" })

    assert response.status_code == 200

    token = response.json()['access_token']
    headers = {"Authorization": f"Bearer {token}"}

    response = client.patch("/courses/3/course",
                            json={"title": "updated Course",
                                  "description": None,
                                  "level": "intermediate"},headers=headers)

    assert response.status_code == 200
    course = response.json()
    assert isinstance(course,dict)
    assert "title" in course
    assert "description" in course
    assert "level" in course
    assert "id" in course
    assert "created_at" in course
    assert isinstance(course["title"],str)
    assert isinstance(course["description"],str) or course["description"] is None
    assert isinstance(course["level"],str)
    assert isinstance(course["id"],int)
    assert isinstance(course["created_at"],str)
    assert course["title"] == "updated Course"
    assert course["description"] is None
    assert course["level"] == "intermediate"



def test_delete_course(client):
    response = client.post("/login",
                           data = { "username": "admin_test","password": "testpassword123" })
    assert response.status_code == 200

    token = response.json()['access_token']
    headers = {"Authorization": f"Bearer {token}"}

    response = client.delete("/courses/1",headers=headers )

    assert response.status_code == 200
    dictionary = response.json()
    assert isinstance(dictionary,dict)
    assert "message" in dictionary
    assert isinstance(dictionary["message"],str)
    assert dictionary["message"] == "Course deleted"








def test_assigning_a_lesson_to_course(client):
    response = client.post("/login",
                           data = { "username": "admin_test","password": "testpassword123" })
    assert response.status_code == 200

    token = response.json()['access_token']
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post("/courses/2/lessons",
                           json={"title": "Test lesson title","description": "Test lesson description",
                                 "content":"test lesson content","order":2,
                                 "course_id":2},headers=headers )
    
    assert response.status_code == 200

def test_removing_a_lesson_from_course(client):
    response = client.post("/login",
                           data = { "username": "admin_test","password": "testpassword123" })
    
    assert response.status_code == 200
    token = response.json()['access_token']
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post("/courses/2/lessons/1",headers=headers )
    
    assert response.status_code == 200


def test_user_get_lessons(client):
    response = client.post("/login",
                           data={"username": "admin_test","password": "testpassword123" })
    
    assert response.status_code == 200
    token = response.json()['access_token']
    headers = {"Authorization" : f"Bearer {token}"}

    response = client.get("/users/10/lessons",headers=headers )
    
    assert response.status_code == 200

def test_user_get_one_lesson(client):
    response = client.post("/login",
                           data = { "username": "admin_test","password": "testpassword123" })
    
    assert response.status_code == 200
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get("/lessons/2",headers=headers )
    
    assert response.status_code == 200


def test_admin_update_lesson(client):
    response = client.post("/login",
                           data = { "username": "admin_test","password": "testpassword123" })
    
    assert response.status_code == 200
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.patch("/lessons/2/lesson",
                            json={"title": "Test lesson title2","description": "Test lesson description2","content":"test lesson content2",
                                  "order":3},
                            headers=headers)
    
    assert response.status_code == 200


def test_admin_delete_lesson(client):
    response = client.post("/login",
                           data={"username": "admin_test","password": "testpassword123" })
    
    assert response.status_code == 200
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.delete("/lessons/2",headers=headers )

    assert response.status_code == 200


def test_admin_remove_a_lesson_from_a_course(client):
    response = client.post("/login",
                          data = { "username": "admin_test","password": "testpassword123" })
    
    assert response.status_code == 200
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    response = client.post("/lessons/1/1",headers=headers )

    assert response.status_code == 200

def test_admin_assign_profile_to_user(client):
    response = client.post("/login",
                           data = { "username": "admin_test","password": "testpassword123" })
    
    assert response.status_code == 200
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post("/users/4/profile",
                           json={"first_name": "testname4","last_name": "test4","bio": "test4","avatar_url":None,
                                 "native_language":"en4","learning_level":"basic4"},headers=headers)
    
    assert response.status_code == 200



def test_admin_get_users(client):
    response = client.post("/login",
                           data = { "username": "admin_test","password": "testpassword123" })
    assert response.status_code == 200
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/users",headers=headers )
    assert response.status_code == 200
    users = response.json()
    assert isinstance(users,list)
    for user in users:
        assert isinstance(user,dict)
        assert "id" in user
        assert "username" in user
        assert "email" in user
        assert "role" in user
        assert "created_at" in user
        assert "last_activity_at" in user
        assert isinstance(user["id"],int)
        assert isinstance(user["username"],str)
        assert isinstance(user['email'],str)
        assert isinstance(user["role"],str)
        assert isinstance(user["created_at"],str)
        assert isinstance(user["last_activity_at"],str) or user["last_activity_at"] is None

#without authorization header
def test_admin_get_all_users_unauthenticated(client):
    response = client.get("/users")

    assert response.status_code == 401

#ordinary user calls the endpoint that depends on get_current_admin
def test_admin_get_all_users_ordinary_user(client):
    response = client.post("/login",
                           data = { "username": "niki","password": "niki123"})
    assert response.status_code == 200
    token = response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/users",headers=headers )
    assert response.status_code == 403

