import streamlit as st

# Page title
st.title("🧮 Simple Calculator")

# Inputs
num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

# Operation selection
operation = st.selectbox("Choose operation", ["Add", "Subtract", "Multiply", "Divide"])

# Calculate
if st.button("Calculate"):
    if operation == "Add":
        result = num1 + num2
    elif operation == "Subtract":
        result = num1 - num2
    elif operation == "Multiply":
        result = num1 * num2
    elif operation == "Divide":
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Cannot divide by zero"

    st.success(f"Result: {result}")