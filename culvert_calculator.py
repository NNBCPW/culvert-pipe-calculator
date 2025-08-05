import streamlit as st

st.set_page_config(page_title="Culvert Pipe Set Calculator", layout="centered")

st.title("BCPW Construction Inspector Culvert Pipe Set Calculator")

pipe_size = st.number_input("Pipe Size (inches)", value=15, step=1)
cover = st.number_input("Cover (inches)", value=9, step=1)
ratio = st.number_input("Ratio (e.g., 4 for 4:1)", value=4, step=1)

set_length = (pipe_size + cover) * ratio / 12
diameter_plus_12 = pipe_size + 12

st.markdown("<h3>Set Length (feet)</h3>", unsafe_allow_html=True)
st.markdown(f"<p style='font-size:40px; color:#B22222;'>{round(set_length, 2)} ft</p>", unsafe_allow_html=True)

st.markdown("<h3>Diameter + 12\" (inches)</h3>", unsafe_allow_html=True)
st.markdown(f"<p style='font-size:40px; color:#B22222;'>{round(diameter_plus_12, 2)} in</p>", unsafe_allow_html=True)

st.markdown("### Notes")
st.write("""
1. Add the pipe diameter (Pipe Size) to the cover.
2. Multiply the result by the ratio (e.g., 4:1 or 6:1).
3. Divide by 12 to convert inches to feet.
4. The result is the Set Length in feet.
5. The "Diameter + 12" is simply the Pipe Size plus 12 inches.
""")

st.markdown(
    """
    <div style="text-align: center; font-size: 12px; margin-top: 40px; color: gray;">
        Created by: NN
    </div>
    """,
    unsafe_allow_html=True,
)
