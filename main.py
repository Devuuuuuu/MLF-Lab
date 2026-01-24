import streamlit as st
from special_cases.cases import one_parameter_ml
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Mittag-Leffler Explorer")

st.title("📘 One-Parameter Mittag-Leffler Function")
st.write("Compute the one-parameter Mittag-Leffler function:")

st.latex(r"E_{\alpha}(z) = \sum_{k=0}^{\infty} \frac{z^k}{\Gamma(\alpha k + 1)}")

# Sidebar Inputs
st.sidebar.header("Input Parameters")

alpha = st.sidebar.number_input("Enter α (alpha)", value=0.5)
z = st.sidebar.number_input("Enter z", value=1.0)
terms = st.sidebar.slider("Number of Series Terms", 10, 200, 50)

# Compute Result
st.subheader("✅ Result")

st.markdown(
    f"""

    Substituting the values:

    $$
    E_{{{alpha}}}({z}) =
    \\sum_{{k=0}}^\\infty
    \\frac{{({z})^k}}{{\\Gamma(({alpha})k + 1)}}
    $$

    Approximation with **{terms} terms**.
    """
)

result = one_parameter_ml(alpha, z, terms)

st.success(f"E_{alpha}({z}) = {result}")

st.subheader("📉 Plot Mittag-Leffler Function")

st.write("Plot \(E_α(z)\) over a range of z values.")

# Range Inputs
z_min = st.number_input("Minimum z value", value=-5.0)
z_max = st.number_input("Maximum z value", value=5.0)

if st.button("Generate Plot"):

    # Create z range
    z_values = np.linspace(z_min, z_max, 200)

    # Compute function values
    y_values = []
    for val in z_values:
        y = one_parameter_ml(alpha, val, terms)
        y_values.append(float(y))

    # Plot
    fig = plt.figure()
    plt.plot(z_values, y_values)

    plt.xlabel("z")
    plt.ylabel("Eα(z)")
    plt.title(f"Mittag-Leffler Function Eα(z) for α = {alpha}")

    st.pyplot(fig)
