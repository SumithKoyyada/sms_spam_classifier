import streamlit as st

def apply_custom_css():
    """Apply custom CSS for glass morphism effect and other styling"""
    st.markdown("""
    <style>
        /* Base styles and fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        :root {
            --primary-color: #3B82F6;
            --primary-light: rgba(59, 130, 246, 0.1);
            --accent-color: #8B5CF6;
            --text-color: #1F2937;
            --light-text: #6B7280;
            --background: #F9FAFB;
            --success-color: #10B981;
            --success-light: rgba(16, 185, 129, 0.1);
            --warning-color: #F59E0B;
            --error-color: #EF4444;
            --error-light: rgba(239, 68, 68, 0.1);
            --card-bg: rgba(255, 255, 255, 0.7);
            --card-border: rgba(255, 255, 255, 0.4);
            --card-shadow: rgba(0, 0, 0, 0.05);
        }
        
        /* Main container styles */
        .stApp {
            font-family: 'Inter', sans-serif;
            color: var(--text-color);
            background: linear-gradient(135deg, #EEF2FF, #F9FAFB);
        }
        
        /* Glass panel styling */
        .glass-panel {
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 8px 32px 0 var(--card-shadow);
            margin-bottom: 24px;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .glass-panel:hover {
            box-shadow: 0 10px 40px 0 rgba(0, 0, 0, 0.1);
            transform: translateY(-2px);
        }
        
        /* Header styling */
        .header-container {
            text-align: center;
            padding: 2rem 1rem;
            margin-bottom: 1.5rem;
        }
        
        .header-container h1 {
            color: var(--text-color);
            font-size: 3rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            background: linear-gradient(90deg, var(--primary-color), var(--accent-color));
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .subtitle {
            color: var(--light-text);
            font-size: 1.2rem;
            font-weight: 400;
            margin-bottom: 0;
        }
        
        .separator {
            height: 1px;
            background: linear-gradient(90deg, 
                rgba(59, 130, 246, 0), 
                rgba(59, 130, 246, 0.3), 
                rgba(59, 130, 246, 0));
            margin: 0 auto 2rem auto;
            width: 80%;
        }
        
        /* Typography */
        h2 {
            color: var(--text-color);
            font-size: 1.8rem;
            font-weight: 600;
            margin-bottom: 1.2rem;
            border-bottom: 1px solid rgba(107, 114, 128, 0.1);
            padding-bottom: 0.5rem;
        }
        
        h3 {
            color: var(--text-color);
            font-size: 1.4rem;
            font-weight: 500;
            margin-top: 1.5rem;
            margin-bottom: 1rem;
        }
        
        p {
            color: var(--light-text);
            font-size: 1rem;
            line-height: 1.5;
            margin-bottom: 1rem;
        }
        
        /* Form elements */
        [data-testid="stTextArea"] textarea {
            border-radius: 8px;
            border: 1px solid rgba(107, 114, 128, 0.2);
            padding: 0.75rem;
            font-family: 'Inter', sans-serif;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }
        
        [data-testid="stTextArea"] textarea:focus {
            border-color: var(--primary-color);
            box-shadow: 0 0 0 2px var(--primary-light);
        }
        
        /* Button styling */
        [data-testid="baseButton-primary"] {
            background-color: var(--primary-color);
            color: white;
            border-radius: 8px;
            font-weight: 500;
            transition: all 0.2s ease;
            box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
            border: none;
            padding: 0.75rem 1.5rem;
        }
        
        [data-testid="baseButton-primary"]:hover {
            background-color: #2563EB;
            box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4);
            transform: translateY(-1px);
        }
        
        /* Results panel */
        .result-panel {
            margin-top: 1.5rem;
            border: 1px solid rgba(59, 130, 246, 0.2);
        }
        
        .message-box {
            background-color: rgba(249, 250, 251, 0.5);
            border: 1px solid rgba(107, 114, 128, 0.1);
            padding: 1rem;
            border-radius: 8px;
            font-family: 'Inter', sans-serif;
            font-size: 0.9rem;
            margin-bottom: 1.5rem;
            max-height: 100px;
            overflow-y: auto;
        }
        
        /* Prediction display */
        .prediction {
            padding: 1rem;
            border-radius: 8px;
            text-align: center;
        }
        
        .prediction h3 {
            margin-top: 0;
            margin-bottom: 0.5rem;
            font-weight: 600;
        }
        
        .prediction p {
            margin-bottom: 0;
        }
        
        .prediction.spam {
            background-color: var(--error-light);
            border: 1px solid rgba(239, 68, 68, 0.3);
        }
        
        .prediction.spam h3 {
            color: var(--error-color);
        }
        
        .prediction.ham {
            background-color: var(--success-light);
            border: 1px solid rgba(16, 185, 129, 0.3);
        }
        
        .prediction.ham h3 {
            color: var(--success-color);
        }
        
        /* Probability bar */
        .probability-container {
            height: 12px;
            background-color: rgba(107, 114, 128, 0.1);
            border-radius: 6px;
            overflow: hidden;
            margin-bottom: 0.5rem;
        }
        
        .probability-bar {
            height: 100%;
            transition: width 0.5s ease-out;
        }
        
        .probability-text {
            text-align: center;
            font-weight: 600;
            font-size: 1.2rem;
            margin-top: 0.5rem;
        }
        
        /* Feature tags */
        .feature-container {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 1rem;
        }
        
        .feature-tag {
            padding: 0.25rem 0.75rem;
            border-radius: 16px;
            font-size: 0.8rem;
            font-weight: 500;
        }
        
        .feature-tag.spam {
            background-color: var(--error-light);
            color: var(--error-color);
            border: 1px solid rgba(239, 68, 68, 0.3);
        }
        
        .feature-tag.ham {
            background-color: var(--success-light);
            color: var(--success-color);
            border: 1px solid rgba(16, 185, 129, 0.3);
        }
        
        .subtle-text {
            color: var(--light-text);
            font-style: italic;
            font-size: 0.9rem;
        }
        
        /* Example messages */
        .example-message {
            background-color: rgba(249, 250, 251, a0.7);
            border: 1px solid rgba(107, 114, 128, 0.1);
            border-radius: 8px;
            padding: 0.75rem;
            margin-bottom: 0.75rem;
            font-size: 0.9rem;
            position: relative;
            transition: all 0.2s ease;
        }
        
        .example-message:hover {
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
            transform: translateY(-1px);
        }
        
        .spam-example {
            border-left: 4px solid var(--error-color);
        }
        
        .ham-example {
            border-left: 4px solid var(--success-color);
        }
        
        .use-example-btn {
            position: absolute;
            bottom: 0.5rem;
            right: 0.5rem;
            background-color: rgba(59, 130, 246, 0.1);
            color: var(--primary-color);
            border: none;
            border-radius: 4px;
            padding: 0.25rem 0.5rem;
            font-size: 0.8rem;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        
        .use-example-btn:hover {
            background-color: var(--primary-color);
            color: white;
        }
        
        /* Metrics styling */
        .metric-container {
            display: flex;
            justify-content: space-between;
            padding: 0.75rem;
            background-color: rgba(249, 250, 251, 0.5);
            border-radius: 8px;
            margin-bottom: 0.5rem;
            border: 1px solid rgba(107, 114, 128, 0.1);
        }
        
        .metric-label {
            font-weight: 500;
            color: var(--text-color);
        }
        
        .metric-value {
            font-weight: 600;
            color: var(--primary-color);
        }
        
        /* About panel */
        .about-panel {
            margin-top: 1.5rem;
        }
        
        /* Responsive styling */
        @media (max-width: 768px) {
            .header-container h1 {
                font-size: 2.5rem;
            }
            
            .subtitle {
                font-size: 1rem;
            }
            
            .glass-panel {
                padding: 1rem;
            }
            
            h2 {
                font-size: 1.5rem;
            }
            
            h3 {
                font-size: 1.2rem;
            }
        }
    </style>
    """, unsafe_allow_html=True)