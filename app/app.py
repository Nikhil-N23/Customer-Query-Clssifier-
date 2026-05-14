import streamlit as st  # type: ignore
import os
import sys

# Add src directory to path to import predict function
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_dir = os.path.join(base_dir, 'src')
sys.path.append(src_dir)

try:
    from predict import predict_category  # type: ignore
except ImportError:
    st.error("Could not import prediction module. Please make sure the structure is correct.")

def main():
    st.set_page_config(page_title="Customer Query Classifier", page_icon="🤖")
    
    st.title("🤖 Customer Query Classifier")
    st.write("""
    This application classifies customer queries into one of four categories:
    * **Billing**: Issues with payments, invoices, refunds, etc.
    * **Technical**: Bugs, errors, login issues, etc.
    * **Sales**: Pricing, purchases, discounts, etc.
    * **General**: Business hours, locations, policies, etc.
    """)
    
    # Input text box
    user_query = st.text_area("Enter your customer query below:", height=100)
    
    # Predict button
    if st.button("Classify Query", type="primary"):
        if user_query.strip() == "":
            st.warning("Please enter a query first!")
        else:
            with st.spinner("Classifying..."):
                try:
                    category = predict_category(user_query)
                    
                    st.success("Classification Complete!")
                    st.markdown(f"### Predicted Category: **{category}**")
                    
                    # Optional: Add some fun icons based on category
                    if category == "Billing":
                        st.info("💳 Routing to Billing Department")
                    elif category == "Technical":
                        st.info("🛠️ Routing to Technical Support")
                    elif category == "Sales":
                        st.info("🛒 Routing to Sales Team")
                    else:
                        st.info("🏢 Routing to General Customer Service")
                        
                except Exception as e:
                    st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
