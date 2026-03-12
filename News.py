import streamlit as st

# Page title
st.title("📰 News Category Classification using NLP")
st.write("Enter a news sentence and the system will classify the category.")

# Categories and keywords
categories = {
    "Sports": ["cricket", "football", "match", "player", "tournament", "goal"],
    "Politics": ["government", "minister", "election", "president", "parliament", "policy"],
    "Technology": ["ai", "technology", "software", "computer", "iphone", "google", "robot"],
    "Business": ["market", "stock", "business", "company", "startup", "investment"],
    "Entertainment": ["movie", "film", "actor", "music", "award", "celebrity"]
}

# Function to classify news
def classify_news(text):
    text = text.lower()
    scores = {category:0 for category in categories}

    for category, keywords in categories.items():
        for word in keywords:
            if word in text:
                scores[category] += 1

    # Find highest score
    predicted_category = max(scores, key=scores.get)

    if scores[predicted_category] == 0:
        return "Unknown Category"

    return predicted_category


# User input
news_text = st.text_area("✍ Enter News Text")

if st.button("Predict Category"):

    if news_text.strip() == "":
        st.warning("Please enter news text")

    else:
        result = classify_news(news_text)
        st.success(f"Predicted Category: {result}")


st.write("---")
st.write("Categories: Sports | Politics | Technology | Business | Entertainment")
