import streamlit as st

st.title("BMI Calculator")

weight = st.number_input("Enter your Weight in (kgs):", min_value = 0.0, format = "%.2f")

height_unit= st.radio("Select your height unit", ['CentimeterS', 'Meters', 'Feets'])

height = st.number_input(f"Enter your height ({height_unit.lower()})", min_value = 0.0, format = "%.2f")

if st.button("Calculate BMI"):
    try:
       
        if height_unit == 'Centimeters':
           height_m = height/100
        elif height_unit == 'Feets':
            height_m = height/3.28
        else:
            height_m = height

        if height_m <= 0:
            st.error("Height must be greater than zero")
        else:
            BMI = weight / (height_m ** 2)
            st.success(f"Your BMI is {BMI:.2f}")

        if BMI < 16:
            st.error("You are Extremely UNDERWEIGHT")
        elif 16 <= BMI < 18.5:
            st.warning("You are Underweight")
        elif 18.5 <= BMI < 25:
            st.success("You are Healthy !")
        elif 25 <= BMI < 30:
            st.warning("You are Overweight")     
        else:
            st.error("You are Extremely OVERWEIGHT") 

    except:
      st.error("Please enter valid numeric values.")
