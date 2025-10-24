import streamlit as st
import hmac

def check_password():
    """Returns True if user has entered correct password."""
    
    def password_entered():
        if hmac.compare_digest(st.session_state["password"], "JSSEcho2025"):
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if st.session_state.get("password_correct", False):
        return True

    # Password Input Section
    st.markdown("### 🔐 AI_EchoMiner Access Control")
    st.markdown("**Enter your institutional access password to continue**")
    
    st.text_input(
        "Access Password", 
        type="password", 
        on_change=password_entered, 
        key="password"
    )
    
    st.markdown("---")  # Horizontal line
    
    # Enter Button
    if st.button("🔓 Enter", type="primary", use_container_width=True):
        password_entered()
        st.rerun()
    
    if "password_correct" in st.session_state:
        st.error("❌ Incorrect password. Please try again.")
    
    return False


# ==================== REST OF YOUR APP CODE BELOW ====================
import streamlit as st
import hmac
from echo_extractor import extract_echo_data
import pandas as pd
from datetime import datetime
from PIL import Image

# ===========================
# PASSWORD PROTECTION
# ===========================
# ===========================
# PASSWORD PROTECTION
# ===========================
def check_password():
    """Returns True if user has entered correct password."""
    
    def password_entered():
        if hmac.compare_digest(st.session_state["password"], "JSSEcho2025"):
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if st.session_state.get("password_correct", False):
        return True

    st.markdown("### 🔐 AI_EchoMiner Access Control")
    st.markdown("**Enter your institutional access password to continue**")
    st.text_input(
        "Access Password", 
        type="password", 
        on_change=password_entered, 
        key="password"
    )
    
    st.markdown("---")  # Horizontal line
    
    # Enter Button
    if st.button("🔓 Enter", type="primary", use_container_width=True):
        password_entered()
        st.rerun()
    
    if "password_correct" in st.session_state:
        st.error("❌ Incorrect password. Please try again.")
    
    return False


if not check_password():
    st.stop()

# ===========================
# MAIN APPLICATION
# ===========================

# st.set_page_config(page_title="AI_EchoMiner", page_icon="🤖", layout="wide")

# Display Logo at Top Center
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    try:
        logo = Image.open("logo.png")
        st.image(logo, use_container_width=True)  # ← Fixed parameter
    except FileNotFoundError:
        st.warning("Logo file not found. Please add logo.png to repository.")

# Add some spacing
# st.markdown("<br>", unsafe_allow_html=True)

# Header
# st.title("🤖 AI_EchoMiner")
# st.subheader("AI-Powered Automated Echocardiography Data Extraction")
# st.markdown("**JSS Academy of Higher Education & Research**")
# st.markdown("---")

# Rest of your app code continues...

import streamlit as st
import pandas as pd
from pathlib import Path
import io
from datetime import datetime
import os
import sys

# Import your existing extraction function
from echo_extractor import extract_echo_data

# Page configuration
st.set_page_config(
    page_title="AI EchoMiner",
    page_icon="🏥",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for clean white background and centered design
st.markdown("""
    <style>
    .main {
        background-color: white;
    }
    .stApp {
        max-width: 900px;
        margin: 0 auto;
        padding: 20px;
    }
    h1 {
        color: #2c3e50;
        text-align: center;
        padding: 20px 0;
        font-size: 2.5em;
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
    .upload-section {
        border: 3px dashed #3498db;
        border-radius: 15px;
        padding: 40px;
        text-align: center;
        background-color: #f8f9fa;
        margin: 30px 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 2px solid #c3e6cb;
        border-radius: 10px;
        padding: 20px;
        margin: 30px 0;
        text-align: center;
    }
    .success-text {
        color: #155724;
        font-size: 24px;
        font-weight: bold;
        margin: 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 2px solid #f5c6cb;
        border-radius: 10px;
        padding: 20px;
        margin: 20px 0;
    }
    .stButton>button {
        width: 100%;
        height: 60px;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
        background-color: #3498db;
        color: white;
    }
    .stButton>button:hover {
        background-color: #2980b9;
    }
    .footer {
        text-align: center;
        color: #95a5a6;
        font-size: 12px;
        padding: 30px 0;
        margin-top: 50px;
        border-top: 1px solid #ecf0f1;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1>🏥 AI EchoMiner</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Automated Echocardiography Report Data Extraction Tool</p>", unsafe_allow_html=True)
st.markdown("<p class='institute'>JSS Academy of Higher Education and Research, Mysuru</p>", unsafe_allow_html=True)
st.markdown("<p class='institute'>This initiative is implemented as a part of DBT BUILDER Project, handled by JSS AHER, Mysore </p>", unsafe_allow_html=True)

st.markdown("---")

# Instructions
with st.expander("ℹ️ How to Use AI EchoMiner", expanded=False):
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

# File upload section
st.markdown("<div class='upload-section'>", unsafe_allow_html=True)
st.markdown("### 📁 Upload Echo Report PDF Files")
uploaded_files = st.file_uploader(
    "",
    type=['pdf'],
    accept_multiple_files=True,
    help="Select one or more PDF files containing echocardiography reports",
    label_visibility="collapsed"
)

if uploaded_files:
    st.success(f"✅ {len(uploaded_files)} file(s) uploaded successfully")
    with st.expander("View uploaded files"):
        for i, file in enumerate(uploaded_files, 1):
            st.text(f"{i}. {file.name}")

st.markdown("</div>", unsafe_allow_html=True)

# Process button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    run_button = st.button("🚀 Extract Echo Data", type="primary", use_container_width=True)

# Processing logic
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
                        # Add source filename to dataframe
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
                
                # Success message with exact count
                st.markdown(f"""
                    <div class='success-box'>
                        <p class='success-text'>✅ Successfully Extracted {total_reports} Echo Report{'s' if total_reports != 1 else ''}</p>
                    </div>
                """, unsafe_allow_html=True)
                
                # Statistics
                st.markdown("### 📊 Extraction Statistics")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Reports", total_reports)
                with col2:
                    st.metric("Files Processed", len(all_dataframes))
                with col3:
                    # Calculate completeness of key fields
                    key_fields = ['Name', 'Age / Gender', 'EF', 'FS']
                    completeness = sum(df_final[field].notna().sum() for field in key_fields if field in df_final.columns) / (len(df_final) * len(key_fields)) * 100
                    st.metric("Data Completeness", f"{completeness:.1f}%")
                
                # Data preview
                st.markdown("### 📋 Extracted Data Preview")
                st.dataframe(df_final.head(20), use_container_width=True, height=400)
                
                # Download section
                st.markdown("### 💾 Download Extracted Data")
                
                # Generate timestamp for filename
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_filename = f"JSSEchoMiner_Extracted_Data_{timestamp}.xlsx"
                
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
                            'JSSEchoMiner v1.0'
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
                
                st.success(f"✅ Ready to download! File: {output_filename}")
                
            else:
                st.markdown("""
                    <div class='error-box'>
                        <p style='color: #721c24; font-weight: bold;'>❌ No data could be extracted from the uploaded files</p>
                        <p style='color: #721c24;'>Please check if the PDFs are in the correct format</p>
                    </div>
                """, unsafe_allow_html=True)
        
        except Exception as e:
            st.markdown(f"""
                <div class='error-box'>
                    <p style='color: #721c24; font-weight: bold;'>❌ Error during extraction</p>
                    <p style='color: #721c24;'>{str(e)}</p>
                </div>
            """, unsafe_allow_html=True)
            st.exception(e)
        
        finally:
            # Cleanup temp directory
            try:
                for temp_file in temp_dir.glob("*.pdf"):
                    temp_file.unlink()
            except:
                pass

# Footer
st.markdown("---")
st.markdown("""
    <div class='footer'>
        <p><strong>AI EchoMiner v1.0</strong></p>
        <p>Developed at JSS Academy of Higher Education and Research, Mysuru</p>
        <p>This tool is conceptualized and visualized as a part of DBT-BUILDER Project, JSS AHER, Mysore funded by the Department of Biotechnology, Govt. of India.</p>
        <p>For research purposes only. Ensure compliance with institutional data policies.</p>
        <p style='margin-top: 10px;'>© 2025 JSS Academy of Higher Education and Research</p>
    </div>
""", unsafe_allow_html=True)
