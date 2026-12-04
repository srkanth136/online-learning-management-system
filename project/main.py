# SUPABASE_URL="https://yrebvkqhqenjijtaznye.supabase.co"
# SUPABASE_KEY="sb_publishable_hUkz06LRKrVod1yuPrrnCg_4xlus-9X"

import os

from fastapi import FastAPI, HTTPException
from supabase import create_client

# ==========================================
# SUPABASE CONFIGURATION
# ==========================================

SUPABASE_URL = os.getenv("SUPABASE_URL", "https://yrebvkqhqenjijtaznye.supabase.co")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "sb_publishable_hUkz06LRKrVod1yuPrrnCg_4xlus-9X")

if "YOUR_" in SUPABASE_URL or "YOUR_" in SUPABASE_KEY:
    raise ValueError(
        "Please configure SUPABASE_URL and SUPABASE_KEY."
    )

supabase_obj = create_client(SUPABASE_URL, SUPABASE_KEY)

fastapi_obj = FastAPI(title="Online Learning Management System")


# ==========================================
# 1. DELETE COURSE
# ==========================================

@fastapi_obj.delete("/deleteCourse/{c_id}")
def courseDelete(c_id: str):
    try:
        result = (
            supabase_obj.table("courses")
            .delete()
            .eq("id", c_id)
            .execute()
        )

        if not result.data:
            return {
                "status": False,
                "msg": "Course not found."
            }

        course_name = result.data[0]["course_name"]

        return {
            "status": True,
            "msg": f"{course_name} course deleted successfully"
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to delete course: {str(error)}"
        )


# ==========================================
# 2. GET COURSES FOR A TRAINER
# ==========================================

@fastapi_obj.get("/get_my_courses")
def get_my_courses_fun(t_id: str):
    try:
        result = (
            supabase_obj.table("courses")
            .select("*, categories(category_name)")
            .eq("trainer_id", t_id)
            .execute()
        )

        return {
            "status": True,
            "msg": "Courses retrieved successfully",
            "data": result.data
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to fetch courses: {str(error)}"
        )


# ==========================================
# 3. ADD COURSE
# ==========================================

@fastapi_obj.post("/add_course")
def add_course_fun(new_course: dict):
    required_fields = [
        "trainer_id",
        "course_name",
        "course_description",
        "course_duration",
        "category_id"
    ]

    for field in required_fields:
        if not new_course.get(field):
            raise HTTPException(
                status_code=400,
                detail=f"{field} is required"
            )

    course_data = {
        "trainer_id": new_course["trainer_id"],
        "course_name": new_course["course_name"],
        "course_description": new_course["course_description"],
        "course_duration": new_course["course_duration"],
        "category_id": new_course["category_id"],
        "image_url": new_course.get("image_url") or None
    }

    try:
        result = (
            supabase_obj.table("courses")
            .insert(course_data)
            .execute()
        )

        return {
            "status": True,
            "msg": "Course added successfully",
            "data": result.data
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to add course: {str(error)}"
        )


# ==========================================
# 4. UPDATE COURSE
# ==========================================

@fastapi_obj.patch("/update_course/{c_id}")
def update_course_fun(
    c_id: str,
    t_id: str,
    updated_course: dict
):
    allowed_fields = [
        "course_name",
        "course_description",
        "course_duration",
        "image_url"
    ]

    update_data = {
        field: updated_course[field]
        for field in allowed_fields
        if field in updated_course
    }

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No course details provided."
        )

    if (
        "course_name" in update_data
        and not update_data["course_name"].strip()
    ):
        raise HTTPException(
            status_code=400,
            detail="Course name cannot be empty."
        )

    if (
        "course_duration" in update_data
        and not update_data["course_duration"].strip()
    ):
        raise HTTPException(
            status_code=400,
            detail="Course duration cannot be empty."
        )

    try:
        result = (
            supabase_obj.table("courses")
            .update(update_data)
            .eq("id", c_id)
            .eq("trainer_id", t_id)
            .execute()
        )

        if not result.data:
            return {
                "status": False,
                "msg": "Course not found or access denied."
            }

        return {
            "status": True,
            "msg": "Course updated successfully",
            "data": result.data
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to update course: {str(error)}"
        )


# ==========================================
# 5. GET CATEGORIES
# ==========================================

@fastapi_obj.get("/get_categories")
def get_categories_fun():
    try:
        result = (
            supabase_obj.table("categories")
            .select("id, category_name, description")
            .order("category_name")
            .execute()
        )

        return {
            "status": True,
            "data": result.data
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to fetch categories: {str(error)}"
        )


# ==========================================
# 6. LOGIN
# ==========================================

@fastapi_obj.post("/login")
def login_validation(login_cred_details: dict):
    email = login_cred_details.get("email")
    password = login_cred_details.get("password")
    role = login_cred_details.get("role")

    if not email or not password or not role:
        raise HTTPException(
            status_code=400,
            detail="Email, password and role are required."
        )

    try:
        result = (
            supabase_obj.table("users")
            .select("id, name, email, role")
            .eq("email", email)
            .eq("password", password)
            .eq("role", role)
            .execute()
        )

        if not result.data:
            return {
                "status": False,
                "msg": "Invalid credentials"
            }

        return {
            "status": True,
            "msg": "Login successful",
            "loggedIn_user": result.data[0]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Login failed: {str(error)}"
        )


# ==========================================
# 7. REGISTER USER
# ==========================================

@fastapi_obj.post("/register")
def user_registration(new_user: dict):
    required_fields = ["name", "email", "password", "role"]

    for field in required_fields:
        if not new_user.get(field):
            raise HTTPException(
                status_code=400,
                detail=f"{field} is required."
            )

    if new_user["role"] not in ["trainer", "student"]:
        raise HTTPException(
            status_code=400,
            detail="Role must be trainer or student."
        )

    try:
        result = (
            supabase_obj.table("users")
            .insert({
                "name": new_user["name"],
                "email": new_user["email"],
                "password": new_user["password"],
                "role": new_user["role"]
            })
            .execute()
        )

        return {
            "status": True,
            "msg": "Registration completed successfully",
            "data": result.data
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Registration failed: {str(error)}"
        )


# ==========================================
# 8. ROOT ENDPOINT
# ==========================================

@fastapi_obj.get("/")
def home():
    return {
        "status": True,
        "msg": "LMS API is running"
    }


# Run using:
# uvicorn main:fastapi_obj --reload
# Or:
# py -m uvicorn main:fastapi_obj --reload
