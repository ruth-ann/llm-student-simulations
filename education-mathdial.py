import streamlit as st
import requests
import json

# URL of the jsonl file
JSONL_URL = "https://raw.githubusercontent.com/eth-nlped/mathdial/main/data/train.jsonl"

@st.cache_data  # cache so we don’t re-download every time
def load_data():
    resp = requests.get(JSONL_URL)
    resp.raise_for_status()
    lines = resp.text.splitlines()
    examples = [json.loads(line) for line in lines]
    return examples

def main():
    st.title("MathDial Dataset Viewer")

    data = load_data()
    total = len(data)
    st.sidebar.write(f"Total examples: {total}")

    # Use session state to store the current index
    if "idx" not in st.session_state:
        st.session_state.idx = 0

    # Navigation buttons
    col1, col2, col3 = st.columns([1,2,1])
    with col1:
        if st.button("Previous"):
            if st.session_state.idx > 0:
                st.session_state.idx -= 1
    with col3:
        if st.button("Next"):
            if st.session_state.idx < total - 1:
                st.session_state.idx += 1

    st.sidebar.write(f"Current example: {st.session_state.idx + 1} / {total}")

    # Display the current example
    example = data[st.session_state.idx]
    st.subheader("Full Example JSON")
    st.json(example)

    # Optionally, display some important fields in a nicer layout
    st.subheader("Key Fields")
    qid = example.get("qid")
    question = example.get("question")
    ground_truth = example.get("ground_truth")
    scenario = example.get("scenario")
    student_profile = example.get("student_profile")

    st.markdown(f"**qid:** {qid}")
    st.markdown(f"**scenario:** {scenario}")
    st.markdown("**Question:**")
    st.write(question)
    st.markdown("**Ground Truth Answer:**")
    st.write(ground_truth)
    st.markdown("**Student Profile:**")
    st.write(student_profile)

    # Dialogue for MathDial dataset
    if "dialogue" in example:
        st.subheader("Dialogue")
        for turn in example["dialogue"]:
            speaker = turn.get("speaker", "")
            text = turn.get("text", "")
            st.markdown(f"**{speaker}:** {text}")

    # Extra: If the example has a 'conversation' field, split on |EOM|
    if "conversation" in example:
        st.subheader("Conversation (Split by |EOM|)")
        raw_conv = example["conversation"]

        # Split by the delimiter |EOM|
        turns = [t.strip() for t in raw_conv.split("|EOM|") if t.strip()]

        for i, turn in enumerate(turns, start=1):
            st.markdown(f"**Turn {i}:**")
            st.write(turn)
            st.markdown("---")

if __name__ == "__main__":
    main()
