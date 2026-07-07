import streamlit as st
from crew import kickoff_research
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Deep Researcher", page_icon="🔬", layout="wide")

# Custom CSS for a professional look
st.markdown("""
<style>
    .main-title {
        font-size: 3rem !important;
        font-weight: 800 !important;
        background: -webkit-linear-gradient(45deg, #4F46E5, #06B6D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0 !important;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #6B7280;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 🤖 Agentic Workflow")
    st.markdown("""
    **1. Web Searcher 🔍**
    Searches the internet for real-time facts.
    
    **2. Research Analyst 🧠**
    Verifies claims and drops duplicate info.
    
    **3. Tech Writer ✍️**
    Synthesizes notes into a clean report.
    """)
    st.markdown("---")
    st.caption("Powered by DeepSeek-R1, CrewAI, and Serper.dev")

# Main Content
st.markdown('<p class="main-title">Multi-Agent Deep Researcher</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">An open-source, local AI system that performs deep web research and synthesizes cited reports.</p>', unsafe_allow_html=True)

# Check for API key
api_key = os.environ.get("SERPER_API_KEY")
if not api_key or api_key == "your_api_key_here":
    st.error("⚠️ SERPER_API_KEY is not set! Please add it to your `.env` file and restart the app.")
    st.stop()

# Input area
st.markdown("### What would you like to research?")
col1, col2 = st.columns([4, 1])
with col1:
    query = st.text_input("Query", label_visibility="collapsed", placeholder="e.g., What are the latest breakthroughs in solid-state batteries?")
with col2:
    start_btn = st.button("🚀 Start Research", use_container_width=True, type="primary")

if start_btn:
    if not query.strip():
        st.warning("Please enter a research query.")
    else:
        with st.status("🤖 **Agents are researching...**", expanded=True) as status:
            st.write("🔍 Web Search Agent is looking up facts...")
            st.write("🧠 Research Analyst is verifying data...")
            st.write("✍️ Technical Writer is drafting the report...")
            
            try:
                # Run the crew
                result = kickoff_research(query)
                status.update(label="✅ **Research Complete!**", state="complete", expanded=False)
                
                st.markdown("### 📑 Final Research Report")
                with st.container(border=True):
                    st.markdown(result)
                
            except Exception as e:
                status.update(label="❌ **Error occurred**", state="error", expanded=True)
                st.error(f"An error occurred during research: {e}")

