import streamlit as st
import ast

st.set_page_config(page_title="AutoReview Code", page_icon="🤖")

st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    .stButton > button {
        background-color: #4f46e5;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: bold;
    }

    .stButton > button:hover {
        background-color: #3730a3;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

def clear_code():
    st.session_state.code_input = ""

st.markdown("""
<div style="
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
">
    <h1 style="color: white; margin-bottom: 10px;">
        🤖 AutoReview Code
    </h1>
    <p style="font-size: 18px;">
        Paste your Python code and get an instant review.
    </p>
</div>
""", unsafe_allow_html=True)

code = st.text_area(
    "Your Python Code",
    height=300,
    placeholder="Example: print('Hello')",
    key="code_input"
)

column1, column2 = st.columns(2)

with column1:
    review_button = st.button("Review Code")

with column2:
    st.button("Clear Code", on_click=clear_code)

if review_button:
    if not code.strip():
        st.warning("Please paste some code first.")

    else:
        try:
            ast.parse(code)

            lines = len(code.splitlines())
            words = len(code.split())
            characters = len(code)
            functions = code.count("def ")

            st.subheader("Code Statistics")

            stat1, stat2, stat3, stat4 = st.columns(4)
            stat1.metric("Lines", lines)
            stat2.metric("Words", words)
            stat3.metric("Characters", characters)
            stat4.metric("Functions", functions)

            issues = []

            if "print(" in code:
                issues.append(
                    "Avoid leaving unnecessary print statements in final code."
                )

            if "== None" in code:
                issues.append(
                    "Use 'is None' instead of '== None'."
                )

            if lines > 20 and "#" not in code:
                issues.append(
                    "Add comments to explain longer code."
                )

            score = max(100 - (len(issues) * 20), 0)

            st.success(
                "Syntax is correct! Your Python code can be read successfully."
            )

            st.subheader(f"Review Score: {score}/100")
            st.progress(score)

            st.subheader("Review Result")

            if issues:
                for issue in issues:
                    st.warning(issue)

                report = "\n".join(f"- {issue}" for issue in issues)

            else:
                st.success("Excellent! No basic code-quality issues found.")
                report = "No basic code-quality issues found."

            download_text = (
                "AUTO REVIEW CODE REPORT\n"
                "=======================\n\n"
                f"Review Score: {score}/100\n"
                f"Lines: {lines}\n"
                f"Words: {words}\n"
                f"Characters: {characters}\n"
                f"Functions: {functions}\n\n"
                f"Review Result:\n{report}"
            )

            st.download_button(
                label="Download Review Report",
                data=download_text,
                file_name="code_review_report.txt",
                mime="text/plain"
            )

        except SyntaxError as error:
            st.error(
                f"Syntax error on line {error.lineno}: {error.msg}"
            )