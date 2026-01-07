import streamlit as st
import os
from ocr_engine import extract_text_from_pdf
from bill_parser import parse_bill
from claim_rules import claim_decision
from phi_redaction import redact_phi

# Page configuration
st.set_page_config(
    page_title="Healthcare OCR System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stApp {
        background: transparent;
    }
    div[data-testid="stMetricValue"] {
        font-size: 28px;
        color: #667eea;
    }
    .claim-eligible {
        background-color: #d4edda;
        color: #155724;
        padding: 10px 20px;
        border-radius: 10px;
        font-weight: bold;
        text-align: center;
    }
    .claim-rejected {
        background-color: #f8d7da;
        color: #721c24;
        padding: 10px 20px;
        border-radius: 10px;
        font-weight: bold;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Header
st.title("🏥 Healthcare OCR System")
st.markdown("### Upload medical bills for automated processing and claim verification")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About")
    st.write("""
    This system processes medical bills and provides:
    - **Text Extraction** from PDF files
    - **Bill Information Parsing**
    - **Claim Eligibility Decision**
    - **PHI Redaction** for privacy
    """)
    
    st.header("📋 Instructions")
    st.write("""
    1. Upload a PDF medical bill
    2. Click 'Process Bill'
    3. View the analysis results
    """)

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📄 Upload Medical Bill")
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=['pdf'],
        help="Upload a medical bill in PDF format"
    )

with col2:
    st.header("🔧 Actions")
    process_button = st.button(
        "🚀 Process Bill",
        type="primary",
        disabled=uploaded_file is None,
        use_container_width=True
    )

# Processing
if process_button and uploaded_file is not None:
    # Create temporary file
    temp_path = f"temp_{uploaded_file.name}"
    
    try:
        # Save uploaded file temporarily
        with open(temp_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        
        # Show processing status
        with st.spinner('🔄 Processing your medical bill...'):
            # Extract text
            st.info("📄 Extracting text from PDF...")
            text = extract_text_from_pdf(temp_path)
            
            # Parse bill
            st.info("🔍 Parsing bill information...")
            bill_data = parse_bill(text)
            
            # Claim decision
            st.info("🛡️ Applying claim rules...")
            claim_result = claim_decision(bill_data)
            
            # Redact PHI
            st.info("🔒 Redacting PHI...")
            safe_text = redact_phi(text)
        
        st.success("✅ Processing completed successfully!")
        
        # Display results
        st.header("📊 Analysis Results")
        
        # Bill Information
        st.subheader("📋 Bill Information")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Patient Name", bill_data['patient_name'])
        with col2:
            st.metric("Bill Number", bill_data['bill_no'])
        with col3:
            st.metric("Date", bill_data['date'])
        with col4:
            st.metric("Total Amount", f"₹{bill_data['total_amount']}")
        
        st.divider()
        
        # Claim Decision
        st.subheader("🏆 Claim Decision")
        col1, col2 = st.columns(2)
        
        with col1:
            status = claim_result['claim_status']
            if status == 'Eligible':
                st.markdown(
                    '<div class="claim-eligible">✅ Claim Eligible</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    '<div class="claim-rejected">❌ Claim Rejected</div>',
                    unsafe_allow_html=True
                )
        
        with col2:
            confidence = int(claim_result['confidence'] * 100)
            st.metric("Confidence Score", f"{confidence}%")
            st.progress(claim_result['confidence'])
        
        st.divider()
        
        # Redacted Text
        st.subheader("🔒 Redacted Text (PHI Removed)")
        with st.expander("Click to view redacted text", expanded=False):
            st.text_area(
                "Redacted Content",
                safe_text,
                height=300,
                label_visibility="collapsed"
            )
        
        # Download results
        st.divider()
        st.subheader("💾 Download Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Create JSON download
            import json
            result_json = json.dumps({
                "bill_data": bill_data,
                "claim_result": claim_result
            }, indent=4)
            
            st.download_button(
                label="📥 Download Analysis (JSON)",
                data=result_json,
                file_name="bill_analysis.json",
                mime="application/json"
            )
        
        with col2:
            st.download_button(
                label="📥 Download Redacted Text",
                data=safe_text,
                file_name="redacted_text.txt",
                mime="text/plain"
            )
        
    except Exception as e:
        st.error(f"❌ Error processing file: {str(e)}")
    
    finally:
        # Clean up temporary file
        if os.path.exists(temp_path):
            os.remove(temp_path)

# Footer
st.divider()
st.markdown("""
    <div style='text-align: center; color: white; padding: 20px;'>
        <p>🏥 Healthcare OCR System | Built with Streamlit</p>
    </div>
    """, unsafe_allow_html=True)
