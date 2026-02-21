import streamlit as st
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import numpy as np

import number_theory as nt

st.set_page_config(page_title="Number Theory Lab", layout="wide")
st.title("Number Theory Computational Lab")

tabs = st.tabs([
    "Single Evaluation",
    "Basic Number Theory",
    "Plots & Experimental Overlays",
    "Compare Real Functions"
])

# --------------------------------------------------
# TAB 1: SINGLE FUNCTION EVALUATION
# --------------------------------------------------
with tabs[0]:
    st.header("Evaluate Arithmetic Functions at a Single Integer")

    n = st.number_input("Enter n", min_value=1, value=10, step=1)

    func_name = st.selectbox(
        "Select function",
        ["mu", "lamb", "mangoldt", "dn", "sigma1", "sigma2", "sigmahalf", "sigmam2"]
    )

    func_map = {
        "mu": nt.mu,
        "lamb": nt.lamb,
        "mangoldt": nt.mangoldt,
        "dn": nt.dn,
        "sigma1": nt.sigma1,
        "sigma2": nt.sigma2,
        "sigmahalf": nt.sigmahalf,
        "sigmam2": nt.sigmam2,
    }

    if st.button("Evaluate"):
        f = func_map[func_name]
        st.latex(f"{func_name}({n}) = {f.function(n)}")

# --------------------------------------------------
# TAB 2: BASIC NUMBER THEORETIC FUNCTIONS
# --------------------------------------------------
with tabs[1]:
    st.header("Basic Number-Theoretic Computations")

    n = st.number_input("Enter n", min_value=1, value=30, step=1, key="basic")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Divisors"):
            st.write(nt.setOfDivisors(n))

        if st.button("Prime Divisors"):
            st.write(nt.setOfPrimeDivisors(n))

        if st.button("Prime Factorization"):
            pf = nt.primeFactorization(n)
            if pf:
                st.latex(
                    f"{n} = " + r"\cdot".join(f"{p}^{k}" for p, k in pf)
                )

    with col2:
        if st.button("Is Prime?"):
            res = nt.isPrime(n)
            if res == 1:
                st.success("Prime")
            elif res == 0:
                st.error("Composite")
            else:
                st.warning("n = 1")

# --------------------------------------------------
# TAB 3: INTERACTIVE ASYMPTOTIC EXPLORATION
# --------------------------------------------------
with tabs[2]:
    st.header("Plots and Experimental Asymptotic Guessing")

    func_name = st.selectbox(
        "Arithmetic function",
        ["mu", "lamb", "mangoldt", "dn", "sigma1", "sigma2", "sigmahalf", "sigmam2"]
    )

    f = {
        "mu": nt.mu,
        "lamb": nt.lamb,
        "mangoldt": nt.mangoldt,
        "dn": nt.dn,
        "sigma1": nt.sigma1,
        "sigma2": nt.sigma2,
        "sigmahalf": nt.sigmahalf,
        "sigmam2": nt.sigmam2,
    }[func_name]

    start = st.number_input("Start n", min_value=2, value=2)
    end = st.number_input("End n", min_value=10, value=300)

    st.subheader("What to display")
    show_func = st.checkbox("Show arithmetic function (usually noisy)", value=False)
    show_avg = st.checkbox("Show average behaviour", value=True)

    st.subheader("Asymptotic guess:  C · n^α · (log n)^β")

    C = st.slider("C (scale)", 0.01, 10.0, 1.0, step=0.01)
    alpha = st.slider("α (power of n)", -1.0, 2.0, 0.0, step=0.05)
    beta = st.slider("β (power of log n)", -2.0, 2.0, 1.0, step=0.05)

    X = np.arange(start, end + 1, dtype=float)

    fig = go.Figure()

    # ---- arithmetic function
    if show_func:
        Y = [f.function(int(x)) for x in X]
        fig.add_trace(go.Scatter(
            x=X, y=Y,
            mode="markers",
            name=f"{func_name}(n)"
        ))

    # ---- average
    if show_avg:
        avg = f.averageFunction()
        Yavg = [avg.function(int(x)) for x in X]
        fig.add_trace(go.Scatter(
            x=X, y=Yavg,
            mode="markers",
            name="Average"
        ))

    # ---- asymptotic guess
    Y_guess = C * (X ** alpha) * (np.log(X) ** beta)
    fig.add_trace(go.Scatter(
        x=X, y=Y_guess,
        mode="markers",
        name="Asymptotic guess"
    ))

    fig.update_layout(
        title="Asymptotic exploration (hover to inspect points)",
        xaxis_title="n",
        yaxis_title="value",
        hovermode="closest"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# TAB 4: COMPARE REAL-VALUED FUNCTIONS (TYPED)
# --------------------------------------------------
with tabs[3]:
    st.header("Compare the Shape of Real-Valued Functions")

    st.markdown(
        """
        Type real-valued functions of **x** using NumPy syntax.

        **Examples**
        - `np.log(x)`
        - `np.sqrt(x)`
        - `x`
        - `x*np.log(x)`
        - `x**0.7`
        - `1`
        """
    )

    col1, col2 = st.columns(2)

    with col1:
        f1_expr = st.text_input(
            "Function 1  f(x) =",
            value="np.log(x)"
        )

    with col2:
        f2_expr = st.text_input(
            "Function 2  g(x) =",
            value="np.sqrt(x)"
        )

    start = st.number_input("Start x", min_value=1.0, value=2.0)
    end = st.number_input("End x", min_value=5.0, value=200.0)

    X = np.linspace(start, end, 300)

    fig = go.Figure()

    # ---- Function 1
    try:
        x = X
        Y1 = eval(f1_expr, {"np": np, "x": x})

        if np.isscalar(Y1):
            Y1 = np.full_like(X, Y1, dtype=float)

        fig.add_trace(go.Scatter(
            x=X, y=Y1,
            mode="markers",
            name=f"f(x) = {f1_expr}"
        ))

    except Exception as e:
        st.error(f"Error in Function 1: {e}")

    # ---- Function 2
    try:
        x = X
        Y2 = eval(f2_expr, {"np": np, "x": x})

        if np.isscalar(Y2):
            Y2 = np.full_like(X, Y2, dtype=float)

        fig.add_trace(go.Scatter(
            x=X, y=Y2,
            mode="markers",
            name=f"g(x) = {f2_expr}"
        ))

    except Exception as e:
        st.error(f"Error in Function 2: {e}")

    fig.update_layout(
        title="Comparison of real-valued function shapes (hover to inspect)",
        xaxis_title="x",
        yaxis_title="value",
        hovermode="closest"
    )

    st.plotly_chart(fig, use_container_width=True)

