from dotenv import load_dotenv
load_dotenv()

from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "student.db"

import streamlit as st
import os
import sqlite3
from google import genai

# Configure API key
from google import genai

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(question, prompt):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[prompt, question]
    )
    return response.text

# Retrieve data from SQL database
def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows

# Define prompt
prompt = """
You are an expert in converting English questions into SQL queries.

The SQL database is named STUDENT and contains these columns:
NAME, CLASS, SECTION.

Example 1:
Question: How many student records are present?
SQL: SELECT COUNT(*) FROM STUDENT;

Example 2:
Question: Tell me all students studying in Data Science class.
SQL: SELECT * FROM STUDENT WHERE CLASS = 'Data Science';

Return only the SQL query without markdown code blocks or explanations.
"""

# Streamlit App

st.set_page_config(page_title="Gemini SQL App")

#CSS


st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* ---------- Animations ---------- */
@keyframes gradientShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(24px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes floatY {
    0%, 100% { transform: translateY(0); }
    50%      { transform: translateY(-10px); }
}
@keyframes pulseGlow {
    0%, 100% { box-shadow: 0 0 0 0 rgba(139, 92, 246, 0.5); }
    50%      { box-shadow: 0 0 0 12px rgba(139, 92, 246, 0); }
}
@keyframes shine {
    from { transform: translateX(-120%) skewX(-20deg); }
    to   { transform: translateX(220%) skewX(-20deg); }
}
@keyframes slideIn {
    from { opacity: 0; transform: translateX(-20px); }
    to   { opacity: 1; transform: translateX(0); }
}

/* ---------- Base ---------- */
html, body, .stApp, .stApp * {
    font-family: 'Inter', sans-serif;
}

/* Main background (animated) */
.stApp {
    background: linear-gradient(-45deg, #0f172a, #1e1b4b, #1e293b, #172554);
    background-size: 400% 400%;
    animation: gradientShift 18s ease infinite;
    color: white;
}

/* Main container */
.block-container {
    max-width: 1000px;
    padding-top: 2rem;
    animation: fadeUp 0.7s ease both;
}

/* Headings */
h1, h2, h3 {
    color: #f8fafc !important;
}

/* Section subheaders get an accent bar */
h3 {
    border-left: 4px solid #8b5cf6;
    padding-left: 12px !important;
    animation: slideIn 0.5s ease both;
}

/* Input label */
div[data-testid="stTextInput"] label p {
    color: #c7d2fe !important;
    font-weight: 600;
    letter-spacing: 0.5px;
}

/* Input box */
div[data-testid="stTextInput"] input {
    background-color: #334155;
    color: white;
    border: 1px solid #64748b;
    border-radius: 10px;
    padding: 12px;
    transition: all 0.3s ease;
}
div[data-testid="stTextInput"] input::placeholder {
    color: #94a3b8;
}
div[data-testid="stTextInput"] input:hover {
    border-color: #a5b4fc;
    transform: translateY(-1px);
}
div[data-testid="stTextInput"] input:focus {
    border-color: #8b5cf6;
    background-color: #3b4a63;
    box-shadow: 0 0 0 4px rgba(139, 92, 246, 0.25),
                0 8px 24px rgba(99, 102, 241, 0.25);
    outline: none;
}

/* Button */
.stButton > button {
    position: relative;
    overflow: hidden;
    background: linear-gradient(90deg, #6366f1, #8b5cf6, #6366f1);
    background-size: 200% auto;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 25px;
    font-weight: bold;
    transition: 0.3s;
    box-shadow: 0 6px 18px rgba(99, 102, 241, 0.35);
    animation: pulseGlow 2.6s infinite;
}

/* Button shine sweep */
.stButton > button::after {
    content: "";
    position: absolute;
    top: 0; left: 0;
    width: 40%; height: 100%;
    background: rgba(255, 255, 255, 0.25);
    transform: translateX(-120%) skewX(-20deg);
}

/* Button hover */
.stButton > button:hover {
    background-position: right center;
    color: white;
    border: none;
    transform: translateY(-3px) scale(1.04);
    box-shadow: 0 12px 28px rgba(139, 92, 246, 0.55);
    animation: none;
}
.stButton > button:hover::after {
    animation: shine 0.8s ease;
}
.stButton > button:active {
    transform: translateY(0) scale(0.97);
}

/* SQL code container */
.stCode {
    border-radius: 12px;
}
div[data-testid="stCode"] {
    border-radius: 14px;
    border: 1px solid rgba(139, 92, 246, 0.45);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    animation: fadeUp 0.6s ease both;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
div[data-testid="stCode"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 16px 40px rgba(99, 102, 241, 0.35);
}

/* Result rows (st.write output) */
div[data-testid="stJson"] {
    background: rgba(51, 65, 85, 0.55);
    border: 1px solid rgba(148, 163, 184, 0.25);
    border-left: 4px solid #6366f1;
    border-radius: 12px;
    padding: 10px 14px;
    margin-bottom: 8px;
    backdrop-filter: blur(6px);
    animation: slideIn 0.5s ease both;
    transition: all 0.25s ease;
}
div[data-testid="stJson"]:hover {
    background: rgba(99, 102, 241, 0.22);
    border-left-color: #c4b5fd;
    transform: translateX(8px) scale(1.01);
    box-shadow: 0 8px 22px rgba(99, 102, 241, 0.3);
}

/* Alerts (warning / error) */
div[data-testid="stAlert"] {
    border-radius: 12px;
    animation: fadeUp 0.4s ease both;
}

/* Spinner / scrollbar polish */
::-webkit-scrollbar { width: 10px; }
::-webkit-scrollbar-track { background: #0f172a; }
::-webkit-scrollbar-thumb {
    background: linear-gradient(#6366f1, #8b5cf6);
    border-radius: 10px;
}

/* Remove default top padding */
header {
    background: transparent !important;
}

/* ---------- Hero banner ---------- */
.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #312e81, #6366f1, #8b5cf6);
    background-size: 200% 200%;
    animation: gradientShift 8s ease infinite, fadeUp 0.8s ease both;
    padding: 30px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 20px 50px rgba(79, 70, 229, 0.4);
    transition: transform 0.4s ease, box-shadow 0.4s ease;
}
.hero:hover {
    transform: translateY(-4px);
    box-shadow: 0 28px 60px rgba(99, 102, 241, 0.55);
}
.hero::before, .hero::after {
    content: "";
    position: absolute;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.10);
    animation: floatY 6s ease-in-out infinite;
}
.hero::before { width: 160px; height: 160px; top: -50px; left: -40px; }
.hero::after  { width: 110px; height: 110px; bottom: -35px; right: 30px; animation-delay: 1.5s; }
.hero h1 { position: relative; z-index: 1; margin: 0; }
.hero p  { position: relative; z-index: 1; }
.hero .emoji {
    display: inline-block;
    font-size: 42px;
    animation: floatY 3s ease-in-out infinite;
}

/* ---------- Example chips ---------- */
.chips {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    justify-content: center;
    margin: 6px 0 22px 0;
}
.chip {
    background: rgba(99, 102, 241, 0.15);
    border: 1px solid rgba(165, 180, 252, 0.4);
    color: #e0e7ff;
    padding: 8px 16px;
    border-radius: 999px;
    font-size: 14px;
    cursor: default;
    transition: all 0.25s ease;
    animation: fadeUp 0.7s ease both;
}
.chip:nth-child(2) { animation-delay: 0.1s; }
.chip:nth-child(3) { animation-delay: 0.2s; }
.chip:nth-child(4) { animation-delay: 0.3s; }
.chip:hover {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    transform: translateY(-4px) scale(1.06);
    box-shadow: 0 10px 22px rgba(99, 102, 241, 0.45);
}

/* ---------- Info cards ---------- */
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
    margin-bottom: 28px;
}
.card {
    background: rgba(30, 41, 59, 0.7);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    backdrop-filter: blur(8px);
    animation: fadeUp 0.8s ease both;
    transition: all 0.3s ease;
}
.card:nth-child(2) { animation-delay: 0.15s; }
.card:nth-child(3) { animation-delay: 0.3s; }
.card:hover {
    transform: translateY(-8px);
    border-color: #8b5cf6;
    background: rgba(79, 70, 229, 0.25);
    box-shadow: 0 16px 36px rgba(99, 102, 241, 0.4);
}
.card .icon {
    font-size: 32px;
    display: inline-block;
    transition: transform 0.3s ease;
}
.card:hover .icon { transform: scale(1.3) rotate(-8deg); }
.card h4 { color: #f1f5f9; margin: 10px 0 6px 0; }
.card p  { color: #cbd5e1; font-size: 14px; margin: 0; }

/* ---------- Footer ---------- */
.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    margin-top: 40px;
    padding-top: 16px;
    border-top: 1px solid rgba(148, 163, 184, 0.2);
}

/* Respect users who prefer less motion */
@media (prefers-reduced-motion: reduce) {
    * { animation: none !important; transition: none !important; }
}

</style>
""", unsafe_allow_html=True)


#HTML

st.markdown("""
<div class="hero">
    <div class="emoji">🧠</div>
    <h1 style="color:white;">
        AI SQL Assistant
    </h1>
    <p style="color:#e0e7ff; font-size:17px;">
        Ask questions in English and get answers
        directly from your database.
    </p>
    <p style="color:#c7d2fe;">
        Powered by Gemini AI + SQLite
    </p>
</div>

<div class="cards">
    <div class="card">
        <div class="icon">💬</div>
        <h4>Ask in English</h4>
        <p>No SQL knowledge needed. Just type your question.</p>
    </div>
    <div class="card">
        <div class="icon">⚡</div>
        <h4>Instant SQL</h4>
        <p>Gemini converts your question into a SQL query.</p>
    </div>
    <div class="card">
        <div class="icon">📊</div>
        <h4>Live Results</h4>
        <p>See answers pulled straight from your database.</p>
    </div>
</div>

<div class="chips">
    <span class="chip">💡 How many student records are present?</span>
    <span class="chip">💡 Tell me all students studying in Data Science class</span>
    <span class="chip">💡 List all students in Section A</span>
</div>
""", unsafe_allow_html=True)


question = st.text_input("Input:", key="input")
submit = st.button("Ask the question")

if submit:
    if question.strip():
        try:
            response = get_gemini_response(question, prompt)
            st.subheader("Generated SQL Query")
            st.code(response, language="sql")

            response = read_sql_query(response, DB_PATH)

            st.subheader("The Response Is")
            for row in response:
                st.write(row)

        except Exception as e:
            st.error(str(e))
    else:
        st.warning("Please enter a question.")

st.markdown("""
<div class="footer">
    Built with Streamlit · Gemini AI · SQLite
</div>
""", unsafe_allow_html=True)