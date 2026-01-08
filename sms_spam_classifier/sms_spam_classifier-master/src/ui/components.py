import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from src.model.classifier import predict_spam_probability
import plotly.express as px
from src.model.preprocessor import preprocess_text, get_top_features
from src.utils.evaluation import get_model_performance

def render_header():
    """Render the app header with title and description"""
    st.markdown("""
        <div class="header-container">
            <h1>📱 SMS Spam Detector</h1>
            <p class="subtitle">
                Detect unwanted spam messages using machine learning
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div class='separator'></div>", unsafe_allow_html=True)

def render_input_section():
    """Render the message input section"""
    st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
    st.markdown("<h2>Check your message</h2>", unsafe_allow_html=True)
    
    message = st.text_area(
        "Enter an SMS message to classify",
        placeholder="Type or paste your SMS message here...",
        height=150,
        key="sms_input"
    )
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        submitted = st.button(
            "Analyze Message", 
            type="primary",
            use_container_width=True
        )
    
    st.markdown("</div>", unsafe_allow_html=True)
    return message, submitted

def render_result_section(message, probability, is_spam):
    """Render the classification result section"""
    st.markdown("<div class='glass-panel result-panel'>", unsafe_allow_html=True)
    
    # Display classification result
    st.markdown("<h2>Analysis Result</h2>", unsafe_allow_html=True)
    
    # Display the message
    st.markdown("<p><strong>Message:</strong></p>", unsafe_allow_html=True)
    st.markdown(f"<div class='message-box'>{message}</div>", unsafe_allow_html=True)
    
    # Create columns for the result
    col1, col2 = st.columns(2)
    
    # Classification label
    with col1:
        if is_spam:
            st.markdown("""
                <div class="prediction spam">
                    <h3>📵 SPAM</h3>
                    <p>This message was classified as spam</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div class="prediction ham">
                    <h3>✅ NOT SPAM</h3>
                    <p>This message was classified as legitimate</p>
                </div>
            """, unsafe_allow_html=True)
    
    # Probability gauge
    with col2:
        st.markdown("<h3>Spam Probability</h3>", unsafe_allow_html=True)
        
        # Create a progress bar
        progress_color = "rgba(239, 68, 68, 0.8)" if probability > 0.5 else "rgba(34, 197, 94, 0.8)"
        st.markdown(f"""
            <div class="probability-container">
                <div class="probability-bar" style="width: {probability * 100}%; background-color: {progress_color}"></div>
            </div>
            <p class="probability-text">{probability:.2%}</p>
        """, unsafe_allow_html=True)
    
    # Feature explanation
    st.markdown("<h3>Why this classification?</h3>", unsafe_allow_html=True)
    
    # Get top features that contributed to this classification
    preprocessed_text = preprocess_text(message)
    top_spam_features, top_ham_features = get_top_features(st.session_state.model, st.session_state.vectorizer)
    
    # Find matching features in the message
    spam_matches = [word for word in preprocessed_text if word in top_spam_features]
    ham_matches = [word for word in preprocessed_text if word in top_ham_features]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<p><strong>Spam indicators found:</strong></p>", unsafe_allow_html=True)
        if spam_matches:
            st.markdown("<div class='feature-container spam-features'>", unsafe_allow_html=True)
            for word in spam_matches[:5]:  # Show top 5 matching spam words
                st.markdown(f"<span class='feature-tag spam'>{word}</span>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.markdown("<p class='subtle-text'>No strong spam indicators found.</p>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<p><strong>Legitimate indicators found:</strong></p>", unsafe_allow_html=True)
        if ham_matches:
            st.markdown("<div class='feature-container ham-features'>", unsafe_allow_html=True)
            for word in ham_matches[:5]:  # Show top 5 matching ham words
                st.markdown(f"<span class='feature-tag ham'>{word}</span>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.markdown("<p class='subtle-text'>No strong legitimate indicators found.</p>", unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

def render_example_section(df):
    """Render example messages section"""
    st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
    st.markdown("<h2>Example Messages</h2>", unsafe_allow_html=True)
    
    # Create tabs for spam and ham examples
    tab1, tab2 = st.tabs(["Spam Examples", "Ham Examples"])
    
    # Get sample messages
    spam_samples = df[df['label'] == 'spam'].sample(min(5, len(df[df['label'] == 'spam'])))
    ham_samples = df[df['label'] == 'ham'].sample(min(5, len(df[df['label'] == 'ham'])))
    
    # Spam examples tab
    with tab1:
        for _, row in spam_samples.iterrows():
            message = row['message']
            st.markdown(f"""
                <div class='example-message spam-example'>
                    <p>{message[:100]}{'...' if len(message) > 100 else ''}</p>
                    <button class='use-example-btn' onclick="
                        document.querySelector('[data-testid="stTextArea"] textarea').value = `{message.replace('`', '\\`').replace("'", "\\'")}`;
                        document.querySelector('[data-testid="stTextArea"] textarea').dispatchEvent(new Event('input', { bubbles: true }));
                    ">Use this example</button>
                </div>
            """, unsafe_allow_html=True)
    
    # Ham examples tab
    with tab2:
        for _, row in ham_samples.iterrows():
            message = row['message']
            st.markdown(f"""
                <div class='example-message ham-example'>
                    <p>{message[:100]}{'...' if len(message) > 100 else ''}</p>
                    <button class='use-example-btn' onclick="
                        document.querySelector('[data-testid="stTextArea"] textarea').value = `{message.replace('`', '\\`').replace("'", "\\'")}`;
                        document.querySelector('[data-testid="stTextArea"] textarea').dispatchEvent(new Event('input', { bubbles: true }));
                    ">Use this example</button>
                </div>
            """, unsafe_allow_html=True)
    
    # Add dataset statistics
    st.markdown("<h3>Dataset Statistics</h3>", unsafe_allow_html=True)
    
    # Count plot for spam vs ham distribution
    fig = plt.figure(figsize=(8, 4))
    sns.countplot(x='label', data=df, palette=["#10B981", "#EF4444"])
    plt.title('Distribution of Spam and Ham Messages')
    plt.xlabel('Message Type')
    plt.ylabel('Count')
    st.pyplot(fig)
    
    # Message length distribution
    df['message_length'] = df['message'].apply(len)
    
    fig = px.histogram(
        df, 
        x='message_length', 
        color='label',
        color_discrete_map={'spam': '#EF4444', 'ham': '#10B981'},
        barmode='overlay',
        opacity=0.7,
        labels={'message_length': 'Message Length (characters)', 'count': 'Number of Messages'},
        title='Message Length Distribution'
    )
    
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#333333'),
        margin=dict(l=40, r=40, t=40, b=40),
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

def render_about_section():
    """Render about section with model performance"""
    st.markdown("<div class='glass-panel about-panel'>", unsafe_allow_html=True)
    st.markdown("<h2>About the Model</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Get model performance metrics
        accuracy, precision, recall, f1 = get_model_performance()
        
        # Create a metrics display
        st.markdown("<h3>Model Performance</h3>", unsafe_allow_html=True)
        
        metrics_data = {
            "Accuracy": f"{accuracy:.2%}",
            "Precision": f"{precision:.2%}",
            "Recall": f"{recall:.2%}",
            "F1 Score": f"{f1:.2%}"
        }
        
        for metric, value in metrics_data.items():
            st.markdown(f"""
                <div class="metric-container">
                    <span class="metric-label">{metric}</span>
                    <span class="metric-value">{value}</span>
                </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("<h3>How it Works</h3>", unsafe_allow_html=True)
        st.markdown("""
            <p>This SMS spam detector uses machine learning to identify unwanted messages:</p>
            <ol>
                <li>Text preprocessing (removing stopwords, stemming)</li>
                <li>Feature extraction using TF-IDF vectorization</li>
                <li>Classification with a trained model</li>
                <li>Probability scoring to determine spam likelihood</li>
            </ol>
            <p>The model is trained on a dataset of labeled SMS messages, allowing it to learn patterns that distinguish spam from legitimate messages.</p>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)