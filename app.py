import streamlit as st

st.title("CVC & Redbend Range Name Generator")

# Predefined ranges: 1–10000, 10001–20000, ..., 90001–100000
ranges = []
start = 1
chunk = 10000
end_limit = 640000

while start <= end_limit:
    end = min(start + chunk - 1, end_limit)
    label = f"{start} TO {end}"
    ranges.append((start, end, label))
    start += chunk

# Dropdown list
selected_label = st.selectbox(
    "Select a range:",
    [r[2] for r in ranges]
)

# Extract start & end from the selected label
for s, e, lab in ranges:
    if lab == selected_label:
        start_val = s
        end_val = e
        break

# Generate names
redbend_name = f"redbend_{start_val}_TO_{end_val}"
cvc_name = f"CVC_{start_val}_TO_{end_val}"

st.subheader("Generated Names")
st.code(redbend_name)
st.code(cvc_name)

# Download TXT
text_content = f"{redbend_name}\n{cvc_name}"
st.download_button(
    label="Download as TXT",
    data=text_content,
    file_name=f"{start_val}_TO_{end_val}.txt",
    mime="text/plain"
)


