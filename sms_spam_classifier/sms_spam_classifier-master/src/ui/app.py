import streamlit as st
from src.ui.components import (
    render_header, 
    render_input_section, 
    render_result_section,
    render_example_section,
    render_about_section
)
from src.ui.style import apply_custom_css
from src.model.classifier import load_or_train_model, predict_spam_probability
from src.utils.data_loader import load_dataset

def run_app():
    # Page configuration
    st.set_page_config(
        page_title="SMS Spam Detector",
        page_icon="📱",
        layout="wide"
    )
    
    # Apply custom CSS for glass morphism effect
    apply_custom_css()
    
    # Initialize session state if not exists
    if 'model' not in st.session_state:
        with st.spinner("Loading model... This may take a moment"):
            st.session_state.model, st.session_state.vectorizer = load_or_train_model()
            st.session_state.df = load_dataset()
    
    # Header section
    render_header()
    
    # Main content container with three columns
    col1, col2 = st.columns([2, 1])
    
    # Input section (Left column)
    with col1:
        message, submitted = render_input_section()
        
        # Result section (display after submission)
        if submitted and message:
            probability, is_spam = predict_spam_probability(
                message, 
                st.session_state.model, 
                st.session_state.vectorizer
            )
            render_result_section(message, probability, is_spam)
    
    # Right column for examples and information
    with col2:
        render_example_section(st.session_state.df)
    
    # About section
    render_about_section()

if __name__ == "__main__":
    run_app()