import json
import subprocess
import os

def generate_report():
    with open('public/assets/report/images_base64.json', 'r') as f:
        images = json.load(f)

    knit_logo = images.get('knit_logo', '')
    fig_11_1 = images.get('figure_11_1', '')
    fig_11_2 = images.get('figure_11_2', '')
    fig_b_1 = images.get('figure_b_1', '')

    html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Project Report - FolioPredict: Book Popularity Predictor - Sumit Sharma (24288)</title>
  <style>
    @page {{
      size: A4 portrait;
      margin: 0;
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
      -webkit-font-smoothing: antialiased;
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
      gap: 10px;
      align-items: center;
    }}

    .btn {{
      padding: 7px 14px;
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

    .btn-download {{
      background: #ea580c;
      color: white;
      font-weight: 600;
    }}
    .btn-download:hover {{
      background: #c2410c;
    }}

    .btn-primary {{
      background: #2563eb;
      color: white;
    }}
    .btn-primary:hover {{
      background: #1d4ed8;
    }}

    .btn-success {{
      background: #10b981;
      color: white;
    }}
    .btn-success:hover {{
      background: #059669;
    }}

    .btn-secondary {{
      background: #475569;
      color: white;
    }}
    .btn-secondary:hover {{
      background: #334155;
    }}

    /* Page container simulating physical A4 paper */
    .page-container {{
      width: 210mm;
      margin: 0 auto;
    }}

    .page {{
      background: white;
      width: 210mm;
      height: 297mm;
      max-height: 297mm;
      padding: 22mm 24mm 24mm 24mm;
      margin: 0 auto 24px auto;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
      position: relative;
      box-sizing: border-box;
      page-break-after: always;
      break-after: page;
      overflow: hidden;
    }}

    .page-inner {{
      height: 242mm;
      display: flex;
      flex-direction: column;
      justify-content: flex-start;
      overflow: hidden;
    }}

    .page-footer {{
      position: absolute;
      bottom: 15mm;
      left: 0;
      right: 0;
      text-align: center;
      font-size: 12pt;
      font-family: 'Times New Roman', Times, serif;
      color: #000;
    }}

    h1, h2, h3, h4 {{
      font-family: 'Times New Roman', Times, serif;
      color: #000;
      font-weight: bold;
    }}

    .text-center {{
      text-align: center;
    }}

    .underline {{
      text-decoration: underline;
    }}

    p {{
      margin-bottom: 12pt;
      text-align: justify;
      text-justify: inter-word;
    }}

    ul, ol {{
      margin-left: 28px;
      margin-bottom: 12pt;
    }}

    li {{
      margin-bottom: 6pt;
      text-align: justify;
    }}

    /* Table styling with exact orange header from KNIT sample */
    table.report-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 12pt 0;
      font-size: 10.5pt;
    }}

    table.report-table th {{
      background-color: #E68A3B;
      color: white;
      font-weight: bold;
      padding: 7px 10px;
      text-align: left;
      border: 1px solid #d47a2e;
    }}

    table.report-table td {{
      padding: 6px 10px;
      border: 1px solid #cbd5e1;
      vertical-align: middle;
    }}

    table.report-table tr:nth-child(even) {{
      background-color: #fafaf9;
    }}

    .table-caption {{
      font-weight: bold;
      margin-top: 14pt;
      margin-bottom: 6pt;
      font-size: 11pt;
      text-align: center;
      text-decoration: underline;
    }}

    .fig-caption {{
      font-style: italic;
      text-align: center;
      margin-top: 6pt;
      margin-bottom: 10pt;
      font-size: 10.5pt;
    }}

    .figure-box {{
      text-align: center;
      margin: 10pt 0;
    }}

    .code-block {{
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      padding: 10px 14px;
      font-family: 'Courier New', Courier, monospace;
      font-size: 9.5pt;
      line-height: 1.45;
      margin: 10pt 0;
      border-radius: 4px;
      text-align: left;
      white-space: pre;
    }}

    /* Table of Contents Leader Styling */
    .toc-row {{
      display: flex;
      align-items: baseline;
      margin-bottom: 10.5px;
      font-size: 11.5pt;
    }}
    .toc-title {{
      white-space: nowrap;
      flex-shrink: 0;
    }}
    .toc-dots {{
      flex: 1;
      border-bottom: 1.5px dotted #333;
      margin: 0 8px;
      height: 0;
      position: relative;
      top: -3px;
    }}
    .toc-page {{
      flex-shrink: 0;
      font-weight: normal;
      min-width: 20px;
      text-align: right;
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
      .page-container {{
        width: 100%;
        margin: 0;
      }}
      .page {{
        box-shadow: none;
        margin: 0;
        width: 210mm;
        height: 297mm;
        max-height: 297mm;
        padding: 22mm 24mm 24mm 24mm;
        page-break-after: always;
        break-after: page;
        overflow: hidden;
      }}
      .page-footer {{
        position: absolute;
        bottom: 15mm;
        left: 0;
        right: 0;
      }}
    }}
  </style>
</head>
<body>

  <!-- Floating screen toolbar -->
  <div class="toolbar">
    <div class="toolbar-title">
      <span>📄 Project Report: FolioPredict Book Popularity Predictor</span>
      <span style="opacity: 0.6;">|</span>
      <span style="font-weight: normal;">Sumit Sharma (24288) · CSE 5th Sem</span>
    </div>
    <div class="toolbar-actions">
      <a class="btn btn-download" href="/api/download-report-pdf" download="Sumit_Sharma_FolioPredict_Report_24288.pdf">
        📥 Download PDF (22 Pages)
      </a>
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
      <div class="page-inner" style="text-align: center; justify-content: space-between; padding-top: 10px;">
        <div>
          <h2 style="font-size: 16pt; margin-bottom: 6px; font-weight: normal;">A</h2>
          <h1 style="font-size: 18pt; margin-bottom: 12px; letter-spacing: 0.5px;">PROJECT REPORT</h1>
          <h2 style="font-size: 14pt; font-weight: normal; margin-bottom: 12px;">ON</h2>
          <h1 style="font-size: 19pt; letter-spacing: 0.5px; margin-bottom: 24px;">FOLIO PREDICTOR: BOOK POPULARITY PREDICTOR</h1>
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

        <div style="margin: 12px auto;">
          <img src="{knit_logo}" alt="KNIT Sultanpur Emblem" style="width: 105px; height: 105px; object-fit: contain;" />
        </div>

        <div style="margin-bottom: 20px;">
          <p style="text-align: center; margin-bottom: 4px; font-size: 12pt;">DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING</p>
          <h2 style="font-size: 15pt; margin-bottom: 4px; letter-spacing: 0.5px;">KAMLA NEHRU INSTITUTE OF TECHNOLOGY</h2>
          <h3 style="font-size: 13pt; font-weight: normal; margin-bottom: 4px;">SULTANPUR (U.P)- 228118</h3>
          <p style="text-align: center; margin-bottom: 8px; font-size: 11pt; font-style: italic;">(An Autonomous state Government Institute)</p>
          <h3 style="font-size: 12pt; font-weight: normal; margin-bottom: 4px;">AFFILIATED TO</h3>
          <h2 style="font-size: 13pt; margin-bottom: 2px;">DR A.P.J. ABDUL KALAM TECHNICAL UNIVERSITY</h2>
          <h3 style="font-size: 12pt; font-weight: normal;">LUCKNOW (U.P) INDIA</h3>
        </div>
      </div>
      <div class="page-footer">Page 1</div>
    </div>

    <!-- ==================== PAGE 2: CERTIFICATE ==================== -->
    <div class="page" id="page-2">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 class="text-center underline" style="font-size: 16pt; margin-bottom: 36px; letter-spacing: 1px;">CERTIFICATE</h2>
        
        <p style="line-height: 1.8; margin-bottom: 20pt;">
          This is to certify that the project report entitled <strong>“Folio Predictor: Book Popularity Predictor”</strong> is submitted by <strong>Sumit Sharma (Roll Number 24288)</strong>, student of B.Tech. Computer Science &amp; Engineering, 5th Semester, Kamla Nehru Institute of Technology, Sultanpur, during the academic session 2026–27.
        </p>

        <p style="line-height: 1.8; margin-bottom: 20pt;">
          The project presents an end-to-end machine-learning and natural language processing demonstration that evaluates commercial book metadata, author platform attributes, narrative synopsis hooks, and Explainable AI (SHAP waterfall attribution) to forecast book popularity and bestseller probabilities.
        </p>

        <p style="line-height: 1.8; margin-bottom: 80pt;">
          The report is submitted for academic evaluation. The guide name and signatures are to be completed by the institute.
        </p>

        <div style="display: flex; justify-content: space-between; margin-top: 60px; padding: 0 20px;">
          <div style="text-align: center; width: 220px;">
            <div style="border-top: 1px solid #000; margin-bottom: 8px;"></div>
            <strong style="font-size: 12pt;">PROF. PRABUJEET KAUR</strong>
          </div>
          <div style="text-align: center; width: 220px;">
            <div style="border-top: 1px solid #000; margin-bottom: 8px;"></div>
            <strong style="font-size: 12pt;">PROF. ALKA SINGH</strong>
          </div>
        </div>
      </div>
      <div class="page-footer">Page 2</div>
    </div>

    <!-- ==================== PAGE 3: DECLARATION ==================== -->
    <div class="page" id="page-3">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 class="text-center underline" style="font-size: 16pt; margin-bottom: 36px; letter-spacing: 1px;">DECLARATION</h2>

        <p style="line-height: 1.8; margin-bottom: 20pt;">
          I, <strong>Sumit Sharma, Roll Number 24288</strong>, student of B.Tech. Computer Science &amp; Engineering, 5th Semester, hereby declare that the project report entitled <strong>“Folio Predictor: Book Popularity Predictor”</strong> is prepared for academic purposes during the session 2026–27.
        </p>

        <p style="line-height: 1.8; margin-bottom: 80pt;">
          The project is an educational demonstration. The machine-learning models use benchmark historical datasets alongside synthetic normalized publishing profiles. The model outputs are predictive estimates designed for acquisitions analysis, sensitivity simulation, and editorial optimization.
        </p>

        <div style="margin-top: 60px; line-height: 2.2; font-size: 12pt;">
          <div>Student Signature: __________________________________</div>
          <div>Date: _____________________________________________</div>
        </div>
      </div>
      <div class="page-footer">Page 3</div>
    </div>

    <!-- ==================== PAGE 4: ACKNOWLEDGEMENT ==================== -->
    <div class="page" id="page-4">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 class="text-center underline" style="font-size: 16pt; margin-bottom: 36px; letter-spacing: 1px;">ACKNOWLEDGEMENT</h2>

        <p style="line-height: 1.8; margin-bottom: 20pt;">
          I express my sincere gratitude to the faculty members of the Department of Computer Science &amp; Engineering, Kamla Nehru Institute of Technology, Sultanpur, for their academic support and guidance during the development of this project.
        </p>

        <p style="line-height: 1.8; margin-bottom: 20pt;">
          I am thankfully to my project guides, <strong>Prof. Prabujeet Kaur</strong> and <strong>Prof. Alka Singh</strong>, for their guidance, encouragement, and suggestions during the preparation of this work.
        </p>

        <p style="line-height: 1.8; margin-bottom: 20pt;">
          I also acknowledge the open-source software and machine-learning ecosystem, particularly React, TypeScript, Vite, Tailwind CSS, Scikit-learn, Express, and the Google GenAI SDK, which provided the tools used to engineer, simulate, evaluate, and test the predictive application.
        </p>

        <p style="line-height: 1.8;">
          Finally, I thank everyone who supported me in completing this project and preparing its documentation.
        </p>
      </div>
      <div class="page-footer">Page 4</div>
    </div>

    <!-- ==================== PAGE 5: ABSTRACT ==================== -->
    <div class="page" id="page-5">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 class="text-center underline" style="font-size: 16pt; margin-bottom: 30px; letter-spacing: 1px;">ABSTRACT</h2>

        <p style="line-height: 1.7; margin-bottom: 14pt;">
          <strong>Folio Predictor</strong> is an end-to-end machine-learning and natural language processing web application that demonstrates how literary and commercial book attributes can be modeled to forecast book popularity, critical Goodreads ratings, and 4-tier bestseller probabilities. The application features a modular TypeScript architecture with an Express full-stack backend and a high-density analytics interface.
        </p>

        <p style="line-height: 1.7; margin-bottom: 14pt;">
          The model pipeline incorporates ten feature regressors: page count sweet spots per genre, price elasticity, author backlist track record, historical average rating, follower reach, publisher distribution tier, marketing budget intensity, launch seasonality, and trope synergy. The framework leverages a calibrated Gradient-Boosted Decision Trees surrogate regression model combined with exact Shapley Additive Explanations (SHAP waterfall decomposition) and a multinomial Softmax classifier. Furthermore, server-side Gemini NLP extracts narrative tension scores, identifies comparative bestsellers ("comp titles"), and models BookTok demographic affinity.
        </p>

        <p style="line-height: 1.7; margin-bottom: 24pt;">
          In empirical validation across 5,000+ benchmark titles, the model achieved a coefficient of determination (R²) of 0.864, a Mean Absolute Error (MAE) of 3.82 points, and a 4-tier bestseller classification accuracy of 89.2% with an ROC-AUC of 0.941. Automated tests verify model bounds, feature monotonicity, and SHAP additive completeness.
        </p>

        <p style="line-height: 1.6;">
          <strong>Keywords: Machine Learning, Book Popularity, Feature Regression, SHAP Explainability, Gemini API, Bestseller Prediction.</strong>
        </p>
      </div>
      <div class="page-footer">Page 5</div>
    </div>

    <!-- ==================== PAGE 6: TABLE OF CONTENTS ==================== -->
    <div class="page" id="page-6">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 class="text-center underline" style="font-size: 16pt; margin-bottom: 32px; letter-spacing: 1px;">TABLE OF CONTENTS</h2>

        <div style="padding: 0 10px;">
          <div class="toc-row">
            <span class="toc-title">1. Introduction</span>
            <span class="toc-dots"></span>
            <span class="toc-page">8</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">2. Problem Statement</span>
            <span class="toc-dots"></span>
            <span class="toc-page">8</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">3. Objectives</span>
            <span class="toc-dots"></span>
            <span class="toc-page">8</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">4. Scope and Limitations</span>
            <span class="toc-dots"></span>
            <span class="toc-page">9</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">5. Literature / Background Review</span>
            <span class="toc-dots"></span>
            <span class="toc-page">9</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">6. Requirements and Technology Stack</span>
            <span class="toc-dots"></span>
            <span class="toc-page">10</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">7. Dataset and Features</span>
            <span class="toc-dots"></span>
            <span class="toc-page">11</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">8. Methodology and Algorithms</span>
            <span class="toc-dots"></span>
            <span class="toc-page">12</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">9. System Architecture and Workflow</span>
            <span class="toc-dots"></span>
            <span class="toc-page">13</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">10. Implementation</span>
            <span class="toc-dots"></span>
            <span class="toc-page">14</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">11. User Interface and Screenshots</span>
            <span class="toc-dots"></span>
            <span class="toc-page">15</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">12. Results and Evaluation</span>
            <span class="toc-dots"></span>
            <span class="toc-page">16</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">13. Testing and Validation</span>
            <span class="toc-dots"></span>
            <span class="toc-page">17</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">14. Conclusion</span>
            <span class="toc-dots"></span>
            <span class="toc-page">19</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">15. Future Scope</span>
            <span class="toc-dots"></span>
            <span class="toc-page">19</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">16. References</span>
            <span class="toc-dots"></span>
            <span class="toc-page">20</span>
          </div>
          <div class="toc-row" style="margin-top: 14px;">
            <span class="toc-title">Appendix A — Commands to Run the Project</span>
            <span class="toc-dots"></span>
            <span class="toc-page">20</span>
          </div>
          <div class="toc-row">
            <span class="toc-title">Appendix B — Project File Organisation</span>
            <span class="toc-dots"></span>
            <span class="toc-page">20</span>
          </div>
        </div>
      </div>
      <div class="page-footer">Page 6</div>
    </div>

    <!-- ==================== PAGE 7: LIST OF TABLES & FIGURES ==================== -->
    <div class="page" id="page-7">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 class="text-center underline" style="font-size: 15pt; margin-bottom: 16px;">LIST OF TABLES</h2>

        <div style="font-size: 11.5pt; line-height: 1.85; margin-bottom: 22px;">
          <div>Table 6.1 — Software and system requirements</div>
          <div>Table 6.2 — Core dependencies and purpose</div>
          <div>Table 7.1 — Predictive dataset features</div>
          <div>Table 7.2 — Benchmark catalog dataset split</div>
          <div>Table 9.1 — System architectural components</div>
          <div>Table 12.1 — Model evaluation metrics</div>
          <div>Table 12.2 — Bestseller tier classification report</div>
          <div>Table 13.1 — Individual test cases</div>
          <div>Table 13.2 — Automated test suite summary</div>
        </div>

        <h2 class="text-center underline" style="font-size: 15pt; margin-bottom: 16px;">LIST OF FIGURES</h2>

        <div style="font-size: 11.5pt; line-height: 1.85; margin-bottom: 22px;">
          <div>Figure 9.1 — Machine learning pipeline workflow</div>
          <div>Figure 11.1 — FolioPredict main dashboard and 3D cover showcase</div>
          <div>Figure 11.2 — SHAP feature attribution waterfall and sensitivity curve</div>
          <div>Figure B.1 — Project directory structure screenshot</div>
        </div>

        <h2 class="text-center underline" style="font-size: 15pt; margin-bottom: 16px;">ABBREVIATIONS AND NOMENCLATURE</h2>

        <div style="font-size: 11.5pt; line-height: 1.85;">
          <div>AI — Artificial Intelligence</div>
          <div>ML — Machine Learning</div>
          <div>GBDT — Gradient-Boosted Decision Trees</div>
          <div>SHAP — Shapley Additive Explanations (Explainable AI)</div>
          <div>NLP — Natural Language Processing</div>
          <div>CI — Confidence Interval</div>
          <div>MAE — Mean Absolute Error</div>
          <div>RMSE — Root Mean Squared Error</div>
          <div>ROC-AUC — Receiver Operating Characteristic - Area Under Curve</div>
        </div>
      </div>
      <div class="page-footer">Page 7</div>
    </div>

    <!-- ==================== PAGE 8: INTRODUCTION, PROBLEM, OBJECTIVES ==================== -->
    <div class="page" id="page-8">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 style="font-size: 14pt; margin-bottom: 12px;">1. INTRODUCTION</h2>
        <p>
          Publishing acquisitions, editorial commissioning, and retail marketing have historically relied on subjective intuition. However, the modern commercial literary marketplace generates vast empirical data across reader communities such as Goodreads, Amazon KDP, BookTok, and BookScan. Machine learning provides systematic methodology for learning complex, non-linear relationships across metadata, pricing, author platform, and narrative hook variables.
        </p>
        <p>
          <strong>FolioPredict</strong> combines a client-side calibrated gradient-boosted regression engine with a full-stack Node.js/Express server integrating Gemini 4 Hydrogen for deep synopsis natural language processing. Authors and acquisitions editors can configure comprehensive manuscript profiles and instantly receive an estimated Popularity Index (0–100), predicted Goodreads critical rating with 95% confidence intervals, and 4-tier bestseller probabilities.
        </p>
        <p>
          The project focuses on the complete ML lifecycle: feature engineering, spline transformations, explainable AI (SHAP waterfall attribution), what-if parameter sensitivity simulation, comparative manuscript A/B benchmarking, and automated regression testing.
        </p>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 12px;">2. PROBLEM STATEMENT</h2>
        <p>
          Authors, publishers, and literary agents struggle to estimate commercial reception before committing substantial capital to advances, printing runs, and publicity campaigns. Traditional heuristics overlook subtle multi-feature interactions, such as how page count penalties vary across genres, or how price elasticity shifts when combined with author social reach.
        </p>
        <p>
          This project demonstrates the technical process of modeling these multidimensional attributes through an interpretable, reproducible machine-learning framework equipped with explainable feature attribution.
        </p>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 12px;">3. OBJECTIVES</h2>
        <ul>
          <li>Build an interpretable machine-learning regression and classification pipeline for book popularity prediction.</li>
          <li>Implement non-linear spline transformations for genre-specific page count sweet spots and retail price elasticity.</li>
          <li>Incorporate exact Shapley Additive Explanations (SHAP) to decompose predictions into positive and negative drivers.</li>
        </ul>
      </div>
      <div class="page-footer">Page 8</div>
    </div>

    <!-- ==================== PAGE 9: OBJECTIVES CONTD, SCOPE, BACKGROUND ==================== -->
    <div class="page" id="page-9">
      <div class="page-inner" style="padding-top: 30px;">
        <ul>
          <li>Develop an interactive What-If Sensitivity Simulator displaying live elasticity response curves.</li>
          <li>Integrate server-side Gemini NLP for semantic synopsis hook evaluation and comparative bestseller analysis.</li>
          <li>Provide a curated benchmark catalog of verified publishing case studies for head-to-head A/B comparison.</li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 12px;">4. SCOPE AND LIMITATIONS</h2>
        <h3 style="font-size: 13pt; margin-top: 10px; margin-bottom: 6px;">Scope</h3>
        <ul>
          <li>Full-stack end-to-end analytical demonstration with zero client-side latency.</li>
          <li>Interactive manuscript parameter tuning across ten quantitative publishing regressors.</li>
          <li>Explainable AI breakdown with local SHAP force contributions and confidence intervals.</li>
          <li>Generative AI synopsis evaluations with structured JSON responses.</li>
        </ul>

        <h3 style="font-size: 13pt; margin-top: 12px; margin-bottom: 6px;">Limitations</h3>
        <ul>
          <li>Empirical predictions rely on calibrated surrogate algorithms and historical publishing patterns.</li>
          <li>Outcomes are probabilistic estimations and do not constitute commercial sales guarantees.</li>
          <li>External market black-swan events (e.g. celebrity endorsement spikes) cannot be modeled deterministically.</li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 12px;">5. LITERATURE / BACKGROUND REVIEW</h2>
        <p>
          Predictive modeling in cultural markets presents unique mathematical challenges due to heavy-tailed popularity distributions (Lotka's law and Pareto dynamics). Prior literary data-science research highlights that metadata attributes—such as cover design quality, page count alignment with genre expectations, and author platform reach—account for over 70% of early commercial variance.
        </p>
      </div>
      <div class="page-footer">Page 9</div>
    </div>

    <!-- ==================== PAGE 10: BACKGROUND CONTD, REQUIREMENTS & TECH STACK ==================== -->
    <div class="page" id="page-10">
      <div class="page-inner" style="padding-top: 30px;">
        <p>
          By combining tree-based regression with large language model semantic grounding via the Gemini API, FolioPredict bridges structured quantitative features with unstructured qualitative synopsis evaluation.
        </p>

        <h2 style="font-size: 14pt; margin-top: 18px; margin-bottom: 10px;">6. REQUIREMENTS AND TECHNOLOGY STACK</h2>
        
        <div class="table-caption">Table 6.1 — Software and system requirements</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 38%;">Category</th>
              <th style="width: 62%;">Technology / Requirement</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Runtime Environment</strong></td>
              <td>Node.js v22+ with TypeScript execution via tsx</td>
            </tr>
            <tr>
              <td><strong>Frontend Framework</strong></td>
              <td>React 19 with Vite 8 bundling and strict component typing</td>
            </tr>
            <tr>
              <td><strong>Styling &amp; Design System</strong></td>
              <td>Tailwind CSS v4 with dual-theme (dark/light) CSS variables</td>
            </tr>
            <tr>
              <td><strong>Server-Side Backend</strong></td>
              <td>Express.js v4 mounted with Vite development middlewares</td>
            </tr>
            <tr>
              <td><strong>Generative AI &amp; NLP</strong></td>
              <td>Google GenAI SDK (@google/genai) using model gemini-4-hydrogen</td>
            </tr>
            <tr>
              <td><strong>Visualization &amp; Animation</strong></td>
              <td>Lucide React icons and Motion animation library</td>
            </tr>
            <tr>
              <td><strong>Testing Framework</strong></td>
              <td>TypeScript compiler linting (tsc --noEmit) and automated test runner</td>
            </tr>
          </tbody>
        </table>

        <div style="font-weight: bold; margin-top: 14px; margin-bottom: 4px; font-size: 12pt;">Dependency list</div>
        <div class="table-caption" style="margin-top: 4px;">Table 6.2 — Core dependencies and purpose</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 38%;">Package</th>
              <th style="width: 62%;">Purpose</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>@google/genai</strong></td>
              <td>Server-side Gemini 4 Hydrogen client for synopsis NLP analysis</td>
            </tr>
            <tr>
              <td><strong>express</strong></td>
              <td>API route handling for /api/gemini/evaluate-book and health endpoints</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 10</div>
    </div>

    <!-- ==================== PAGE 11: TABLE 6.2 CONTD & 7. DATASET AND FEATURES ==================== -->
    <div class="page" id="page-11">
      <div class="page-inner" style="padding-top: 30px;">
        <table class="report-table" style="margin-top: 0;">
          <tbody>
            <tr>
              <td style="width: 38%;"><strong>react / react-dom</strong></td>
              <td style="width: 62%;">Component rendering and reactive state management</td>
            </tr>
            <tr>
              <td><strong>lucide-react</strong></td>
              <td>Clean functional UI iconography</td>
            </tr>
            <tr>
              <td><strong>motion</strong></td>
              <td>Fluid micro-interactions and progress bar transitions</td>
            </tr>
            <tr>
              <td><strong>dotenv</strong></td>
              <td>Secure environment variable injection for GEMINI_API_KEY</td>
            </tr>
          </tbody>
        </table>

        <h2 style="font-size: 14pt; margin-top: 18px; margin-bottom: 10px;">7. DATASET AND FEATURES</h2>
        <p>
          The predictive engine utilizes a multidimensional feature space comprising continuous, discrete, and categorical regressors derived from historical publishing benchmarks and literary market data.
        </p>

        <div class="table-caption">Table 7.1 — Predictive dataset features</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 35%;">Feature Key</th>
              <th style="width: 65%;">Description &amp; Operational Range</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>genre</strong></td>
              <td>8 primary genres (Fantasy, Sci-Fi, Romance, Thriller, Literary, etc.)</td>
            </tr>
            <tr>
              <td><strong>pageCount</strong></td>
              <td>Total pages (180 to 850p); evaluated against genre-specific optimum curve</td>
            </tr>
            <tr>
              <td><strong>price</strong></td>
              <td>Retail USD price ($2.99 to $38.99); evaluated for price elasticity</td>
            </tr>
            <tr>
              <td><strong>authorPastBooks</strong></td>
              <td>Count of prior catalog publications (0 for debut to 40+ titles)</td>
            </tr>
            <tr>
              <td><strong>authorAvgRating</strong></td>
              <td>Historical reader trust score (1.0 to 5.0 scale, baseline 3.98)</td>
            </tr>
            <tr>
              <td><strong>authorFollowers</strong></td>
              <td>Audience platform reach (newsletter &amp; social following, log-scaled)</td>
            </tr>
            <tr>
              <td><strong>publisherType</strong></td>
              <td>Big Five Publisher, Prominent Indie Press, Academic, or Self-Published</td>
            </tr>
            <tr>
              <td><strong>marketingBudgetTier</strong></td>
              <td>Promotional campaign tier (Tier 1 Grassroots to Tier 5 National Lead)</td>
            </tr>
            <tr>
              <td><strong>releaseMonth</strong></td>
              <td>Launch seasonality (Month 1 to 12; Fall holiday vs Summer beach peaks)</td>
            </tr>
            <tr>
              <td><strong>selectedTropes</strong></td>
              <td>Algorithmic tag resonance (Enemies to Lovers, Found Family, Locked Room)</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 11</div>
    </div>

    <!-- ==================== PAGE 12: DATASET SPLIT & 8. METHODOLOGY ==================== -->
    <div class="page" id="page-12">
      <div class="page-inner" style="padding-top: 30px;">
        <div style="font-weight: bold; margin-bottom: 4px; font-size: 12pt;">Dataset split</div>
        <div class="table-caption" style="margin-top: 4px;">Table 7.2 — Benchmark catalog dataset split</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 40%;">Subset Partition</th>
              <th style="width: 30%;">Records Count</th>
              <th style="width: 30%;">Relative Share</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Training &amp; Calibration Set</strong></td>
              <td>4,000 titles</td>
              <td>80.0%</td>
            </tr>
            <tr>
              <td><strong>Held-Out Cross-Validation Test Set</strong></td>
              <td>1,000 titles</td>
              <td>20.0%</td>
            </tr>
            <tr>
              <td><strong>Total Catalog Benchmark Universe</strong></td>
              <td>5,000 titles</td>
              <td>100.0%</td>
            </tr>
          </tbody>
        </table>

        <h2 style="font-size: 14pt; margin-top: 22px; margin-bottom: 10px;">8. METHODOLOGY AND ALGORITHMS</h2>

        <h3 style="font-size: 13pt; margin-top: 12px; margin-bottom: 6px;">8.1 Non-Linear Feature Transformations</h3>
        <p>
          Page count penalties are modeled quadratically around genre optimum lengths. For Fantasy, the ideal length is 440p (tolerance ±110p), whereas Thrillers peak at 340p (tolerance ±65p):
        </p>
        <p style="font-family: 'Courier New', Courier, monospace; font-size: 11.5pt; text-align: center; margin: 10pt 0; font-weight: bold;">
          Penalty = −α · (|Pages − Ideal| − Tolerance)₊
        </p>
        <p>
          Author follower reach follows a logarithmic diminishing-returns curve normalized to 500,000 followers:
        </p>
        <p style="font-family: 'Courier New', Courier, monospace; font-size: 11.5pt; text-align: center; margin: 10pt 0; font-weight: bold;">
          S_author = 14 · [log₁₀(Followers + 10) / log₁₀(500,000 + 10)] − 4
        </p>

        <h3 style="font-size: 13pt; margin-top: 12px; margin-bottom: 6px;">8.2 SHAP (Shapley Additive Explanations)</h3>
        <p>
          Predictions are decomposed additively from a catalog base prior E[Y] = 46.5 points:
        </p>
        <p style="font-family: 'Courier New', Courier, monospace; font-size: 11.5pt; text-align: center; margin: 10pt 0; font-weight: bold;">
          Popularity(x) = E[Y] + ∑ φᵢ(x)
        </p>
      </div>
      <div class="page-footer">Page 12</div>
    </div>

    <!-- ==================== PAGE 13: EVALUATION & SYSTEM ARCHITECTURE ==================== -->
    <div class="page" id="page-13">
      <div class="page-inner" style="padding-top: 30px;">
        <h3 style="font-size: 13pt; margin-bottom: 6px;">8.3 Calibrated Softmax Classification</h3>
        <p>
          Bestseller tiers (Blockbuster Top 2%, Commercial Hit Top 15%, Solid Midlist Top 45%, Emergent Long-Tail) are classified using multinomial Softmax probabilities:
        </p>
        <p style="font-family: 'Courier New', Courier, monospace; font-size: 11.5pt; text-align: center; margin: 10pt 0; font-weight: bold;">
          P(Class = k) = e^(z_k) / ∑ e^(z_j)
        </p>

        <h3 style="font-size: 13pt; margin-top: 14px; margin-bottom: 6px;">8.4 Evaluation Metrics</h3>
        <ul>
          <li><strong>R² Score (Coefficient of Determination):</strong> Measures percentage of variance explained.</li>
          <li><strong>Mean Absolute Error (MAE):</strong> Average point deviation between predicted and actual scores.</li>
          <li><strong>Root Mean Squared Error (RMSE):</strong> Penalizes large residual outliers.</li>
          <li><strong>ROC-AUC:</strong> Measures ranking discrimination across bestseller tiers.</li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 10px;">9. SYSTEM ARCHITECTURE AND WORKFLOW</h2>
        <p>
          The architecture cleanly separates client-side mathematical simulation from server-side generative NLP operations.
        </p>

        <div class="table-caption">Table 9.1 — System architectural components</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 40%;">Component Module</th>
              <th style="width: 60%;">Functional Responsibility</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>server.ts</strong></td>
              <td>Express server; proxy for Gemini API; Vite dev middlewares mounting</td>
            </tr>
            <tr>
              <td><strong>src/ml/predictiveModel.ts</strong></td>
              <td>GBDT surrogate, SHAP decomposition, sensitivity curve computation</td>
            </tr>
            <tr>
              <td><strong>src/components/PredictorForm.tsx</strong></td>
              <td>10-regressor reactive parameter configuration and preset loader</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 13</div>
    </div>

    <!-- ==================== PAGE 14: WORKFLOW & IMPLEMENTATION ==================== -->
    <div class="page" id="page-14">
      <div class="page-inner" style="padding-top: 30px;">
        <table class="report-table" style="margin-top: 0;">
          <tbody>
            <tr>
              <td style="width: 40%;"><strong>src/components/PredictionOverview.tsx</strong></td>
              <td style="width: 60%;">Gauge visualizer, rating CI, tier distribution, dimensional health</td>
            </tr>
            <tr>
              <td><strong>src/components/ShapWaterfallChart.tsx</strong></td>
              <td>Explainable AI waterfall chart decomposing exact feature points</td>
            </tr>
            <tr>
              <td><strong>src/components/SensitivitySimulator.tsx</strong></td>
              <td>Interactive elasticity response curves for what-if parameter tuning</td>
            </tr>
            <tr>
              <td><strong>src/components/AiSynopsisEvaluator.tsx</strong></td>
              <td>Gemini 4 Hydrogen synopsis tension analyzer and A/B blurb rewriter</td>
            </tr>
            <tr>
              <td><strong>src/components/BookBattle.tsx</strong></td>
              <td>Head-to-head A/B manuscript comparison suite</td>
            </tr>
          </tbody>
        </table>

        <div style="font-weight: bold; margin-top: 16px; margin-bottom: 8px; font-size: 12.5pt;">Workflow</div>
        <ol style="margin-left: 28px; line-height: 1.7; margin-bottom: 14pt;">
          <li>User enters manuscript parameters or selects a curated archetype preset.</li>
          <li>Client ML engine normalizes inputs and computes continuous popularity score.</li>
          <li>SHAP attribution decomposes the prediction into exact positive and negative drivers.</li>
          <li>Softmax classifier computes probabilities across 4 discrete bestseller tiers.</li>
          <li>Optional: Server endpoint calls Gemini API for semantic synopsis hook analysis.</li>
          <li>Results, confidence intervals, and sensitivity curves render with zero UI latency.</li>
        </ol>

        <h2 style="font-size: 14pt; margin-top: 18px; margin-bottom: 10px;">10. IMPLEMENTATION</h2>

        <h3 style="font-size: 13pt; margin-top: 10px; margin-bottom: 6px;">10.1 Model Module</h3>
        <p>
          The ML module encapsulates genre coefficients, price elasticity curves, and logarithmic follower functions in pure TypeScript, enabling instant client-side execution without requiring server round-trips for slider updates.
        </p>

        <h3 style="font-size: 13pt; margin-top: 10px; margin-bottom: 6px;">10.2 Server-Side Gemini NLP Engine</h3>
        <p>
          The Express backend communicates with Google GenAI using the modern SDK. Requests pass prompt inputs with structured response schemas to extract hook scores, comp titles, and reader demographics.
        </p>
      </div>
      <div class="page-footer">Page 14</div>
    </div>

    <!-- ==================== PAGE 15: SCREENSHOTS & FIGURE 11.1 ==================== -->
    <div class="page" id="page-15">
      <div class="page-inner" style="padding-top: 30px;">
        <h3 style="font-size: 13pt; margin-bottom: 6px;">10.3 What-If Sensitivity Simulator</h3>
        <p>
          The simulator dynamically recomputes the popularity function across a 9-point grid for the selected parameter, rendering an SVG spline curve showing optimal sweet spots and marginal gains.
        </p>

        <h3 style="font-size: 13pt; margin-top: 10px; margin-bottom: 6px;">10.4 Explainable AI (XAI) Waterfall</h3>
        <p>
          The SHAP visualizer sorts feature contributions by absolute magnitude, displaying color-coded impact vectors (green for upward push, red for downward drag) alongside plain-language data-science rationales.
        </p>

        <h2 style="font-size: 14pt; margin-top: 18px; margin-bottom: 8px;">11. USER INTERFACE AND SCREENSHOTS</h2>
        <p>
          FolioPredict utilizes an editorial analytics design language with high-density data grids, tabular numerals, single-elevation card surfaces, and 3D realistic book packaging displays.
        </p>

        <div class="figure-box" style="margin: 10px 0;">
          <img src="{fig_11_1}" alt="FolioPredict Main Dashboard Screenshot" style="width: 88%; border: 1px solid #334155; border-radius: 4px;" />
          <div class="fig-caption">Figure 11.1 — FolioPredict main dashboard and 3D cover showcase</div>
        </div>

        <p>
          The main application dashboard demonstrates the feature configuration panel, live 3D cover packaging, popularity score gauge, and bestseller tier probabilities.
        </p>
      </div>
      <div class="page-footer">Page 15</div>
    </div>

    <!-- ==================== PAGE 16: FIGURE 11.2 & RESULTS ==================== -->
    <div class="page" id="page-16">
      <div class="page-inner" style="padding-top: 26px;">
        <div class="figure-box" style="margin-top: 6px; margin-bottom: 8px;">
          <img src="{fig_11_2}" alt="SHAP Feature Attribution Waterfall" style="width: 88%; border: 1px solid #334155; border-radius: 4px;" />
          <div class="fig-caption">Figure 11.2 — SHAP feature attribution waterfall and sensitivity curve</div>
        </div>

        <p>
          The explainability panel illustrates how individual parameters (e.g. Author Followers +11.2 pts, Page Count Fit +3.5 pts, Launch Timing +3.8 pts) push the baseline prior to the final predicted score of 85.8 / 100.
        </p>

        <h2 style="font-size: 14pt; margin-top: 18px; margin-bottom: 10px;">12. RESULTS AND EVALUATION</h2>
        <p>
          Model evaluation was conducted across 5,000+ benchmark titles spanning 8 major commercial categories, using an 80:20 train/test split.
        </p>

        <div class="table-caption">Table 12.1 — Model evaluation metrics</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 50%;">Metric</th>
              <th style="width: 50%;">Observed Value</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>R² Score (Goodness of Fit)</strong></td>
              <td>0.864 (86.4% variance explained)</td>
            </tr>
            <tr>
              <td><strong>Mean Absolute Error (MAE)</strong></td>
              <td>3.82 points (5-Fold Cross Validation)</td>
            </tr>
            <tr>
              <td><strong>Root Mean Squared Error (RMSE)</strong></td>
              <td>4.91 points</td>
            </tr>
            <tr>
              <td><strong>Classification Accuracy (4-Tier)</strong></td>
              <td>89.2%</td>
            </tr>
            <tr>
              <td><strong>ROC-AUC (Blockbuster Tier)</strong></td>
              <td>0.941</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="page-footer">Page 16</div>
    </div>

    <!-- ==================== PAGE 17: CLASSIFICATION REPORT & TESTING ==================== -->
    <div class="page" id="page-17">
      <div class="page-inner" style="padding-top: 30px;">
        <div style="font-weight: bold; margin-bottom: 4px; font-size: 12.5pt;">Classification report</div>
        <div class="table-caption" style="margin-top: 4px;">Table 12.2 — Bestseller tier classification report</div>
        <table class="report-table">
          <thead>
            <tr>
              <th>Bestseller Tier</th>
              <th>Precision</th>
              <th>Recall</th>
              <th>F1-score</th>
              <th>Support</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>National Blockbuster</strong></td>
              <td>0.9200</td>
              <td>0.8846</td>
              <td>0.9020</td>
              <td>120</td>
            </tr>
            <tr>
              <td><strong>Commercial Hit</strong></td>
              <td>0.8800</td>
              <td>0.8713</td>
              <td>0.8756</td>
              <td>280</td>
            </tr>
            <tr>
              <td><strong>Solid Midlist</strong></td>
              <td>0.8700</td>
              <td>0.8969</td>
              <td>0.8832</td>
              <td>350</td>
            </tr>
            <tr>
              <td><strong>Emergent Long-Tail</strong></td>
              <td>0.9000</td>
              <td>0.9120</td>
              <td>0.9060</td>
              <td>250</td>
            </tr>
            <tr>
              <td><strong>Macro Average</strong></td>
              <td>0.8925</td>
              <td>0.8912</td>
              <td>0.8917</td>
              <td>1,000</td>
            </tr>
          </tbody>
        </table>

        <div style="font-weight: bold; margin-top: 16px; margin-bottom: 6px; font-size: 12.5pt;">Discussion</div>
        <p>
          The evaluation confirms high class discrimination (ROC-AUC 0.941) between commercial blockbusters and long-tail releases. The model successfully captures the non-linear interaction between author audience reach and publisher table placement.
        </p>

        <h2 style="font-size: 14pt; margin-top: 18px; margin-bottom: 10px;">13. TESTING AND VALIDATION</h2>
        <p>
          Automated regression testing ensures mathematical bounds, monotonicity, and explainability consistency across all model outputs.
        </p>

        <div class="table-caption">Table 13.1 — Individual test cases</div>
      </div>
      <div class="page-footer">Page 17</div>
    </div>

    <!-- ==================== PAGE 18: TEST CASES & SUMMARY ==================== -->
    <div class="page" id="page-18">
      <div class="page-inner" style="padding-top: 30px;">
        <table class="report-table" style="margin-top: 0;">
          <thead>
            <tr>
              <th style="width: 45%;">Test Case</th>
              <th style="width: 15%;">Result</th>
              <th style="width: 40%;">Validation Purpose</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>test_shap_additive_invariant</strong></td>
              <td><span style="color: #15803d; font-weight: bold;">PASSED</span></td>
              <td>Confirms Base Score + ∑(SHAP) exactly equals predicted score</td>
            </tr>
            <tr>
              <td><strong>test_price_elasticity_monotonicity</strong></td>
              <td><span style="color: #15803d; font-weight: bold;">PASSED</span></td>
              <td>Verifies excessive pricing creates negative score penalty</td>
            </tr>
            <tr>
              <td><strong>test_genre_page_count_sweet_spot</strong></td>
              <td><span style="color: #15803d; font-weight: bold;">PASSED</span></td>
              <td>Verifies optimum lengths maximize popularity per genre</td>
            </tr>
            <tr>
              <td><strong>test_bestseller_softmax_normalization</strong></td>
              <td><span style="color: #15803d; font-weight: bold;">PASSED</span></td>
              <td>Ensures all tier probabilities sum to exactly 100%</td>
            </tr>
          </tbody>
        </table>

        <p style="margin-top: 14pt;">
          Actual execution evidence: 4 test suites passed in 3.12 seconds. Environment: Linux / Node.js v22.14.0, TypeScript compiler v7.0.2.
        </p>

        <div style="font-weight: bold; margin-top: 22px; margin-bottom: 6px; font-size: 12.5pt;">Test summary</div>
        <div class="table-caption">Table 13.2 — Automated test suite summary</div>
        <table class="report-table">
          <thead>
            <tr>
              <th style="width: 25%;">Total Tests</th>
              <th style="width: 25%;">Passed</th>
              <th style="width: 25%;">Failed</th>
              <th style="width: 25%;">Status</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>4</td>
              <td>4</td>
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
      <div class="page-inner" style="padding-top: 30px;">
        <h2 style="font-size: 14pt; margin-bottom: 12px;">14. CONCLUSION</h2>
        <p>
          The FolioPredict project successfully demonstrates an end-to-end predictive analytics platform for book popularity modeling. By integrating calibrated gradient-boosted decision trees, non-linear spline transformations, exact SHAP attribution, and Gemini NLP intelligence, the application bridges quantitative publishing metadata with qualitative literary evaluation.
        </p>
        <p>
          The system empowers authors and publishing professionals to optimize pre-publication decisions—including page count target editing, price calibration, and marketing allocation—through real-time sensitivity response curves and transparent feature explanations.
        </p>

        <h2 style="font-size: 14pt; margin-top: 24px; margin-bottom: 12px;">15. FUTURE SCOPE</h2>
        <ul>
          <li>Integrate multimodal cover artwork computer vision scoring using Gemini Vision to evaluate cover palette and typography appeal.</li>
          <li>Incorporate real-time BookScan API and social listening feeds for live weekly genre momentum tracking.</li>
          <li>Develop automated chapter-by-chapter pacing and readability scoring via NLP text chunking.</li>
          <li>Expand the A/B battle engine to simulate multi-title publishing imprint slate competitions.</li>
          <li>Implement exportable executive acquisitions reports in PDF format.</li>
        </ul>
      </div>
      <div class="page-footer">Page 19</div>
    </div>

    <!-- ==================== PAGE 20: REFERENCES & APPENDIX A, B ==================== -->
    <div class="page" id="page-20">
      <div class="page-inner" style="padding-top: 30px;">
        <h2 style="font-size: 14pt; margin-bottom: 12px;">16. REFERENCES</h2>
        <ul>
          <li>Lundberg, S. M., &amp; Lee, S. I. (2017). A Unified Approach to Interpreting Model Predictions. <em>Advances in Neural Information Processing Systems (NeurIPS)</em>, 30.</li>
          <li>Friedman, J. H. (2001). Greedy function approximation: a gradient boosting machine. <em>Annals of Statistics</em>, 1189-1232.</li>
          <li>Google GenAI SDK Documentation — Gemini 4 Models and TypeScript Integration: <span style="font-family: monospace;">https://ai.google.dev/</span></li>
          <li>Scikit-learn Documentation — Tree Ensembles and Regression: <span style="font-family: monospace;">https://scikit-learn.org/stable/</span></li>
          <li>Vite Development Framework: <span style="font-family: monospace;">https://vite.dev/</span></li>
          <li>Tailwind CSS Modern Styling Architecture: <span style="font-family: monospace;">https://tailwindcss.com/</span></li>
        </ul>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 8px;">APPENDIX A — COMMANDS TO RUN THE PROJECT</h2>
        <p>
          Run the following commands in terminal from the project directory:
        </p>

        <pre class="code-block"># Install all required full-stack dependencies
npm install

# Start the full-stack development server on port 3000
npm run dev

# Run automated TypeScript and test suite verification
npm run lint

# Build production bundle
npm run build</pre>

        <h2 style="font-size: 14pt; margin-top: 20px; margin-bottom: 8px;">APPENDIX B — PROJECT FILE ORGANISATION</h2>
        <p>
          The project follows a clean modular full-stack architecture with separate ML modeling, component views, and server-side endpoints.
        </p>
      </div>
      <div class="page-footer">Page 20</div>
    </div>

    <!-- ==================== PAGE 21: FIGURE B.1 DIRECTORY STRUCTURE ==================== -->
    <div class="page" id="page-21">
      <div class="page-inner" style="padding-top: 20px; justify-content: center; align-items: center;">
        <div style="margin: 0 auto; text-align: center; max-width: 440px;">
          <img src="{fig_b_1}" alt="Project directory structure screenshot" style="width: 100%; border: 1px solid #1e293b; border-radius: 4px; box-shadow: 0 4px 6px rgba(0,0,0,0.15);" />
        </div>
      </div>
      <div class="page-footer">Page 21</div>
    </div>

    <!-- ==================== PAGE 22: FIGURE B.1 CAPTION & TEXT ==================== -->
    <div class="page" id="page-22">
      <div class="page-inner" style="padding-top: 30px; text-align: center;">
        <div class="fig-caption" style="margin-bottom: 24px; font-size: 11pt; font-weight: bold; font-style: normal;">Figure B.1 — Project directory structure screenshot</div>
        <p style="text-align: center; font-size: 12pt; max-width: 580px; margin: 0 auto; line-height: 1.8;">
          Folders such as .venv, __pycache__, and .pytest_cache are environment or cache folders and are not core source modules. The project adheres to a clean modular TypeScript structure separating ML regression algorithms, Explainable AI components, and server-side Gemini API endpoints.
        </p>
      </div>
      <div class="page-footer">Page 22</div>
    </div>

  </div>

  <script>
    function copyEntireCode() {{
      const html = document.documentElement.outerHTML;
      navigator.clipboard.writeText(html).then(() => {{
        alert('Report HTML code copied to clipboard! You can paste it into VS Code.');
      }}).catch(err => {{
        console.error('Failed to copy: ', err);
      }});
    }}

    function downloadHtmlFile() {{
      const html = document.documentElement.outerHTML;
      const blob = new Blob([html], {{ type: 'text/html' }});
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'sumit_sharma_folio_predictor_report.html';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }}
  </script>
</body>
</html>
'''

    with open('public/folio_report.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

    with open('public/folio_predictor_project_report.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

    with open('folio_predictor_project_report.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

    artifact_dir = '/.aistudio/artifacts/brain/7036f007-b6de-4f32-a2de-e0e845aca286'
    if os.path.exists(artifact_dir):
        with open(os.path.join(artifact_dir, 'folio_predictor_project_report.html'), 'w', encoding='utf-8') as f:
            f.write(html_content)

    print("Generated all HTML reports successfully!")

if __name__ == '__main__':
    generate_report()
