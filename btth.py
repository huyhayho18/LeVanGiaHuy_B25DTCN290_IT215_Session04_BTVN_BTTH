from fastapi import FastAPI

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }


@app.get("/courses/search")
def search(mode:str = None, category:str = None):
    result = []
    for i in courses:
        result.append(i)
    
    if mode is not None:
        course_list = []
        for i in result:
            if i["mode"] == mode:
                course_list.append(i)
        result = course_list

    if category is not None:
        course_list = []
        for i in result:
            if i["category"] == category:
                course_list.append(i)
        result = course_list

    return result


@app.get("/courses/{course_id}")
def get_courses_byId(course_id:int):
    result=[]
    for i in courses:
        if i["course_id"] == course_id:
            result.append(i)
            return {
                "message": "Tìm thấy khóa học",
                "data": result
            }
    return {
        "message": "Không tìm thấy khóa học"
    }

