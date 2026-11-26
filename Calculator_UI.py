import streamlit as st

# 1. Title
st.title(":blue[Simple Calculator]")

# 2. Enter Input Values:
num1 = st.number_input("Enter first number:")
num2 = st.number_input("Enter second number:")

# 3. Enter Operator
operator = st.selectbox("Enter operator:", ["+", "-", "*", "/"])

# 4. Calculate Button & Logic
if st.button("Calculate" , type="primary"):
    if operator == '+':
        result = num1 + num2
        st.success(f"The result of {num1} + {num2} is: {result}")
    elif operator == '-':
        result = num1 - num2
        st.success(f"The result of {num1} - {num2} is: {result}")
    elif operator == '*':
        result = num1 * num2
        st.success(f"The result of {num1} * {num2} is: {result}")
    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
            st.success(f"The result of {num1} / {num2} is: {result}")
        else:
            st.error("Error: Division by zero is not allowed.")