
import streamlit as st
import requests
from helper import login_status_check, role_check

# Backend API URL
API_URL = "http://127.0.0.1:8000"

# Check login and role
login_status_check()
role_check("trainer")

# Get logged-in trainer details
loggedin_Trainer_name = st.session_state["name"]
loggedin_Trainer_email = st.session_state["email"]
loggedin_Trainer_role = st.session_state["role"]
loggedin_Trainer_id = st.session_state["id"]

# Initialize session state
st.session_state.setdefault("addCourse_status", False)
st.session_state.setdefault("ViewMyCourses_status", False)
st.session_state.setdefault("editing_course_id", None)

# Logout button
if st.sidebar.button("🚪 Logout", use_container_width=True):
    st.session_state.clear()
    st.switch_page("app.py")

# Dashboard heading
st.title("👨‍🏫 Trainer Dashboard")
st.write("**Name:**", loggedin_Trainer_name)
st.write("**Email:**", loggedin_Trainer_email)
st.write("**Role:**", loggedin_Trainer_role)

st.divider()

# Trainer features
st.subheader("🚀 Trainer Features")

c1, c2 = st.columns(2)

with c1:
    if st.button("➕ Add Course", use_container_width=True):
        st.session_state["addCourse_status"] = True
        st.session_state["ViewMyCourses_status"] = False
        st.session_state["editing_course_id"] = None
        st.rerun()

with c2:
    if st.button("📚 View My Courses", use_container_width=True):
        st.session_state["ViewMyCourses_status"] = True
        st.session_state["addCourse_status"] = False
        st.session_state["editing_course_id"] = None
        st.rerun()


# ==================================================
# ADD COURSE
# ==================================================
if st.session_state["addCourse_status"]:

    st.divider()
    st.subheader("➕ Add Course Form")

    try:
        category_response = requests.get(
            f"{API_URL}/get_categories",
            timeout=10
        )

        if category_response.status_code != 200:
            st.error("Unable to load categories.")

        else:
            categories = category_response.json().get("data", [])

            if not categories:
                st.warning(
                    "No categories found. Please add categories in Supabase."
                )

            else:
                with st.form("addCourseForm"):

                    course_name = st.text_input("Course Name")
                    description = st.text_area("Course Description")

                    duration = st.text_input(
                        "Course Duration",
                        placeholder="Example: 3 Months"
                    )

                    image_url = st.text_input(
                        "Course Image URL",
                        placeholder="Paste image URL here"
                    )

                    selected_category = st.selectbox(
                        "Select Course Category",
                        options=categories,
                        format_func=lambda category: category["category_name"]
                    )

                    add_course = st.form_submit_button(
                        "➕ Add Course",
                        use_container_width=True
                    )

                    if add_course:

                        if not course_name.strip():
                            st.error("Please enter the course name.")

                        elif not duration.strip():
                            st.error("Please enter the course duration.")

                        else:
                            new_course = {
                                "trainer_id": loggedin_Trainer_id,
                                "course_name": course_name.strip(),
                                "course_description": description.strip(),
                                "course_duration": duration.strip(),
                                "category_id": selected_category["id"],
                                "image_url": image_url.strip() or None
                            }

                            try:
                                response = requests.post(
                                    f"{API_URL}/add_course",
                                    json=new_course,
                                    timeout=10
                                )

                                if response.status_code == 200:
                                    st.success(
                                        "✅ Course added successfully!"
                                    )
                                    st.session_state["addCourse_status"] = False
                                    st.session_state["ViewMyCourses_status"] = True
                                    st.rerun()

                                else:
                                    st.error("Unable to add course.")
                                    st.write(response.text)

                            except requests.RequestException as error:
                                st.error(
                                    f"Backend connection error: {error}"
                                )

    except requests.RequestException as error:
        st.error(f"Unable to load categories: {error}")

    if st.button("❌ Cancel Add Course"):
        st.session_state["addCourse_status"] = False
        st.rerun()


# ==================================================
# VIEW MY COURSES
# ==================================================
if st.session_state["ViewMyCourses_status"]:

    st.divider()
    st.subheader("📚 My Courses")

    try:
        response = requests.get(
            f"{API_URL}/get_my_courses",
            params={"t_id": loggedin_Trainer_id},
            timeout=10
        )

        if response.status_code == 200:

            courses = response.json().get("data", [])

            if not courses:
                st.info("📭 You have not added any courses yet.")

            else:
                # Search
                st.subheader("🔎 Search and Filter")

                search_text = st.text_input(
                    "Search Course",
                    placeholder="Enter course name..."
                )

                # Get category names from course records
                category_names = sorted({
                    (course.get("categories") or {}).get("category_name")
                    for course in courses
                    if (course.get("categories") or {}).get("category_name")
                })

                category_options = ["All Categories"] + category_names

                selected_category = st.selectbox(
                    "Filter by Category",
                    category_options
                )

                # Filter courses
                filtered_courses = []

                for course in courses:
                    course_name = course.get("course_name", "")

                    category_name = (
                        (course.get("categories") or {}).get("category_name")
                        or "Uncategorized"
                    )

                    matches_search = (
                        search_text.strip().lower() in course_name.lower()
                    )

                    matches_category = (
                        selected_category == "All Categories"
                        or category_name == selected_category
                    )

                    if matches_search and matches_category:
                        filtered_courses.append(course)

                st.write(
                    f"**Courses found:** {len(filtered_courses)}"
                )

                if not filtered_courses:
                    st.warning(
                        "No courses match your search or selected category."
                    )

                else:
                    for course in filtered_courses:

                        course_id = course["id"]

                        st.write(f"### 📚 {course['course_name']}")

                        # Display course image
                        image_url = course.get("image_url")

                        if image_url:
                            try:
                                st.image(image_url, width=250)
                            except Exception:
                                st.warning("Unable to display this course image.")

                        # Display course details
                        st.write(
                            "**Category:**",
                            (course.get("categories") or {}).get(
                                "category_name",
                                "Uncategorized"
                            )
                        )

                        st.write(
                            "**Description:**",
                            course.get("course_description") or "Not provided"
                        )

                        st.write(
                            "**Duration:**",
                            course.get("course_duration") or "Not provided"
                        )

                        col1, col2 = st.columns(2)

                        # Edit button
                        with col1:
                            if st.button(
                                "✏️ Edit",
                                key=f"edit_{course_id}",
                                use_container_width=True
                            ):
                                st.session_state["editing_course_id"] = course_id
                                st.rerun()

                        # Delete button
                        with col2:
                            if st.button(
                                "🗑️ Delete",
                                key=f"delete_{course_id}",
                                use_container_width=True
                            ):
                                try:
                                    delete_response = requests.delete(
                                        f"{API_URL}/deleteCourse/{course_id}",
                                        timeout=10
                                    )

                                    if delete_response.status_code == 200:
                                        result = delete_response.json()

                                        if result.get("status", True):
                                            st.success(
                                                result.get(
                                                    "msg",
                                                    "Course deleted successfully!"
                                                )
                                            )

                                            if st.session_state.get(
                                                "editing_course_id"
                                            ) == course_id:
                                                st.session_state[
                                                    "editing_course_id"
                                                ] = None

                                            st.rerun()

                                        else:
                                            st.error(
                                                result.get(
                                                    "msg",
                                                    "Unable to delete course."
                                                )
                                            )

                                    else:
                                        st.error("Unable to delete course.")
                                        st.write(delete_response.text)

                                except requests.RequestException as error:
                                    st.error(
                                        f"Backend connection error: {error}"
                                    )

                        # ==========================================
                        # EDIT COURSE FORM
                        # ==========================================
                        if (
                            st.session_state.get("editing_course_id")
                            == course_id
                        ):

                            st.subheader("✏️ Edit Course")

                            with st.form(f"edit_form_{course_id}"):

                                updated_name = st.text_input(
                                    "Course Name",
                                    value=course.get("course_name", "")
                                )

                                updated_description = st.text_area(
                                    "Course Description",
                                    value=course.get("course_description") or ""
                                )

                                updated_duration = st.text_input(
                                    "Course Duration",
                                    value=course.get("course_duration") or ""
                                )

                                updated_image_url = st.text_input(
                                    "Course Image URL",
                                    value=course.get("image_url") or ""
                                )

                                save_col, cancel_col = st.columns(2)

                                with save_col:
                                    save_clicked = st.form_submit_button(
                                        "💾 Save Changes",
                                        use_container_width=True
                                    )

                                with cancel_col:
                                    cancel_clicked = st.form_submit_button(
                                        "❌ Cancel",
                                        use_container_width=True
                                    )

                                if save_clicked:

                                    if not updated_name.strip():
                                        st.error(
                                            "Course name cannot be empty."
                                        )

                                    elif not updated_duration.strip():
                                        st.error(
                                            "Course duration cannot be empty."
                                        )

                                    else:
                                        updated_course = {
                                            "course_name": updated_name.strip(),
                                            "course_description": (
                                                updated_description.strip()
                                            ),
                                            "course_duration": (
                                                updated_duration.strip()
                                            ),
                                            "image_url": (
                                                updated_image_url.strip() or None
                                            )
                                        }

                                        try:
                                            update_response = requests.patch(
                                                f"{API_URL}/update_course/{course_id}",
                                                params={
                                                    "t_id": loggedin_Trainer_id
                                                },
                                                json=updated_course,
                                                timeout=10
                                            )

                                            if update_response.status_code == 200:
                                                result = update_response.json()

                                                if result.get("status"):
                                                    st.success(
                                                        "Course updated successfully!"
                                                    )
                                                    st.session_state[
                                                        "editing_course_id"
                                                    ] = None
                                                    st.rerun()

                                                else:
                                                    st.error(
                                                        result.get(
                                                            "msg",
                                                            "Unable to update course."
                                                        )
                                                    )

                                            else:
                                                st.error(
                                                    "Unable to update course."
                                                )
                                                st.write(update_response.text)

                                        except requests.RequestException as error:
                                            st.error(
                                                f"Backend connection error: {error}"
                                            )

                                if cancel_clicked:
                                    st.session_state[
                                        "editing_course_id"
                                    ] = None
                                    st.rerun()

                        st.divider()

        else:
            st.error("❌ Unable to fetch courses.")
            st.write(response.text)

    except requests.RequestException as error:
        st.error(f"Backend connection error: {error}")
