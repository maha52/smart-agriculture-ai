import streamlit as st
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

st.set_page_config(page_title="AgriSense - Sishya School", layout="centered")

# ---------------- HEADER ---------------- #

st.markdown("## 🌾 AgriSense – Smart Agriculture AI System")
st.markdown("### 🏫 Developed by Sishya School, Hosur")
st.markdown("---")

# ---------------- INPUT PARAMETERS ---------------- #

ph = st.number_input("Enter Soil pH value:", min_value=0.0, max_value=14.0, step=0.1)

soil_type = st.selectbox(
    "Select Soil Type:",
    ["Sandy", "Clay", "Loamy", "Black", "Red"]
)

moisture = st.number_input(
    "Enter Moisture Content (%)",
    min_value=0.0,
    max_value=100.0,
    step=0.1
)

percolation = st.number_input(
    "Enter Percolation Rate (%)",
    min_value=0.0,
    max_value=100.0,
    step=0.1
)

# ---------------- SOIL HEALTH SCORE CALCULATION ---------------- #

def calculate_score(ph, moisture, percolation):
    score = 0

    # pH contribution (40%)
    if 6.0 <= ph <= 7.5:
        score += 40
    elif 5.5 <= ph < 6.0 or 7.5 < ph <= 8.0:
        score += 25
    else:
        score += 10

    # Moisture contribution (30%)
    if 20 <= moisture <= 40:
        score += 30
    elif 10 <= moisture < 20 or 40 < moisture <= 60:
        score += 15
    else:
        score += 5

    # Percolation contribution (30%)
    if 30 <= percolation <= 60:
        score += 30
    elif 20 <= percolation < 30 or 60 < percolation <= 70:
        score += 15
    else:
        score += 5

    return score

# ---------------- ANALYZE BUTTON ---------------- #

if st.button("🔍 Analyze Soil"):

    score = calculate_score(ph, moisture, percolation)

    st.subheader("🌟 Soil Health Score")
    st.progress(score)

    # ---------------- SUMMARY ---------------- #

    st.subheader("🧪 Soil Summary")
    st.write(f"Soil Type: {soil_type}")
    st.write(f"Soil pH: {ph}")
    st.write(f"Moisture: {moisture}%")
    st.write(f"Percolation Rate: {percolation}%")

    # ---------------- VISUAL GRAPH ---------------- #

    fig, ax = plt.subplots()
    ax.bar(["pH (scaled)", "Moisture", "Percolation"],
           [ph * 7, moisture, percolation])
    ax.set_ylim(0, 100)
    ax.set_ylabel("Percentage Scale")
    st.pyplot(fig)

    st.markdown("---")
    st.subheader("🌱 Crop Recommendation")

    categories = {}
    confidence = "Moderate (60%)"

    # -------- SCORE BASED RECOMMENDATION -------- #

    if score >= 85:
        confidence = "Very High (95%)"
        st.success("🌟 Excellent Soil Conditions – All Major Crops Suitable")

        categories = {
            "🌾 Cereals": ["Rice", "Maize"],
            "🥬 Vegetables": ["Tomato", "Brinjal", "Okra", "Chilli"],
            "🥜 Pulses": ["Groundnut", "Black Gram", "Green Gram"],
            "🌸 Flowers": ["Jasmine", "Marigold", "Rose"],
            "🍌 Fruits": ["Banana", "Papaya", "Guava"]
        }

    elif 60 <= score < 85:
        confidence = "High (75%)"
        st.success("✅ Good Soil Conditions – Suitable Crops Recommended")

        categories = {
            "🌾 Cereals": ["Rice"],
            "🥬 Vegetables": ["Tomato", "Okra"],
            "🥜 Pulses": ["Groundnut", "Green Gram"],
            "🍌 Fruits": ["Banana"]
        }

    elif 40 <= score < 60:
        confidence = "Moderate (50%)"
        st.warning("⚠ Moderate Soil – Limited Crops Recommended")

        categories = {
            "🥜 Pulses": ["Green Gram"],
            "🌾 Millets": ["Millets"]
        }

    else:
        confidence = "Low (30%)"
        st.error("❌ Soil Conditions Poor – Treatment Required Before Cultivation")

    # Display Crops
    for category, crops in categories.items():
        st.subheader(category)
        for crop in crops:
            st.write("-", crop)

    st.subheader("🤖 AI Confidence Level")
    st.write(confidence)

    # ---------------- IMPROVEMENT SUGGESTIONS ---------------- #

    st.subheader("🧪 Soil Improvement Suggestions")

    if ph < 6.0:
        st.write("- Add Agricultural Lime to increase pH")
    elif ph > 7.5:
        st.write("- Apply Gypsum or Sulfur to reduce alkalinity")

    if moisture < 20:
        st.write("- Improve irrigation system")
    elif moisture > 40:
        st.write("- Improve drainage system")

    if percolation < 30:
        st.write("- Loosen soil and add organic compost")
    elif percolation > 60:
        st.write("- Add compost to improve water retention")

    # ---------------- PDF REPORT ---------------- #

    if st.button("📄 Download Soil Report"):

        filename = "Sishya_School_Soil_Report.pdf"
        doc = SimpleDocTemplate(filename)
        elements = []
        styles = getSampleStyleSheet()

        elements.append(Paragraph("AgriSense – Smart Agriculture AI System", styles['Title']))
        elements.append(Spacer(1, 0.2 * inch))
        elements.append(Paragraph("Developed by Sishya School, Hosur", styles['Normal']))
        elements.append(Spacer(1, 0.3 * inch))

        data = [
            ["Soil pH", str(ph)],
            ["Soil Type", soil_type],
            ["Moisture (%)", str(moisture)],
            ["Percolation (%)", str(percolation)],
            ["Health Score", str(score)],
            ["AI Confidence", confidence]
        ]

        table = Table(data)
        elements.append(table)

        doc.build(elements)

        with open(filename, "rb") as f:
            st.download_button("Click Here to Download Report", f, file_name=filename)

st.markdown("---")
st.markdown("© 2026 Sishya School, Hosur | Smart Agriculture AI Project")
