import streamlit as st
import hmac
from echo_extractor import extract_echo_data
import pandas as pd
from datetime import datetime
from PIL import Image
from pathlib import Path
import io

# ===========================
# PAGE CONFIGURATION
# ===========================
st.set_page_config(
    page_title="AI_EchoMiner",
    page_icon="🤖",
    layout="wide"
)

# ===========================
# PASSWORD HELPER FUNCTION
# ===========================
def check_password_on_enter(password_input):
    """Check password when Enter key is pressed in text input."""
    if password_input and hmac.compare_digest(password_input, "JSSEcho2025"):
        st.session_state["password_correct"] = True
        st.rerun()

# ===========================
# PASSWORD PROTECTION
# ===========================
def check_password():
    """Returns True if user has entered correct password."""
    
    if st.session_state.get("password_correct", False):
        return True

    st.markdown("### 🔐 AI_EchoMiner Access Control")
    st.markdown("**Enter your institutional access password to continue**")
    
    password_input = st.text_input(
        "Access Password", 
        type="password", 
        key="password_input",
        on_change=lambda: check_password_on_enter(password_input)
    )
    
    st.markdown("---")
    
    # Enter Button
    if st.button("🔓 Enter", type="primary", use_container_width=True):
        if hmac.compare_digest(password_input, "JSSEcho2025"):
            st.session_state["password_correct"] = True
            st.rerun()
        else:
            st.error("❌ Incorrect password. Please try again.")
    
    return False

# ===== CRITICAL: CHECK PASSWORD BEFORE SHOWING APP =====
if not check_password():
    st.stop()

# ===========================
# MAIN APPLICATION - HEADER
# ===========================

# Display Logo at Top Center - Reduced Size
# Display Logo at Top Center - Properly Centered
st.markdown("""
    <div style='text-align: center;'>
        <img src='file:///logo.png' width='250'>
    </div>
""", unsafe_allow_html=True)

# Alternative if logo.png is in repo root:
try:
    logo = Image.open("logo.png")
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.image(logo, use_container_width=False, width=250)
except FileNotFoundError:
    st.warning("Logo file not found. Please add logo.png to repository.")
# Header with CSS styling - CENTERED TITLE
st.markdown("""
    <style>
    .header-title {
        color: #2c3e50;
        font-size: 2.5em;
        font-weight: bold;
        margin: 20px 0;
        text-align: center;
    }
    .subtitle {
        text-align: center;
        color: #7f8c8d;
        font-size: 1.2em;
        margin-bottom: 10px;
    }
    .institute {
        text-align: center;
        color: #95a5a6;
        font-size: 0.9em;
        margin-bottom: 40px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='header-title'>🏥 AI_EchoMiner</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Automated Echocardiography Report Data Extraction Tool</p>", unsafe_allow_html=True)
st.markdown("<p class='institute'>JSS Academy of Higher Education and Research, Mysuru</p>", unsafe_allow_html=True)
st.markdown("<p class='institute'>This initiative is implemented as a part of DBT BUILDER Project, handled by JSS AHER, Mysore</p>", unsafe_allow_html=True)

st.markdown("---")

# ===========================
# INSTRUCTIONS
# ===========================
with st.expander("ℹ️ How to Use AI_EchoMiner", expanded=False):
    st.markdown("""
    **Steps:**
    1. Click on **Browse files** to select one or more echo report PDF files
    2. Click the **🚀 Extract Echo Data** button to start processing
    3. View the extracted data preview on screen
    4. Download the complete results as an Excel file
    
    **Note:** 
    - Supported format: PDF files only
    - Can process multiple PDFs simultaneously
    - Extracts 50+ echocardiography variables per report
    """)

# ===========================
# FILE UPLOAD SECTION
# ===========================
st.markdown("### 📁 Upload Echo Report PDF Files")
uploaded_files = st.file_uploader(
    "Select one or more PDF files",
    type=['pdf'],
    accept_multiple_files=True,
    help="Select one or more PDF files containing echocardiography reports"
)

if uploaded_files:
    st.success(f"✅ {len(uploaded_files)} file(s) uploaded successfully")

# ===========================
# EXTRACTION BUTTON
# ===========================
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    run_button = st.button("🚀 Extract Echo Data", type="primary", use_container_width=True)

# ===========================
# PROCESSING LOGIC
# ===========================
if run_button:
    if not uploaded_files:
        st.warning("⚠️ Please upload at least one PDF file before clicking Extract Data")
    else:
        # Create temp directory if it doesn't exist
        temp_dir = Path("temp_uploads")
        temp_dir.mkdir(exist_ok=True)
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            all_dataframes = []
            total_files = len(uploaded_files)
            
            status_text.text("Starting extraction process...")
            
            for idx, uploaded_file in enumerate(uploaded_files):
                # Update progress
                progress = (idx + 1) / total_files
                progress_bar.progress(progress)
                status_text.text(f"Processing {uploaded_file.name}... ({idx + 1}/{total_files})")
                
                # Save uploaded file temporarily
                temp_path = temp_dir / uploaded_file.name
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Extract data using your existing function
                try:
                    df = extract_echo_data(str(temp_path))
                    if df is not None and not df.empty:
                        df['Source_File'] = uploaded_file.name
                        all_dataframes.append(df)
                except Exception as file_error:
                    st.warning(f"⚠️ Could not process {uploaded_file.name}: {str(file_error)}")
                
                # Clean up temp file
                try:
                    temp_path.unlink()
                except:
                    pass
            
            progress_bar.empty()
            status_text.empty()
            
            if all_dataframes:
                # Combine all dataframes
                df_final = pd.concat(all_dataframes, ignore_index=True)
                total_reports = len(df_final)
                
                # Success message
                st.success(f"✅ Successfully Extracted {total_reports} Echo Report(s)")
                
                # Statistics
                st.markdown("### 📊 Extraction Statistics")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Reports", total_reports)
                with col2:
                    st.metric("Files Processed", len(all_dataframes))
                with col3:
                    st.metric("Variables Extracted", len(df_final.columns))
                
                # Data preview
                st.markdown("### 📋 Extracted Data Preview")
                st.dataframe(df_final.head(20), use_container_width=True, height=400)
                
                # Download section
                st.markdown("### 💾 Download Extracted Data")
                
                # Generate timestamp for filename
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_filename = f"AI_EchoMiner_Output_{timestamp}.xlsx"
                
                # Create Excel file in memory
                output = io.BytesIO()
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    # Main data sheet
                    df_final.to_excel(writer, sheet_name='Extracted Data', index=False)
                    
                    # Summary sheet
                    summary_data = {
                        'Metric': [
                            'Total Reports Extracted',
                            'Total Files Processed',
                            'Extraction Date',
                            'Extraction Time',
                            'Tool Version'
                        ],
                        'Value': [
                            total_reports,
                            len(all_dataframes),
                            datetime.now().strftime("%Y-%m-%d"),
                            datetime.now().strftime("%H:%M:%S"),
                            'AI_EchoMiner v1.0'
                        ]
                    }
                    summary_df = pd.DataFrame(summary_data)
                    summary_df.to_excel(writer, sheet_name='Summary', index=False)
                
                output.seek(0)
                
                # Download button
                st.download_button(
                    label="📥 Download Excel File",
                    data=output,
                    file_name=output_filename,
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
                
            else:
                st.error("❌ No data could be extracted from the uploaded files. Please check the PDF format.")
        
        except Exception as e:
            st.error(f"❌ Error during extraction: {str(e)}")
            st.exception(e)
        
        finally:
            # Cleanup temp directory
            try:
                for temp_file in temp_dir.glob("*.pdf"):
                    temp_file.unlink()
            except:
                pass

# ===========================
# FOOTER
# ===========================
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #7f8c8d; font-size: 12px; padding: 30px 0; margin-top: 50px; border-top: 1px solid #ecf0f1;'>
        <p><strong>AI_EchoMiner v1.0</strong></p>
        <p>Developed at JSS Academy of Higher Education and Research, Mysuru</p>
        <p>This tool is conceptualized and visualized as a part of DBT-BUILDER Project, JSS AHER, Mysore funded by the Department of Biotechnology, Govt. of India.</p>
        <p>For research purposes only. Ensure compliance with institutional data policies.</p>
        <p style='margin-top: 10px; font-weight: bold;'>© 2025 JSS Academy of Higher Education and Research. All Rights Reserved.</p>
    </div>
""", unsafe_allow_html=True)
