import streamlit as st
import requests

t1,t2=st.tabs(["Login","Register"])
        
with t1:
    st.title("Login Form")
    with st.form("Login Form"):
        e=st.text_input("Email",placeholder="Enter the email:")
        p=st.text_input("Password",placeholder="Enter the password:",type="password")
        r=st.selectbox("Role",["","trainer","student"])
        l_btn=st.form_submit_button("Login")

        if l_btn:
            login_cred_details={
                "email":e,
                "password":p,
                "role":r
            }
            # st.write(res_from_sup_for_login)
            res_from_sup_for_login=requests.post("http://127.0.0.1:8000/login",json=login_cred_details)
            if res_from_sup_for_login.status_code==200:
                st.write(res_from_sup_for_login.json())
                r_data=res_from_sup_for_login.json()
                st.session_state["status"]=True
                st.session_state["name"] = r_data["loggedIn_user"]["name"]
                st.session_state["role"] = r_data["loggedIn_user"]["role"]
                st.session_state["email"] = r_data["loggedIn_user"]["email"]
                st.session_state["id"] = r_data["loggedIn_user"]["id"]
                if st.session_state["status"] :
                    if st.session_state["role"] =="trainer":
                        st.switch_page("pages/TrainerDashboard.py")

                    if st.session_state["role"] == "student":
                        st.switch_page("pages/StudentDashboard.py")
            else:
                st.write("some error occur")
with t2:
    st.title("Rigistration Form")
    with st.form("Reg form"):
        n=st.text_input("Name",placeholder="Enter the Name:")
        e=st.text_input("Email",placeholder="Enter the Email:")
        p=st.text_input("Password",placeholder="Enter the passowrd:",type="password")
        c_p=st.text_input("Re-Enter",placeholder="Re-Enter the password:",type="password")
        r=st.selectbox("Role",["","trainer","student"])
        r_btn=st.form_submit_button("Register")

        if r_btn:
            new_user={
                "name":n,
                "email":e,
                "password":p,
                "c_password":c_p,
                "role":r
            }
            res=requests.post("http://127.0.0.1:8000/register",json=new_user)

            if res.status_code==200:
                st.write(res.json())
            else:
                st.write("some error occured")


# name=st.text_input("Enter the name",placeholder="Enter the name:")
# if st.button("submit"):
#     st.write("Hello",name)
