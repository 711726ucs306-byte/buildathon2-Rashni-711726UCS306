import streamlit as st
from datetime import date

st.set_page_config(page_title="Daily Task Planner", page_icon="📅", layout="wide")

if "tasks" not in st.session_state:
    st.session_state.tasks = []

with st.sidebar:
    st.title("📅 Daily Planner")
    st.write("Organize your day easily!")
    st.info("Plan your tasks and complete them on time.")

st.title("🌟 Daily Task Planner")
st.caption("Manage your daily activities in one place.")
st.subheader("➕ Add a New Task")

col1, col2 = st.columns(2)
with col1:
    task_name = st.text_input("Enter your task")
with col2:
    priority = st.selectbox("Select Priority", ["High", "Medium", "Low"])

task_date = st.date_input("Choose Date", date.today())

if st.button("Add Task", type="primary"):
    if task_name.strip():
        st.session_state.tasks.append({
            "name": task_name.strip(),
            "priority": priority,
            "date": str(task_date),
            "completed": False
        })
        st.success("Task added successfully!")
        st.rerun()
    else:
        st.warning("Please enter a task name.")

st.divider()
st.subheader("📋 My Tasks")
search = st.text_input("🔍 Search tasks...", placeholder="Type to search...")

def get_priority_label(p):
    if p == "High":
        return "🔴 High"
    elif p == "Medium":
        return "🟡 Medium"
    else:
        return "🟢 Low"

if len(st.session_state.tasks) > 0:
    filtered = []
    for idx, t in enumerate(st.session_state.tasks):
        if search.lower() in t["name"].lower():
            filtered.append((idx, t))

    if len(filtered) == 0:
        st.info("No tasks found for your search.")
    else:
        for i, task in filtered:
            c1, c2, c3, c4 = st.columns([3, 2, 1, 1])
            with c1:
                checked = st.checkbox(task["name"], value=task["completed"], key=f"task_{i}")
                if checked != task["completed"]:
                    st.session_state.tasks[i]["completed"] = checked
                    st.rerun()
            with c2:
                st.write(get_priority_label(task['priority']))
                st.caption(f"Date: {task['date']}")
            with c3:
                if st.button("✏️ Edit", key=f"edit_{i}"):
                    st.session_state.edit_index = i
                    st.rerun()
            with c4:
                if st.button("Delete", key=f"delete_{i}"):
                    st.session_state.tasks.pop(i)
                    st.rerun()

            if "edit_index" in st.session_state and st.session_state.edit_index == i:
                new_name = st.text_input("Edit task name", value=task["name"], key=f"edit_name_{i}")
                new_priority = st.selectbox("Edit Priority", ["High", "Medium", "Low"], index=["High", "Medium", "Low"].index(task["priority"]), key=f"edit_pri_{i}")
                if st.button("Save", key=f"save_{i}"):
                    st.session_state.tasks[i]["name"] = new_name
                    st.session_state.tasks[i]["priority"] = new_priority
                    del st.session_state.edit_index
                    st.rerun()
            st.divider()

    total = len(st.session_state.tasks)
    completed = sum(task["completed"] for task in st.session_state.tasks)
    pending = total - completed
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Tasks", total)
    col2.metric("Completed", completed)
    col3.metric("Pending", pending)
    st.progress(completed / total)
    st.write(f"Progress: {completed}/{total} tasks completed")
else:
    st.info("No tasks yet. Add your first task above!")