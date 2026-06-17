from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title
title = doc.add_heading('Rice Yield Prediction & Optimization Platform', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Introduction
doc.add_heading('1. Project Overview', level=1)
doc.add_paragraph(
    "The Rice Yield Prediction Platform is an end-to-end "
    "Machine Learning solution wrapped in a highly interactive web dashboard. "
    "The primary objective is to empower agricultural stakeholders (farmers, agronomists, "
    "and analysts) to forecast rice harvest output accurately based on crop, weather, "
    "and post-harvest parameters. It serves not only as a predictive tool but as "
    "a prescriptive 'What-If' simulator to optimize farming operations."
)

# Machine Learning Architecture
doc.add_heading('2. Machine Learning Architecture', level=1)
doc.add_paragraph("The core of the prediction engine is powered by a Random Forest Regressor algorithm.")

doc.add_heading('2.1 Algorithm Choice: Random Forest', level=2)
doc.add_paragraph(
    "A Random Forest model was selected due to its robustness against overfitting, "
    "ability to handle non-linear relationships in agricultural data, and inherent capability "
    "to provide feature importance. The model aggregates the predictions of 100 decision trees "
    "to output the final rice yield forecast."
)

doc.add_heading('2.2 Input Variables (Features)', level=2)
p_vars = doc.add_paragraph()
p_vars.add_run("The model is trained on 12 distinct parameters:\n").bold = True
features = [
    "Crop Parameters: Paddy Input (kg), Variety, Seedrate (kg), Crop Duration (days)",
    "Weather Parameters: Min Temp, Max Temp, Relative Humidity",
    "Post-Harvest & Processing: Irrigation Type, Harvest Method, Moisture, Broken Rice %, Milling Recovery %"
]
for f in features:
    doc.add_paragraph(f, style='List Bullet')

doc.add_heading('2.3 Target Variable', level=2)
doc.add_paragraph("The target predicted by the model is the total rice_output_kg.")

# Explainable AI
doc.add_heading('3. Explainable AI (Feature Importance)', level=1)
doc.add_paragraph(
    "Machine learning models are often considered 'black boxes.' To overcome this, "
    "the system incorporates Explainable AI computing by extracting the continuous Feature Importance "
    "weights directly from the Random Forest model. This allows users to definitively see which variables "
    "(such as Paddy Input or Milling Recovery) exert the most significant mathematical influence over their yield."
)

# Streamlit Dashboard Capabilities
doc.add_heading('4. Dashboard Interface & Analytics', level=1)
doc.add_paragraph(
    "The front-end user interface is deployed using Streamlit and features a custom 'Agri-Green' "
    "dark mode aesthetic. The dashboard operates entirely in real-time, recalculating values "
    "dynamically without page reloads."
)

doc.add_heading('4.1 Live Key Performance Indicators (KPIs)', level=2)
doc.add_paragraph(
    "Main screen KPI cards display the real-time predicted output alongside calculated operational deltas. "
    "For instance, it automatically computes whether a user's simulated parameters will result in "
    "a yield above or below the historical dataset average."
)

doc.add_heading('4.2 The What-If Simulation Optimizer', level=2)
doc.add_paragraph(
    "As a prescriptive tool, the Platform allows users to choose a single variable (e.g., Seedrate) "
    "and simulates 40 different scenarios simultaneously. The resulting plot renders an optimization "
    "curve, highlighting exactly where the user's current setup lies and demonstrating the path to maximum yield."
)

doc.add_heading('4.3 Advanced Visualizations', level=2)
vis_points = [
    "Interactive Scatter Plots: Enabling micro-level data inspection with hover tooltips.",
    "Parallel Coordinates: A macro-level plot observing high-yielding pathways across multiple variables concurrently.",
    "Correlation Heatmaps: Mathematical relationships mapped dynamically to color intensities.",
    "Box Plots: Observing distribution variances between categorical methods (e.g. Irrigation Type)."
]
for p in vis_points:
    doc.add_paragraph(p, style='List Bullet')

# Conclusion
doc.add_heading('5. Conclusion', level=1)
doc.add_paragraph(
    "By intelligently blending a hyper-accurate Random Forest architecture with a reactive, "
    "highly visual Streamlit UX, the Rice Yield Prediction Platform bridges the gap between "
    "complex data science modeling and actionable agricultural insights."
)

doc.save('Rice_Prediction_Project_Documentation.docx')
print("Document Generated successfully!")
