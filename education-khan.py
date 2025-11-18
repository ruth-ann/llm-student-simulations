import streamlit as st
import requests
import json

# URL of the JSON dataset
JSON_URL = "https://raw.githubusercontent.com/Khan/tutoring-accuracy-dataset/refs/heads/main/CoMTA_dataset.json"

@st.cache_data
def load_data():
    resp = requests.get(JSON_URL)
    resp.raise_for_status()
    data = resp.json()
    return data

def main():
    st.title("CoMTA Dataset Viewer")

    data = load_data()
    total = len(data)
    st.sidebar.write(f"Total examples: {total}")

    # Session state to track which example we're on
    if "idx" not in st.session_state:
        st.session_state.idx = 0

    # Buttons to navigate
    col1, col2, col3 = st.columns([1,2,1])
    with col1:
        if st.button("Previous"):
            if st.session_state.idx > 0:
                st.session_state.idx -= 1
    with col3:
        if st.button("Next"):
            if st.session_state.idx < total - 1:
                st.session_state.idx += 1

    st.sidebar.write(f"Viewing example {st.session_state.idx + 1} / {total}")

    # Optionally, a slider to jump
    idx_slider = st.sidebar.slider("Go to example", 1, total, st.session_state.idx + 1)
    st.session_state.idx = idx_slider - 1

    example = data[st.session_state.idx]

    st.subheader("Full Example JSON")
    st.json(example)  # pretty-print JSON :contentReference[oaicite:0]{index=0}

    st.subheader("Key Fields")

    # Based on the dataset structure, extract some fields
    expected = example.get("expected_result")
    math_level = example.get("math_level")
    dialog = example.get("data")

    st.markdown(f"**Expected Result:** {expected}")
    st.markdown(f"**Math Level:** {math_level}")

    if dialog:
        st.subheader("Conversation / Dialogue")
        for turn in dialog:
            role = turn.get("role")
            content = turn.get("content")
            if role and content:
                if role.lower() == "user":
                    st.markdown(f"**User:** {content}")
                elif role.lower() == "assistant":
                    st.markdown(f"**Assistant:** {content}")
                else:
                    st.markdown(f"**{role}:** {content}")

if __name__ == "__main__":
    main()
