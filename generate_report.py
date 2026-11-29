import json

def create_html():
    with open('public/assets/report/images_base64.json', 'r') as f:
        images = json.load(f)

    knit_logo = images['knit_logo']
    fig_11_1 = images['figure_11_1']
    fig_11_2 = images['figure_11_2']
    fig_b_1 = images['figure_b_1']

    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Mini Project Report - Student Placement Predictor - Sumit Sharma (24288)</title>
  <style>
    /* Academic Report Typography & Layout */
    @page {{
      size: A4 portrait;
      margin: 20mm;
    }}
    
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: 'Times New Roman', Times, serif;
      font-size: 12pt;
      line-height: 1.6;
      color: #000;
      background-color: #f1f5f9;
      padding: 20px 0;
    }}

    /* Screen toolbar */
    .toolbar {{
      position: sticky;
      top: 0;
      z-index: 9999;
      background: #1e293b;
      color: #fff;
      padding: 12px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
      margin-bottom: 24px;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      font-size: 14px;
    }}

    .toolbar-title {{
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .toolbar-actions {{
      display: flex;
      gap: 12px;
      align-items: center;
    }}

    .btn {{
      padding: 8px 16px;
      border-radius: 6px;
      font-size: 13px;
      font-weight: 500;
      cursor: pointer;
      border: none;
      transition: all 0.2s;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      text-decoration: none;
    }}

    .btn-primary {{
      background: #3b82f6;
      color: white;
    }}
    .btn-primary:hover {{
      background: #2563eb;
    }}

    .btn-secondary {{
      background: #334155;
      color: white;
    }}
    .btn-secondary:hover {{
      background: #475569;
    }}

    .btn-success {{
      background: #10b981;
      color: white;
    }}
    .btn-success:hover {{
      background: #059669;
    }}

    /* Page container simulating physical A4 paper */
    .page-container {{
      max-width: 210mm;
      margin: 0 auto;
    }}

    .page {{
      background: white;
      width: 210mm;
      min-height: 297mm;
      padding: 25mm 25mm 20mm 25mm;
      margin: 0 auto 24px auto;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
      position: relative;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      page-break-after: always;
      break-after: page;
    }}

    .page-content {{
      flex: 1;
    }}

    .page-footer {{
      text-align: center;
      font-size: 11pt;
      margin-top: 20px;
      padding-top: 10px;
    }}

    /* Typography styles */
    h1, h2, h3, h4 {{
      font-family: 'Times New Roman', Times, serif;
      color: #000;
      font-weight: bold;
    }}

    .text-center {{
      text-align: center;
    }}

    .bold {{
      font-weight: bold;
    }}

    .underline {{
      text-decoration: underline;
    }}

    p {{
      margin-bottom: 14pt;
      text-align: justify;
    }}

    ul {{
      margin-left: 28px;
      margin-bottom: 14pt;
    }}

    li {{
      margin-bottom: 8pt;
    }}

    /* Exact table styling from original PDF */
    table.report-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 16pt 0;
      font-size: 10.5pt;
    }}

    table.report-table th {{
      background-color: #E68A3B;
      color: white;
      font-weight: bold;
      padding: 8px 10px;
      text-align: left;
      border: 1px solid #d97724;
    }}

    table.report-table td {{
      padding: 8px 10px;
      border: 1px solid #e2e8f0;
      vertical-align: top;
    }}

    table.report-table tr:nth-child(even) {{
      background-color: #fafafa;
    }}

    .table-caption {{
      font-weight: bold;
      text-align: center;
      margin-bottom: 8pt;
      font-size: 11pt;
    }}

    .fig-caption {{
      font-style: italic;
      text-align: center;
      margin-top: 8pt;
      margin-bottom: 14pt;
      font-size: 11pt;
    }}

    .figure-box {{
      text-align: center;
      margin: 16pt 0;
    }}

    .figure-box img {{
      max-width: 100%;
      height: auto;
      border: 1px solid #cbd5e1;
      border-radius: 4px;
    }}

    pre.code-block {{
      background-color: #f8fafc;
      border: 1px solid #e2e8f0;
      padding: 12px 16px;
      font-family: 'Courier New', Courier, monospace;
      font-size: 10.5pt;
      margin: 14pt 0;
      line-height: 1.5;
    }}

    /* Print styles */
    @media print {{
      body {{
        background: none;
        padding: 0;
      }}
      .toolbar {{
        display: none !important;
      }}
      .page {{
        box-shadow: none;
        margin: 0;
        width: 100%;
        min-height: 100vh;
        padding: 0;
        page-break-after: always;
        break-after: page;
      }}
    }}
  </style>
</head>
<body>

  <!-- Floating screen toolbar -->
  <div class="toolbar">
    <div class="toolbar-title">
      <span>📄 Mini Project Report: Student Placement Predictor</span>
      <span style="opacity: 0.6;">|</span>
      <span style="font-weight: normal;">Sumit Sharma (24288) · CSE 5th Sem</span>
    </div>
    <div class="toolbar-actions">
      <button class="btn btn-primary" onclick="window.print()">
        🖨️ Print / Save as PDF
      </button>
      <button class="btn btn-success" onclick="copyEntireCode()">
        📋 Copy HTML Code
      </button>
      <button class="btn btn-secondary" onclick="downloadHtmlFile()">
        💾 Download .html
      </button>
    </div>
  </div>

  <div class="page-container">

    <!-- ==================== PAGE 1: TITLE PAGE ==================== -->
    <div class="page" id="page-1">
      <div class="page-content" style="text-align: center; display: flex; flex-direction: column; justify-content: space-around; height: 100%; padding: 20px 0;">
        <div>
          <h2 style="font-size: 16pt; margin-bottom: 8px; font-weight: normal;">A</h2>
          <h1 style="font-size: 18pt; margin-bottom: 12px;">Mini Project Report</h1>
          <h2 style="font-size: 14pt; font-weight: normal; margin-bottom: 12px;">ON</h2>
          <h1 style="font-size: 19pt; letter-spacing: 0.5px; margin-bottom: 24px;">STUDENT PLACEMENT PREDICTOR</h1>
        </div>

        <div>
          <h3 style="font-size: 13pt; font-weight: normal; margin-bottom: 8px;">BY</h3>
          <h2 style="font-size: 15pt; margin-bottom: 24px;">SUMIT SHARMA (ROLL NO. 24288)</h2>
          <h3 style="font-size: 13pt; font-weight: normal; margin-bottom: 10px;">SUBMITTED TO</h3>
          <h2 style="font-size: 15pt; margin-bottom: 6px;">PROF. ALKA SINGH</h2>
          <h2 style="font-size: 15pt; margin-bottom: 28px;">PROF. PRABUJEET KAUR</h2>
        </div>

        <div>
          <h2 style="font-size: 16pt; text-decoration: underline; margin-bottom: 10px;">BACHELOR OF TECHNOLOGY</h2>
          <h3 style="font-size: 13pt; font-weight: normal; margin-bottom: 10px;">IN</h3>
          <h2 style="font-size: 16pt; text-decoration: underline; margin-bottom: 24px;">COMPUTER SCIENCE &amp; ENGINEERING</h2>
        </div>

        <div style="margin: 15px 0;">
          <img src="{knit_logo}" alt="Kamla Nehru Institute of Technology Logo" style="width: 130px; height: 130px; object-fit: contain; margin: 0 auto; display: block;" />
        </div>

        <div style="line-height: 1.5;">
          <p style="text-align: center; margin-bottom: 4px; font-size: 12pt;">DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING</p>
          <h2 style="font-size: 16pt; margin-bottom: 4px;">KAMLA NEHRU INSTITUTE OF TECHNOLOGY</h2>
          <p style="text-align: center; margin-bottom: 4px; font-size: 13pt; font-weight: bold;">SULTANPUR (U.P)- 228118</p>
          <p style="text-align: center; margin-bottom: 8px; font-size: 11pt;">(An Autonomous state Government Institute)</p>
          <p style="text-align: center; margin-bottom: 4px; font-size: 11pt;">AFFILIATED TO</p>
          <h3 style="font-size: 13pt; margin-bottom: 4px;">DR A.P.J. ABDUL KALAM TECHNICAL UNIVERSITY</h3>
          <p style="text-align: center; margin-bottom: 0; font-size: 13pt; font-weight: bold;">LUCKNOW (U.P) INDIA</p>
        </div>
      </div>
      <div class="page-footer">Page 1</div>
    </div>

    <!-- ==================== PAGE 2: CERTIFICATE ==================== -->
    <div class="page" id="page-2">
      <div class="page-content" style="padding-top: 40px;">
        <h1 class="text-center underline" style="font-size: 18pt; margin-bottom: 50px;">CERTIFICATE</h1>
        
        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 30px;">
          This is to certify that the mini-project report entitled <strong>“Student Placement Predictor”</strong> is submitted by <strong>Sumit Sharma (Roll Number 24288)</strong>, student of B.Tech. Computer Science &amp; Engineering, 5th Semester, Kamla Nehru Institute of Technology, Sultanpur, during the academic session 2026–27.
        </p>

        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 30px;">
          The project presents an educational machine-learning demonstration that uses a synthetic dataset and a Logistic Regression classification pipeline to estimate a placement outcome from selected student profile attributes.
        </p>

        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 120px;">
          The report is submitted for academic evaluation. The guide name and signatures are to be completed by the institute.
        </p>

        <div style="display: flex; justify-content: space-between; padding: 0 20px;">
          <div style="text-align: center;">
            <div style="width: 240px; border-top: 1px solid #000; margin-bottom: 10px;"></div>
            <p style="font-size: 12pt; font-weight: bold; text-align: center;">PROF. PRABUJEET KAUR</p>
          </div>
          <div style="text-align: center;">
            <div style="width: 240px; border-top: 1px solid #000; margin-bottom: 10px;"></div>
            <p style="font-size: 12pt; font-weight: bold; text-align: center;">PROF. ALKA SINGH</p>
          </div>
        </div>
      </div>
      <div class="page-footer">Page 2</div>
    </div>

    <!-- ==================== PAGE 3: DECLARATION ==================== -->
    <div class="page" id="page-3">
      <div class="page-content" style="padding-top: 40px;">
        <h1 class="text-center underline" style="font-size: 18pt; margin-bottom: 50px;">DECLARATION</h1>

        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 30px;">
          I, <strong>Sumit Sharma, Roll Number 24288</strong>, student of B.Tech. Computer Science &amp; Engineering, 5th Semester, hereby declare that the mini-project report entitled <strong>“Student Placement Predictor”</strong> is prepared for academic purposes during the session 2026–27.
        </p>

        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 80px;">
          The project is an educational demonstration. The data used is synthetic and does not represent real students or actual placement outcomes. The model outputs are illustrative estimates and are not intended for hiring, admissions, financial, or other consequential decisions.
        </p>

        <div style="margin-top: 60px; font-size: 13pt; line-height: 2.2;">
          <p style="text-align: left;">Student Signature: ___________________</p>
          <p style="text-align: left;">Date: ______________________________</p>
        </div>
      </div>
      <div class="page-footer">Page 3</div>
    </div>

    <!-- ==================== PAGE 4: ACKNOWLEDGEMENT ==================== -->
    <div class="page" id="page-4">
      <div class="page-content" style="padding-top: 40px;">
        <h1 class="text-center underline" style="font-size: 18pt; margin-bottom: 50px;">ACKNOWLEDGEMENT</h1>

        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 24px;">
          I express my sincere gratitude to the faculty members of the Department of Computer Science &amp; Engineering, Kamla Nehru Institute of Technology, Sultanpur, for their academic support and guidance during the development of this mini-project.
        </p>

        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 24px;">
          I am thankfully to my project guides, <strong>Prof. Prabujeet Kaur</strong> and <strong>Prof. Alka Singh</strong>, for their guidance, encouragement, and suggestions during the preparation of this work.
        </p>

        <p style="font-size: 13pt; line-height: 1.8; margin-bottom: 24px;">
          I also acknowledge the open-source Python ecosystem, particularly Streamlit, NumPy, Pandas, Scikit-learn, Joblib, and Pytest, which provided the tools used to build, train, evaluate, and test the application.
        </p>

        <p style="font-size: 13pt; line-height: 1.8;">
          Finally, I thank everyone who supported me in completing this project and preparing its documentation.
        </p>
      </div>
      <div class="page-footer">Page 4</div>
    </div>

    <!-- ==================== PAGE 5: ABSTRACT ==================== -->
    <div class="page" id="page-5">
      <div class="page-content" style="padding-top: 40px;">
        <h1 class="text-center underline" style="font-size: 18pt; margin-bottom: 40px;">ABSTRACT</h1>

        <p style="font-size: 12.5pt; line-height: 1.7; margin-bottom: 20px;">
          <strong>Student Placement Predictor</strong> is a small end-to-end machine-learning project that demonstrates how student profile attributes can be processed by a binary classifier to produce a placement outcome estimate. The application is implemented in Python and uses Streamlit to provide an interactive web interface.
        </p>

        <p style="font-size: 12.5pt; line-height: 1.7; margin-bottom: 20px;">
          The model pipeline uses StandardScaler for feature scaling followed by Logistic Regression. Seven input features are considered: CGPA, internships, projects, coding score, communication score, aptitude score, and backlogs. The included dataset contains 800 synthetic records. Training and evaluation are performed using a stratified 80:20 train/test split. The model is evaluated using accuracy, ROC-AUC, and a classification report.
        </p>

        <p style="font-size: 12.5pt; line-height: 1.7; margin-bottom: 28px;">
          In the reported run, the model achieved an accuracy of 69.375% and a ROC-AUC of approximately 0.7682. The interface allows users to enter profile values, view a predicted class and probability, and inspect model metrics. Automated tests verify reproducible data generation, training artifact creation, metric bounds, and missing-feature validation. The project is strictly educational: the synthetic data is not validated against real placement outcomes.
        </p>

        <p style="font-size: 12.5pt; line-height: 1.7;">
          <strong>Keywords: Machine Learning, Logistic Regression, Classification, Streamlit, Synthetic Data, Student Placement.</strong>
        </p>
      </div>
      <div class="page-footer">Page 5</div>
    </div>

    <!-- ==================== PAGE 6: TABLE OF CONTENTS ==================== -->
    <div class="page" id="page-6">
      <div class="page-content" style="padding-top: 40px;">
        <h1 class="text-center underline" style="font-size: 18pt; margin-bottom: 35px;">TABLE OF CONTENTS</h1>

        <div style="font-size: 12.5pt; line-height: 2.1;">
          <div style="display: flex; justify-content: space-between;">
            <span>1. Introduction</span>
            <span>.................................................................................... 8</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>2. Problem Statement</span>
            <span>.................................................................................... 8</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>3. Objectives</span>
            <span>.................................................................................... 8</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>4. Scope and Limitations</span>
            <span>.................................................................................... 9</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>5. Literature / Background Review</span>
            <span>.................................................................................... 9</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>6. Requirements and Technology Stack</span>
            <span>.................................................................................... 10</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>7. Dataset and Features</span>
            <span>.................................................................................... 11</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>8. Methodology and Algorithms</span>
            <span>.................................................................................... 12</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>9. System Architecture and Workflow</span>
            <span>.................................................................................... 13</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>10. Implementation</span>
            <span>.................................................................................... 14</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>11. User Interface and Screenshots</span>
            <span>.................................................................................... 15</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>12. Results and Evaluation</span>
            <span>.................................................................................... 16</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>13. Testing and Validation</span>
            <span>.................................................................................... 17</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>14. Conclusion</span>
            <span>.................................................................................... 18</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>15. Future Scope</span>
            <span>.................................................................................... 18</span>
          </div>
          <div style="display: flex; justify-content: space-between;">
            <span>16. References</span>
            <span>.................................................................................... 19</span>
          </div>
          <div style="display: flex; justify-content: space-between; margin-top: 8px;">
            <span>Appendix A — Commands to Run the Project</span>
            <span>.................................................................................... 20</span>
          </div>
        </div>
      </div>
      <div class="page-footer">Page 6</div>
    </div>

    <!-- ==================== PAGE 7: LIST OF TABLES & FIGURES ==================== -->
    <div class="page" id="page-7">
      <div class="page-content" style="padding-top: 40px;">
        <h2 class="text-center underline" style="font-size: 15pt; margin-bottom: 18px;">LIST OF TABLES</h2>

        <div style="font-size: 12pt; line-height: 1.9; margin-bottom: 24px;">
          <div>Table 6.1 — Software and system requirements</div>
          <div>Table 6.2 — Python dependencies and purpose</div>
          <div>Table 7.1 — Dataset features</div>
          <div>Table 7.2 — Dataset split</div>
          <div>Table 9.1 — System components</div>
          <div>Table 12.1 — Model evaluation metrics</div>
          <div>Table 12.2 — Classification report</div>
          <div>Table 13.1 — Individual test cases</div>
          <div>Table 13.2 — Test summary</div>
        </div>

        <h2 class="text-center underline" style="font-size: 15pt; margin-bottom: 18px;">LIST OF FIGURES</h2>

        <div style="font-size: 12pt; line-height: 1.9; margin-bottom: 24px;">
          <div>Figure 9.1 — System architecture and workflow</div>
          <div>Figure 11.1 — Main application dashboard</div>
          <div>Figure 11.2 — Sample placement prediction result</div>
          <div>Figure B.1 — Project directory structure screenshot</div>
        </div>

        <h2 class="text-center underline" style="font-size: 15pt; margin-bottom: 18px;">ABBREVIATIONS AND NOMENCLATURE</h2>

        <div style="font-size: 12pt; line-height: 1.9;">
          <div>AI — Artificial Intelligence</div>
          <div>ML — Machine Learning</div>
          <div>CGPA — Cumulative Grade Point Average</div>
          <div>ROC — Receiver Operating Characteristic</div>
          <div>AUC — Area Under the Curve</div>
          <div>UI — User Interface</div>
          <div>CSV — Comma-Separated Values</div>
        </div>
      </div>
      <div class="page-footer">Page 7</div>
    </div>

    <!-- ==================== PAGE 8: INTRODUCTION, PROBLEM, OBJECTIVES ==================== -->
    <div class="page" id="page-8">
      <div class="page-content" style="padding-top: 40px;">
        <h2 style="font-size: 14pt; margin-bottom: 14px;">1. INTRODUCTION</h2>
        <p>
          Machine learning provides methods for learning patterns from examples and using those patterns to estimate outcomes for new inputs. A classification model maps a set of input features to a discrete category. This mini-project applies a simple supervised-learning workflow to a student placement scenario.
        </p>
        <p>
          The Student Placement Predictor combines a Python model module with a Streamlit front end. Students can provide academic, practical, and assessment-related values and receive a predicted placement class together with a probability estimate. Model evaluation information is also displayed in the interface.
        </p>
        <p>
          The project focuses on the complete ML workflow: synthetic data creation, preprocessing, train/test separation, model training, evaluation, serialization, inference, user interface, and automated tests.
        </p>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 14px;">2. PROBLEM STATEMENT</h2>
        <p>
          Students often want to understand how a combination of academic performance, internships, projects, and assessment scores can be used within a predictive model. This project demonstrates the technical process of mapping these attributes to a binary target label using a supervised-learning classifier.
        </p>
        <p>
          The objective is not to build a validated placement decision system. The available records are synthetic and only support demonstration of the machine-learning workflow.
        </p>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 14px;">3. OBJECTIVES</h2>
        <ul>
          <li>Build a reproducible synthetic dataset for demonstration.</li>
          <li>Train a binary classification model using a Scikit-learn pipeline.</li>
          <li>Scale numerical features and fit Logistic Regression.</li>
          <li>Evaluate model performance using a stratified train/test split.</li>
          <li>Save the trained model and metrics for reuse.</li>
        </ul>
      </div>
      <div class="page-footer">Page 8</div>
    </div>

    <!-- ==================== PAGE 9: SCOPE & BACKGROUND REVIEW ==================== -->
    <div class="page" id="page-9">
      <div class="page-content" style="padding-top: 40px;">
        <ul>
          <li>Create an interactive Streamlit interface for entering student attributes.</li>
          <li>Validate required prediction inputs and automate basic tests.</li>
          <li>Communicate the synthetic-data limitation clearly.</li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 14px;">4. SCOPE AND LIMITATIONS</h2>
        
        <h3 style="font-size: 12.5pt; text-decoration: underline; margin-bottom: 8px;">Scope</h3>
        <ul>
          <li>Demonstrates a supervised classification workflow end-to-end.</li>
          <li>Runs locally through a Streamlit interface.</li>
          <li>Supports profile input, probability display, and model metric display.</li>
          <li>Includes model training and test scripts.</li>
        </ul>

        <h3 style="font-size: 12.5pt; text-decoration: underline; margin-top: 14px; margin-bottom: 8px;">Limitations</h3>
        <ul>
          <li>The data is synthetic and does not represent real placement outcomes.</li>
          <li>The reported performance is only measured on a held-out synthetic test split.</li>
          <li>The model is not validated for real-world hiring, admissions, or other high-stakes decisions.</li>
          <li>The current test suite checks three main cases; it is not an exhaustive quality or fairness evaluation.</li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 14px;">5. BACKGROUND REVIEW</h2>
        <p>
          Supervised learning uses labelled examples to estimate a mapping from input variables to target labels. Binary classification is used when the target has two categories. Logistic Regression is a common baseline classifier because it estimates class probabilities and provides a relatively interpretable linear decision boundary in transformed feature space.
        </p>
        <p>
          Feature scaling can be useful when input variables have different ranges. StandardScaler transforms each feature using its training-set mean and standard
        </p>
      </div>
      <div class="page-footer">Page 9</div>
    </div>

    <!-- ==================== PAGE 10: REQUIREMENTS AND TECH STACK ==================== -->
    <div class="page" id="page-10">
      <div class="page-content" style="padding-top: 40px;">
        <p>
          deviation. A pipeline helps ensure the scaler and classifier are fitted together and applied consistently during inference. Stratified train/test splitting preserves approximate class proportions between the subsets.
        </p>
        <p>
          This project uses these concepts as a learning exercise with synthetic data. No external literature claims or real placement statistics are used in this report.
        </p>

        <h2 style="font-size: 14pt; margin-top: 18px; margin-bottom: 12px;">6. REQUIREMENTS AND TECHNOLOGY STACK</h2>

        <div class="table-caption">Table 6.1 — Software and system requirements</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 40%;">Category</th>
              <th style="width: 60%;">Technology / Requirement</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Programming language</strong></td>
              <td>Python 3.10+ (tested environment shown: Python 3.12.10)</td>
            </tr>
            <tr>
              <td><strong>Web interface</strong></td>
              <td>Streamlit</td>
            </tr>
            <tr>
              <td><strong>Machine learning</strong></td>
              <td>Scikit-learn: StandardScaler and LogisticRegression</td>
            </tr>
            <tr>
              <td><strong>Data manipulation</strong></td>
              <td>Pandas and NumPy</td>
            </tr>
            <tr>
              <td><strong>Model persistence</strong></td>
              <td>Joblib</td>
            </tr>
            <tr>
              <td><strong>Testing</strong></td>
              <td>Pytest</td>
            </tr>
            <tr>
              <td><strong>Operating environment</strong></td>
              <td>Windows / PowerShell shown in test evidence</td>
            </tr>
            <tr>
              <td><strong>Dependency installation</strong></td>
              <td>pip and requirements.txt</td>
            </tr>
          </tbody>
        </table>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 6px;">Dependency list</h3>
        <div class="table-caption">Table 6.2 — Python dependencies and purpose</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 40%;">Package</th>
              <th style="width: 60%;">Purpose</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>joblib</strong></td>
              <td>Persist and reload trained model pipeline</td>
            </tr>
            <tr>
              <td><strong>numpy</strong></td>
              <td>Numerical operations and synthetic-data generation</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 10</div>
    </div>

    <!-- ==================== PAGE 11: DATASET AND FEATURES ==================== -->
    <div class="page" id="page-11">
      <div class="page-content" style="padding-top: 40px;">
        <table class="report-table" style="margin-top: 0;">
          <tbody>
            <tr>
              <td style="width: 40%;"><strong>pandas</strong></td>
              <td style="width: 60%;">Tabular data processing</td>
            </tr>
            <tr>
              <td><strong>scikit-learn</strong></td>
              <td>Preprocessing, model training and evaluation</td>
            </tr>
            <tr>
              <td><strong>streamlit</strong></td>
              <td>Interactive web UI</td>
            </tr>
            <tr>
              <td><strong>pytest</strong></td>
              <td>Automated tests</td>
            </tr>
          </tbody>
        </table>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 12px;">7. DATASET AND FEATURES</h2>
        <p>
          The demonstration dataset contains 800 records and is generated reproducibly by the project code when the dataset file is absent. Each row represents a synthetic student profile with input features and a binary placement label.
        </p>

        <div class="table-caption">Table 7.1 — Dataset features</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 40%;">Feature</th>
              <th style="width: 60%;">Description</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>cgpa</strong></td>
              <td>Grade point average</td>
            </tr>
            <tr>
              <td><strong>internships</strong></td>
              <td>Number of internships</td>
            </tr>
            <tr>
              <td><strong>projects</strong></td>
              <td>Number of projects</td>
            </tr>
            <tr>
              <td><strong>coding_score</strong></td>
              <td>Coding assessment score</td>
            </tr>
            <tr>
              <td><strong>communication_score</strong></td>
              <td>Communication assessment score</td>
            </tr>
            <tr>
              <td><strong>aptitude_score</strong></td>
              <td>Aptitude assessment score</td>
            </tr>
            <tr>
              <td><strong>backlogs</strong></td>
              <td>Number of backlogs</td>
            </tr>
            <tr>
              <td><strong>placed</strong></td>
              <td>Target class: 0 = not placed; 1 = placed</td>
            </tr>
          </tbody>
        </table>

        <p style="margin-top: 14pt;">
          The dataset is synthetic. The generated target label is based on a probabilistic formula using the selected profile features, then sampled as a binary outcome. This makes it suitable for demonstration and practice, but it does not represent observed hiring decisions.
        </p>
      </div>
      <div class="page-footer">Page 11</div>
    </div>

    <!-- ==================== PAGE 12: METHODOLOGY AND ALGORITHMS ==================== -->
    <div class="page" id="page-12">
      <div class="page-content" style="padding-top: 40px;">
        <h3 style="font-size: 13pt; margin-bottom: 6px;">Dataset split</h3>
        <div class="table-caption">Table 7.2 — Dataset split</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 35%;">Subset</th>
              <th style="width: 35%;">Records</th>
              <th style="width: 30%;">Share</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Training</strong></td>
              <td>640</td>
              <td>80%</td>
            </tr>
            <tr>
              <td><strong>Testing</strong></td>
              <td>160</td>
              <td>20%</td>
            </tr>
            <tr>
              <td><strong>Total</strong></td>
              <td>800</td>
              <td>100%</td>
            </tr>
          </tbody>
        </table>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 12px;">8. METHODOLOGY AND ALGORITHMS</h2>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">8.1 Data generation</h3>
        <p>
          The generator uses a fixed random seed to make the synthetic dataset reproducible. Features are drawn from distributions or discrete choices and bounded to plausible demonstration ranges. A score is computed from weighted feature contributions, converted through a sigmoid function to a probability, and a binary label is sampled.
        </p>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">8.2 Preprocessing — StandardScaler</h3>
        <p>
          StandardScaler standardizes each numeric feature using the mean and standard deviation learned from the training data. This transformation helps align feature scales before Logistic Regression.
        </p>
        <p style="font-family: 'Courier New', Courier, monospace; font-size: 12pt; text-align: center; margin: 12pt 0; font-weight: bold;">
          z = (x − µ) / σ
        </p>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">8.3 Logistic Regression</h3>
        <p>
          Logistic Regression is used as a binary classifier. It calculates a linear score from the standardized features and maps it to a probability with the sigmoid function:
        </p>
        <p style="font-family: 'Courier New', Courier, monospace; font-size: 12pt; text-align: center; margin: 12pt 0; font-weight: bold;">
          p = 1 / (1 + e^(−z)), where z = wᵀx + b
        </p>
      </div>
      <div class="page-footer">Page 12</div>
    </div>

    <!-- ==================== PAGE 13: EVALUATION & SYSTEM ARCHITECTURE ==================== -->
    <div class="page" id="page-13">
      <div class="page-content" style="padding-top: 40px;">
        <p>
          The class decision uses a threshold of 0.5: predicted class 1 when probability is at least 0.5, otherwise class 0. The pipeline is configured with max_iter=1000 and random_state=42.
        </p>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">8.4 Train/test evaluation</h3>
        <p>
          The data is split into training and testing subsets using an 80:20 ratio, a fixed random state, and stratification by the target label. The classifier is fitted on the training subset and evaluated on the held-out test subset.
        </p>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">8.5 Metrics</h3>
        <ul>
          <li><strong>Accuracy:</strong> fraction of correct predictions.</li>
          <li><strong>ROC-AUC:</strong> measures ranking discrimination between positive and negative labels.</li>
          <li><strong>Precision:</strong> proportion of predicted positives that are positive.</li>
          <li><strong>Recall:</strong> proportion of actual positives correctly detected.</li>
          <li><strong>F1-score:</strong> harmonic mean of precision and recall.</li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 12px;">9. SYSTEM ARCHITECTURE AND WORKFLOW</h2>
        <p>
          The project is organised into separate UI, ML, dataset, artifact, utility-script, and test areas. The Streamlit application imports training, model-loading, and prediction functions from the placement_predictor package.
        </p>

        <div class="table-caption">Table 9.1 — System components</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 40%;">Component</th>
              <th style="width: 60%;">Responsibility</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>app.py</strong></td>
              <td>Streamlit interface; input form; result display; model/metrics loading; training fallback</td>
            </tr>
            <tr>
              <td><strong>placement_predictor/model.py</strong></td>
              <td>Synthetic data generation, pipeline building, training/evaluation, model loading and prediction</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 13</div>
    </div>

    <!-- ==================== PAGE 14: WORKFLOW & IMPLEMENTATION ==================== -->
    <div class="page" id="page-14">
      <div class="page-content" style="padding-top: 40px;">
        <table class="report-table" style="margin-top: 0;">
          <tbody>
            <tr>
              <td style="width: 40%;"><strong>data/student_placement.csv</strong></td>
              <td style="width: 60%;">Dataset stored locally; generated if absent during training</td>
            </tr>
            <tr>
              <td><strong>artifacts/</strong></td>
              <td>Saved model file and metrics JSON</td>
            </tr>
            <tr>
              <td><strong>scripts/train_model.py</strong></td>
              <td>Standalone training entry point</td>
            </tr>
            <tr>
              <td><strong>tests/test_model.py</strong></td>
              <td>Automated tests</td>
            </tr>
            <tr>
              <td><strong>.streamlit/config.toml</strong></td>
              <td>Light/dark themes and UI defaults</td>
            </tr>
          </tbody>
        </table>

        <h3 style="font-size: 13pt; margin-top: 20px; margin-bottom: 10px;">Workflow</h3>
        <ol style="margin-left: 28px; line-height: 1.8; margin-bottom: 18pt;">
          <li>Student enters profile values in the Streamlit form.</li>
          <li>Application ensures the model artifact is available (training if missing).</li>
          <li>Input features are assembled in the required feature order.</li>
          <li>Pipeline standardizes features and produces class probabilities.</li>
          <li>The probability is converted to a class using the 0.5 threshold.</li>
          <li>UI displays class, probability and evaluation information.</li>
        </ol>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 12px;">10. IMPLEMENTATION</h2>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">10.1 Model module</h3>
        <p>
          The model module centralises feature names, target name, synthetic-data generation, pipeline construction, model training, metric calculation, persistence, model loading, and prediction. This separation avoids duplicating machine-learning logic in the UI.
        </p>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">10.2 Training script</h3>
        <p>
          scripts/train_model.py resolves the project root from its own file path, calls train_model() with dataset, model, and metrics paths, and prints accuracy, ROC-AUC, and record count as formatted JSON.
        </p>
      </div>
      <div class="page-footer">Page 14</div>
    </div>

    <!-- ==================== PAGE 15: STREAMLIT UI & FIGURE 11.1 ==================== -->
    <div class="page" id="page-15">
      <div class="page-content" style="padding-top: 40px;">
        <h3 style="font-size: 13pt; margin-bottom: 8px;">10.3 Streamlit application</h3>
        <p>
          app.py presents the student input controls and placement outlook panel. It displays the predicted category, placement probability and a progress-style indicator, and shows model evaluation cards. It includes a notice that predictions are educational estimates based on synthetic data.
        </p>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 8px;">10.4 Model artifact and metrics</h3>
        <p>
          Joblib is used to save the trained pipeline for reuse. The metrics JSON file stores the accuracy, ROC-AUC, classification report, number of rows, feature list and synthetic-data note.
        </p>

        <h2 style="font-size: 14pt; margin-top: 22px; margin-bottom: 12px;">11. USER INTERFACE AND SCREENSHOTS</h2>
        <p>
          The interface uses a dark visual theme with a dashboard-style layout. Student inputs are grouped into academic background and assessment scores. A placement outlook panel displays the prediction when submitted. Evaluation cards provide a compact model summary.
        </p>

        <div class="figure-box" style="margin: 20px 0;">
          <img src="{fig_11_1}" alt="Main Application Dashboard Screenshot" style="width: 100%; border: 1px solid #334155;" />
          <div class="fig-caption">Figure 11.1 — Main application dashboard</div>
        </div>

        <p>
          The dashboard screenshot demonstrates the profile input controls, prediction area, model information and metrics.
        </p>
      </div>
      <div class="page-footer">Page 15</div>
    </div>

    <!-- ==================== PAGE 16: FIGURE 11.2 & RESULTS ==================== -->
    <div class="page" id="page-16">
      <div class="page-content" style="padding-top: 30px;">
        <div class="figure-box" style="margin-top: 10px; margin-bottom: 16px;">
          <img src="{fig_11_2}" alt="Sample placement prediction result" style="width: 100%; border: 1px solid #334155;" />
          <div class="fig-caption">Figure 11.2 — Sample placement prediction result</div>
        </div>

        <p>
          For the sample profile shown in the output screenshot, the entered values are CGPA 7.20, one internship, two projects, coding score 65, communication score 68, aptitude score 62 and zero backlogs. The displayed estimate is 67% and the application indicates a likely placed outcome. This is an illustrative model output, not a real placement probability.
        </p>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 12px;">12. RESULTS AND EVALUATION</h2>
        <p>
          The reported evaluation was produced from 800 synthetic records, with 640 records used for training and 160 for testing.
        </p>

        <div class="table-caption">Table 12.1 — Model evaluation metrics</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 50%;">Metric</th>
              <th style="width: 50%;">Observed value</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Accuracy</strong></td>
              <td>0.69375 (69.375%)</td>
            </tr>
            <tr>
              <td><strong>ROC-AUC</strong></td>
              <td>0.7681735 (~0.7682)</td>
            </tr>
            <tr>
              <td><strong>Test records</strong></td>
              <td>160</td>
            </tr>
            <tr>
              <td><strong>Dataset records</strong></td>
              <td>800</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 16</div>
    </div>

    <!-- ==================== PAGE 17: CLASSIFICATION REPORT & TESTING ==================== -->
    <div class="page" id="page-17">
      <div class="page-content" style="padding-top: 40px;">
        <h3 style="font-size: 13pt; margin-bottom: 6px;">Classification report</h3>
        <div class="table-caption">Table 12.2 — Classification report</div>
        <table class="report-table">
          <thead>
            <tr>
              <th>Class</th>
              <th>Precision</th>
              <th>Recall</th>
              <th>F1-score</th>
              <th>Support</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Not placed (0)</strong></td>
              <td>0.6364</td>
              <td>0.4590</td>
              <td>0.5333</td>
              <td>61</td>
            </tr>
            <tr>
              <td><strong>Placed (1)</strong></td>
              <td>0.7155</td>
              <td>0.8384</td>
              <td>0.7721</td>
              <td>99</td>
            </tr>
            <tr>
              <td><strong>Macro average</strong></td>
              <td>0.6759</td>
              <td>0.6487</td>
              <td>0.6527</td>
              <td>160</td>
            </tr>
            <tr>
              <td><strong>Weighted average</strong></td>
              <td>0.6853</td>
              <td>0.6938</td>
              <td>0.6811</td>
              <td>160</td>
            </tr>
          </tbody>
        </table>

        <h3 style="font-size: 13pt; margin-top: 16px; margin-bottom: 8px;">Discussion</h3>
        <p>
          The model's recall for the placed class is higher than its recall for the not-placed class. On this synthetic test split, the model identifies a larger proportion of placed examples but misses more examples in the not-placed class. The metrics describe performance on generated data only and should not be interpreted as real-world placement accuracy.
        </p>
        <p>
          ROC-AUC of approximately 0.7682 indicates a moderate ranking separation within this synthetic evaluation. Further validation on representative, consented, real data would be required before making any claims about real outcomes—and such high-stakes use is outside this project's intended scope.
        </p>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 12px;">13. TESTING AND VALIDATION</h2>
        <p>
          Automated testing is performed with pytest. The test suite contains three tests, all of which passed in the provided terminal run.
        </p>

        <div class="table-caption">Table 13.1 — Individual test cases</div>
      </div>
      <div class="page-footer">Page 17</div>
    </div>

    <!-- ==================== PAGE 18: TEST CASES & SUMMARY ==================== -->
    <div class="page" id="page-18">
      <div class="page-content" style="padding-top: 40px;">
        <table class="report-table" style="margin-top: 0;">
          <thead>
            <tr>
              <th style="width: 45%;">Test</th>
              <th style="width: 15%;">Result</th>
              <th style="width: 40%;">Purpose</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Test generated dataset is reproducible And has both classes</strong></td>
              <td><span style="color: #15803d; font-weight: bold;">PASSED</span></td>
              <td>Checks reproducibility, expected columns, and labels 0 and 1</td>
            </tr>
            <tr>
              <td><strong>Test training and prediction Round trip</strong></td>
              <td><span style="color: #15803d; font-weight: bold;">PASSED</span></td>
              <td>Checks training and that dataset, model, and metrics files exist; metrics are in valid range</td>
            </tr>
            <tr>
              <td><strong>Test prediction rejects missing Features</strong></td>
              <td><span style="color: #15803d; font-weight: bold;">PASSED</span></td>
              <td>Verifies missing inputs raise ValueError</td>
            </tr>
          </tbody>
        </table>

        <p style="margin-top: 14pt;">
          Actual execution evidence: 3 passed in 27.75 seconds. Environment reported Windows (win32), Python 3.12.10, pytest 8.4.2.
        </p>
        <p>
          Note: the test named training_and_prediction_round_trip checks training and artifact creation; it does not perform a successful model reload and valid-input prediction round trip.
        </p>

        <h3 style="font-size: 13pt; margin-top: 24px; margin-bottom: 8px;">Test summary</h3>
        <div class="table-caption">Table 13.2 — Test summary</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 25%;">Total tests</th>
              <th style="width: 25%;">Passed</th>
              <th style="width: 25%;">Failed</th>
              <th style="width: 25%;">Status</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>3</td>
              <td>3</td>
              <td>0</td>
              <td><strong style="color: #15803d;">Successful</strong></td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 18</div>
    </div>

    <!-- ==================== PAGE 19: CONCLUSION & FUTURE SCOPE ==================== -->
    <div class="page" id="page-19">
      <div class="page-content" style="padding-top: 40px;">
        <h2 style="font-size: 14pt; margin-bottom: 14px;">14. CONCLUSION</h2>
        <p>
          The Student Placement Predictor mini-project successfully demonstrates a complete introductory machine-learning application. It includes reproducible synthetic data generation, preprocessing with StandardScaler, binary classification using Logistic Regression, stratified evaluation, model persistence, a Streamlit interface, and automated testing.
        </p>
        <p>
          The application trains and produces a placement estimate for user-provided profiles. The reported synthetic-data evaluation achieved 69.375% accuracy and approximately 0.7682 ROC-AUC, and all three automated tests passed. The project provides practical experience with the development lifecycle of a small ML application.
        </p>
        <p>
          The results are educational only. Because the data is synthetic, the model is not validated for actual placement outcomes and must not be used for consequential decisions.
        </p>

        <h2 style="font-size: 14pt; margin-top: 28px; margin-bottom: 14px;">15. FUTURE SCOPE</h2>
        <ul>
          <li>Replace synthetic data with ethically sourced, anonymised and consented data, with institutional approval and appropriate safeguards.</li>
          <li>Compare Logistic Regression with alternative classifiers using consistent evaluation procedures.</li>
          <li>Add more rigorous validation, cross-validation and calibration analysis.</li>
          <li>Expand tests to cover valid prediction, model loading, edge cases, and UI behavior.</li>
          <li>Provide clearer feature explanations and uncertainty caveats.</li>
          <li>Improve the UI with responsive layouts and accessible interaction patterns.</li>
          <li>Document data provenance and evaluate limitations and potential bias before any real-world research use.</li>
        </ul>
      </div>
      <div class="page-footer">Page 19</div>
    </div>

    <!-- ==================== PAGE 20: REFERENCES & APPENDIX A, B ==================== -->
    <div class="page" id="page-20">
      <div class="page-content" style="padding-top: 40px;">
        <h2 style="font-size: 14pt; margin-bottom: 14px;">16. REFERENCES</h2>
        <ul>
          <li>Scikit-learn documentation — Logistic Regression, StandardScaler, Pipeline, model evaluation and train_test_split: <span style="font-family: monospace;">https://scikit-learn.org/stable/</span></li>
          <li>Streamlit documentation — Building Python data applications: <span style="font-family: monospace;">https://docs.streamlit.io/</span></li>
          <li>NumPy documentation: <span style="font-family: monospace;">https://numpy.org/doc/</span></li>
          <li>Pandas documentation: <span style="font-family: monospace;">https://pandas.pydata.org/docs/</span></li>
          <li>Joblib documentation: <span style="font-family: monospace;">https://joblib.readthedocs.io/</span></li>
          <li>Pytest documentation: <span style="font-family: monospace;">https://docs.pytest.org/</span></li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 10px;">APPENDIX A — COMMANDS TO RUN THE PROJECT</h2>
        <p>
          Run the following commands in PowerShell from the project directory. Use the virtual environment where possible.
        </p>

        <pre class="code-block">py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python -m scripts.train_model
python -m streamlit run .\\app.py
python -m pytest -v</pre>

        <p>
          If activation is blocked by the PowerShell execution policy, consult the local system policy or run commands using the virtual environment's Python executable directly.
        </p>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 10px;">APPENDIX B — PROJECT FILE ORGANISATION</h2>
        <p>
          The project follows a modular structure with application code, ML package, data, artifacts, training script, tests, configuration, and dependency file.
        </p>
      </div>
      <div class="page-footer">Page 20</div>
    </div>

    <!-- ==================== PAGE 21: FIGURE B.1 DIRECTORY STRUCTURE ==================== -->
    <div class="page" id="page-21">
      <div class="page-content" style="padding-top: 30px; text-align: center; display: flex; flex-direction: column; justify-content: center; align-items: center; min-height: 80%;">
        <div style="margin: 0 auto; text-align: center; max-width: 480px;">
          <img src="{fig_b_1}" alt="Project directory structure screenshot" style="width: 100%; border: 1px solid #1e293b; border-radius: 4px; box-shadow: 0 4px 6px rgba(0,0,0,0.15);" />
        </div>
      </div>
      <div class="page-footer">Page 21</div>
    </div>

    <!-- ==================== PAGE 22: FIGURE B.1 CAPTION & TEXT ==================== -->
    <div class="page" id="page-22">
      <div class="page-content" style="padding-top: 40px; text-align: center;">
        <div class="fig-caption" style="margin-bottom: 20px;">Figure B.1 — Project directory structure screenshot</div>
        <p style="text-align: center; font-size: 12pt; max-width: 600px; margin: 0 auto;">
          Folders such as .venv, __pycache__, and .pytest_cache are environment or cache folders and are not core source modules.
        </p>
      </div>
      <div class="page-footer">Page 22</div>
    </div>

  </div>

  <script>
    // Copy entire HTML code to clipboard
    function copyEntireCode() {{
      const html = document.documentElement.outerHTML;
      navigator.clipboard.writeText(html).then(() => {{
        alert('Report HTML code copied to clipboard! You can now paste it into VS Code.');
      }}).catch(err => {{
        console.error('Failed to copy: ', err);
      }});
    }}

    // Download standalone HTML file
    function downloadHtmlFile() {{
      const html = document.documentElement.outerHTML;
      const blob = new Blob([html], {{ type: 'text/html' }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'sumit_sharma_placement_predictor_report.html';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }}
  </script>
</body>
</html>
'''

    # Save to public directory
    with open('public/report.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

    with open('public/sumit_sharma_project_report.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

    with open('sumit_sharma_project_report.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

    print("Generated public/report.html, public/sumit_sharma_project_report.html, and root sumit_sharma_project_report.html successfully!")

if __name__ == '__main__':
    create_html()
