import streamlit as st

from utils.pdf_reader import extract_text_from_pdf
from utils.text_cleaner import clean_extracted_text
from utils.llm_summarizer import summarize_with_llm
from utils.rag_qa import ask_question_with_rag
from features.paper_insights import generate_paper_insight

st.set_page_config(
    page_title="Research Paper Explainer",
    page_icon="📘",
    layout="wide"
)

# ---------------------------
# Helper functions
# ---------------------------
def build_insights_text(insights):
    sections = []

    if insights["simple"]:
        sections.append("EXPLAIN SIMPLY\n" + insights["simple"])

    if insights["contributions"]:
        sections.append("KEY CONTRIBUTIONS\n" + insights["contributions"])

    if insights["methodology"]:
        sections.append("METHODOLOGY\n" + insights["methodology"])

    if insights["limitations"]:
        sections.append("LIMITATIONS\n" + insights["limitations"])

    if insights["future_work"]:
        sections.append("FUTURE WORK\n" + insights["future_work"])

    return "\n\n-----------------------------\n\n".join(sections)


def build_chat_history_text(chat_history):
    if not chat_history:
        return "No questions asked yet."

    output = []

    for i, qa in enumerate(chat_history, start=1):
        block = (
            f"Question {i}\n"
            f"You: {qa['question']}\n\n"
            f"AI: {qa['answer']}\n\n"
            f"Retrieved Context:\n{qa['context']}\n"
            f"{'-' * 50}"
        )
        output.append(block)

    return "\n\n".join(output)


# ---------------------------
# Session state
# ---------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "summary" not in st.session_state:
    st.session_state.summary = None

if "insights" not in st.session_state:
    st.session_state.insights = {
        "simple": None,
        "contributions": None,
        "methodology": None,
        "limitations": None,
        "future_work": None
    }

if "cleaned_text" not in st.session_state:
    st.session_state.cleaned_text = None

if "file_name" not in st.session_state:
    st.session_state.file_name = None


# ---------------------------
# Sidebar
# ---------------------------
with st.sidebar:
    st.title("📘 Paper Assistant")
    st.markdown("Upload a research paper and analyze it with AI.")

    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

    if uploaded_file is not None:
        st.session_state.file_name = uploaded_file.name

    st.markdown("---")

    if st.button("🗑 Clear Chat History", use_container_width=True):
        st.session_state.chat_history = []

    if st.button("♻ Reset All Results", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.summary = None
        st.session_state.insights = {
            "simple": None,
            "contributions": None,
            "methodology": None,
            "limitations": None,
            "future_work": None
        }

    st.markdown("---")

    st.subheader("📊 Session Info")
    st.write(f"Questions asked: {len(st.session_state.chat_history)}")

    if st.session_state.file_name:
        st.write(f"Loaded file: {st.session_state.file_name}")

    st.markdown("---")
    st.caption("Built with Streamlit + Hugging Face + Semantic RAG")


# ---------------------------
# Header
# ---------------------------
st.title("📘 Research Paper Explainer")
st.markdown(
    "Upload a PDF research paper, generate AI insights, ask questions, and download results."
)

if uploaded_file is None:
    st.info("Upload a PDF from the sidebar to begin.")
    st.stop()


# ---------------------------
# Read + clean text
# ---------------------------
raw_text = extract_text_from_pdf(uploaded_file)
text = clean_extracted_text(raw_text)
st.session_state.cleaned_text = text

st.success(f"Loaded paper: **{st.session_state.file_name}**")


# ---------------------------
# Action buttons
# ---------------------------
st.subheader("🛠 AI Analysis Tools")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Generate Summary", use_container_width=True):
        with st.spinner("Generating summary..."):
            st.session_state.summary = summarize_with_llm(text)

with col2:
    if st.button("Explain Simply", use_container_width=True):
        with st.spinner("Explaining simply..."):
            st.session_state.insights["simple"] = generate_paper_insight(text, "simple")

with col3:
    if st.button("Key Contributions", use_container_width=True):
        with st.spinner("Extracting contributions..."):
            st.session_state.insights["contributions"] = generate_paper_insight(text, "contributions")

col4, col5, col6 = st.columns(3)

with col4:
    if st.button("Methodology", use_container_width=True):
        with st.spinner("Extracting methodology..."):
            st.session_state.insights["methodology"] = generate_paper_insight(text, "methodology")

with col5:
    if st.button("Limitations", use_container_width=True):
        with st.spinner("Extracting limitations..."):
            st.session_state.insights["limitations"] = generate_paper_insight(text, "limitations")

with col6:
    if st.button("Future Work", use_container_width=True):
        with st.spinner("Extracting future work..."):
            st.session_state.insights["future_work"] = generate_paper_insight(text, "future_work")


# ---------------------------
# Tabs
# ---------------------------
tab1, tab2, tab3, tab4 = st.tabs(["📄 Extracted Text", "🧾 Summary", "🧠 Insights", "💬 Q&A"])

with tab1:
    st.subheader("📄 Extracted Text")
    st.text_area(
        "Cleaned paper text",
        st.session_state.cleaned_text,
        height=500,
        label_visibility="collapsed"
    )

with tab2:
    st.subheader("🧾 AI Summary")

    if st.session_state.summary:
        st.write(st.session_state.summary)

        st.download_button(
            label="⬇ Download Summary",
            data=st.session_state.summary,
            file_name="paper_summary.txt",
            mime="text/plain",
            use_container_width=True
        )
    else:
        st.info("Use **Generate Summary** to create a summary.")

with tab3:
    st.subheader("🧠 Paper Insights")

    if st.session_state.insights["simple"]:
        st.markdown("### 🧒 Explain Simply")
        st.write(st.session_state.insights["simple"])
        st.markdown("---")

    if st.session_state.insights["contributions"]:
        st.markdown("### 🌟 Key Contributions")
        st.write(st.session_state.insights["contributions"])
        st.markdown("---")

    if st.session_state.insights["methodology"]:
        st.markdown("### ⚙️ Methodology")
        st.write(st.session_state.insights["methodology"])
        st.markdown("---")

    if st.session_state.insights["limitations"]:
        st.markdown("### ⚠️ Limitations")
        st.write(st.session_state.insights["limitations"])
        st.markdown("---")

    if st.session_state.insights["future_work"]:
        st.markdown("### 🔮 Future Work")
        st.write(st.session_state.insights["future_work"])
        st.markdown("---")

    insights_text = build_insights_text(st.session_state.insights)

    if insights_text:
        st.download_button(
            label="⬇ Download Insights",
            data=insights_text,
            file_name="paper_insights.txt",
            mime="text/plain",
            use_container_width=True
        )
    else:
        st.info("Use the insight buttons above to generate paper insights.")

with tab4:
    st.subheader("💬 Ask Questions About the Paper")

    question = st.chat_input("Ask something about the paper...")

    if question:
        with st.spinner("Generating answer..."):
            result = ask_question_with_rag(text, question)

        st.session_state.chat_history.append({
            "question": question,
            "answer": result["answer"],
            "context": result["context"]
        })

    if st.session_state.chat_history:
        st.subheader("🧠 Conversation")

        for qa in st.session_state.chat_history:
            with st.chat_message("user"):
                st.write(qa["question"])

            with st.chat_message("assistant"):
                st.write(qa["answer"])

                with st.expander("Show Retrieved Context"):
                    st.write(qa["context"])

        chat_text = build_chat_history_text(st.session_state.chat_history)

        st.download_button(
            label="⬇ Download Q&A History",
            data=chat_text,
            file_name="paper_qa_history.txt",
            mime="text/plain",
            use_container_width=True
        )
    else:
        st.info("Ask a question to start the conversation.")