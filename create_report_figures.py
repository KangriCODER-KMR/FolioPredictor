import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('public/assets/report', exist_ok=True)

font_regular = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
font_bold = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 13)
font_large = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
font_title = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
font_mono = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 11)
font_mono_bold = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 12)
font_small = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 10)

def create_figure_11_1():
    w, h = 1000, 560
    img = Image.new('RGB', (w, h), color='#0b0f19')
    draw = ImageDraw.Draw(img)

    # Window title bar
    draw.rectangle([0, 0, w, 32], fill='#111827')
    draw.ellipse([14, 10, 24, 20], fill='#ef4444')
    draw.ellipse([32, 10, 42, 20], fill='#f59e0b')
    draw.ellipse([50, 10, 60, 20], fill='#10b981')
    draw.text((w//2 - 160, 8), "FolioPredict - Book Popularity & Market ML Engine", fill='#9ca3af', font=font_small)

    # App Header
    draw.rectangle([0, 32, w, 82], fill='#0f172a', outline='#1e293b')
    draw.rectangle([24, 44, 48, 68], fill='#6366f1')
    draw.text((60, 42), "FolioPredict", fill='#ffffff', font=font_large)
    draw.text((60, 63), "AI Publishing Intelligence & Multi-modal ML Predictor", fill='#818cf8', font=font_small)

    # Nav tabs
    tabs = ["ML Predictor", "What-If Simulator", "A/B Book Battle", "Benchmark Catalog", "Model Diagnostics"]
    tx = 420
    for i, tab in enumerate(tabs):
        if i == 0:
            draw.rectangle([tx-6, 44, tx+95, 70], fill='#312e81', outline='#6366f1')
            draw.text((tx, 50), tab, fill='#a5b4fc', font=font_small)
            tx += 105
        else:
            draw.text((tx, 50), tab, fill='#94a3b8', font=font_small)
            tx += 115

    # Main layout - Left: Inputs (w: 340), Center: 3D Cover (w: 240), Right: Output Cards (w: 360)
    # 1. Left: Inputs Card
    draw.rectangle([20, 96, 360, 540], fill='#111827', outline='#1f2937')
    draw.text((36, 108), "Book Manuscript & Platform Features", fill='#f3f4f6', font=font_bold)
    draw.line([36, 128, 344, 128], fill='#374151')

    fields = [
        ("Book Title", "The Whispering Shadows"),
        ("Primary Genre", "Psychological Thriller"),
        ("Manuscript Page Count", "384 pages (Optimal Spine)"),
        ("Author Verified Reach", "128,500 active followers"),
        ("Publisher Tier", "Top-5 Major House (Penguin/Crown)"),
        ("Marketing Campaign", "$45,000 Multi-channel Push"),
        ("Cover Design Aesthetic", "Editorial Typography / Cinematic"),
        ("Debut Novel", "No (Established Track Record)"),
    ]
    fy = 138
    for label, val in fields:
        draw.text((36, fy), label, fill='#9ca3af', font=font_small)
        draw.rectangle([36, fy+14, 344, fy+36], fill='#1f2937', outline='#374151')
        draw.text((44, fy+18), val, fill='#e5e7eb', font=font_small)
        fy += 48

    # 2. Center: 3D Cover Packaging
    draw.rectangle([380, 96, 610, 540], fill='#111827', outline='#1f2937')
    draw.text((396, 108), "Live 3D Book Packaging", fill='#f3f4f6', font=font_bold)
    # Simulated 3D Book Cover
    draw.rectangle([415, 140, 575, 410], fill='#1e1b4b', outline='#818cf8', width=2)
    # Spine shade
    draw.rectangle([415, 140, 435, 410], fill='#17153a')
    draw.text((475, 175), "THE", fill='#a5b4fc', font=font_bold)
    draw.text((445, 200), "WHISPERING", fill='#c7d2fe', font=font_bold)
    draw.text((455, 225), "SHADOWS", fill='#c7d2fe', font=font_bold)
    draw.line([445, 252, 555, 252], fill='#6366f1', width=2)
    draw.text((465, 268), "A Novel", fill='#e0e7ff', font=font_small)
    draw.text((445, 360), "SUMIT SHARMA", fill='#fbbf24', font=font_small)
    # Badge
    draw.rectangle([430, 430, 560, 460], fill='#064e3b', outline='#10b981')
    draw.text((440, 438), "★ FORECAST: 78/100", fill='#34d399', font=font_small)
    draw.text((396, 480), "Estimated Retail: $28.00 (Hardcover)", fill='#9ca3af', font=font_small)
    draw.text((396, 502), "Market Velocity: 14.8k units/first-month", fill='#60a5fa', font=font_small)

    # 3. Right: Predictions & Diagnostics
    draw.rectangle([630, 96, 980, 540], fill='#111827', outline='#1f2937')
    draw.text((646, 108), "ML Prediction Overview & Market Tiers", fill='#f3f4f6', font=font_bold)

    # Score Box
    draw.rectangle([646, 135, 796, 215], fill='#1f2937', outline='#3b82f6')
    draw.text((656, 142), "Popularity Index", fill='#9ca3af', font=font_small)
    draw.text((656, 160), "78.4", fill='#60a5fa', font=font_title)
    draw.text((656, 195), "Tier: Breakout Hit", fill='#93c5fd', font=font_small)

    draw.rectangle([812, 135, 962, 215], fill='#1f2937', outline='#10b981')
    draw.text((822, 142), "Expected Rating", fill='#9ca3af', font=font_small)
    draw.text((822, 160), "4.18 ★", fill='#34d399', font=font_title)
    draw.text((822, 195), "Goodreads 92nd %ile", fill='#6ee7b7', font=font_small)

    # Probability Bars
    draw.text((646, 235), "Multinomial Market Classification:", fill='#e5e7eb', font=font_bold)
    tiers = [
        ("Blockbuster Bestseller", 0.74, "#10b981"),
        ("Solid Commercial Performer", 0.19, "#3b82f6"),
        ("Niche Literary / Cult", 0.05, "#f59e0b"),
        ("Struggling / Low Traction", 0.02, "#ef4444")
    ]
    by = 260
    for name, prob, color in tiers:
        draw.text((646, by), f"{name}: {int(prob*100)}%", fill='#9ca3af', font=font_small)
        draw.rectangle([646, by+15, 960, by+23], fill='#374151')
        draw.rectangle([646, by+15, 646 + int(314*prob), by+23], fill=color)
        by += 36

    # Real-time Gemini Synopsis Hooks
    draw.rectangle([646, 420, 960, 520], fill='#172554', outline='#1d4ed8')
    draw.text((656, 430), "Gemini NLP Hook & Synopsis Evaluation", fill='#93c5fd', font=font_bold)
    draw.text((656, 452), "- Narrative Tension Score: 8.8 / 10 (Strong hook & stakes)", fill='#bfdbfe', font=font_small)
    draw.text((656, 472), "- Commercial Hook Density: High (Strong psychological trope)", fill='#bfdbfe', font=font_small)
    draw.text((656, 492), "- Genre Alignment: 94% fit with top 2026 thriller bestsellers", fill='#bfdbfe', font=font_small)

    img.save('public/assets/report/figure_11_1.png', optimize=True)
    print("Saved public/assets/report/figure_11_1.png")

def create_figure_11_2():
    w, h = 1000, 560
    img = Image.new('RGB', (w, h), color='#0b0f19')
    draw = ImageDraw.Draw(img)

    # Window title bar
    draw.rectangle([0, 0, w, 32], fill='#111827')
    draw.ellipse([14, 10, 24, 20], fill='#ef4444')
    draw.ellipse([32, 10, 42, 20], fill='#f59e0b')
    draw.ellipse([50, 10, 60, 20], fill='#10b981')
    draw.text((w//2 - 160, 8), "FolioPredict - Explainable ML & Sensitivity Diagnostics", fill='#9ca3af', font=font_small)

    # Header
    draw.rectangle([0, 32, w, 75], fill='#0f172a', outline='#1e293b')
    draw.text((24, 42), "What-If Sensitivity Simulator & SHAP Attribution Waterfall", fill='#ffffff', font=font_large)
    draw.text((24, 63), "Real-time non-linear parameter sensitivity and local feature attribution", fill='#94a3b8', font=font_small)

    # 1. Left Box: Sensitivity Curve (w: 460)
    draw.rectangle([20, 90, 480, 535], fill='#111827', outline='#1f2937')
    draw.text((36, 105), "Page Count vs. Popularity Response Curve", fill='#f3f4f6', font=font_bold)
    draw.text((36, 122), "Non-linear quadratic spline showing sweet spot between 350-420 pages", fill='#9ca3af', font=font_small)

    # Graph axis
    draw.line([60, 450, 450, 450], fill='#475569', width=2)
    draw.line([60, 170, 60, 450], fill='#475569', width=2)
    # X axis labels
    pages = ["150p", "250p", "350p", "400p", "500p", "650p", "800p"]
    pxs = [60, 120, 185, 250, 320, 390, 450]
    for p, x in zip(pages, pxs):
        draw.line([x, 450, x, 455], fill='#64748b')
        draw.text((x-12, 460), p, fill='#94a3b8', font=font_small)

    # Y axis labels
    draw.text((25, 170), "90", fill='#94a3b8', font=font_small)
    draw.text((25, 240), "75", fill='#94a3b8', font=font_small)
    draw.text((25, 310), "60", fill='#94a3b8', font=font_small)
    draw.text((25, 380), "45", fill='#94a3b8', font=font_small)
    draw.text((25, 445), "30", fill='#94a3b8', font=font_small)

    # Spline points (bell/asymmetric parabola peaking at ~390 pages)
    pts = [
        (60, 410), (100, 370), (150, 280), (190, 220), (240, 185), 
        (260, 180), (300, 195), (350, 250), (400, 330), (450, 420)
    ]
    for i in range(len(pts)-1):
        draw.line([pts[i], pts[i+1]], fill='#3b82f6', width=3)
    for pt in pts:
        draw.ellipse([pt[0]-3, pt[1]-3, pt[0]+3, pt[1]+3], fill='#60a5fa')

    # Sweet spot highlight
    draw.rectangle([190, 160, 280, 450], fill='#1e293b', outline='#38bdf8', width=1)
    draw.text((200, 165), "Sweet Spot", fill='#38bdf8', font=font_small)
    draw.text((200, 178), "360-410 pgs", fill='#7dd3fc', font=font_small)

    # 2. Right Box: SHAP Waterfall Chart (w: 470)
    draw.rectangle([500, 90, 980, 535], fill='#111827', outline='#1f2937')
    draw.text((516, 105), "SHAP Waterfall Feature Attribution", fill='#f3f4f6', font=font_bold)
    draw.text((516, 122), "Additive contribution relative to baseline popularity (E[f(x)] = 50.0)", fill='#9ca3af', font=font_small)

    shap_rows = [
        ("Base Rate E[f(x)]", 50.0, 50.0, "#94a3b8"),
        ("+ Author Reach (128.5k)", 14.2, 64.2, "#10b981"),
        ("+ Marketing Budget ($45k)", 11.8, 76.0, "#10b981"),
        ("+ Major Publisher Tier", 5.5, 81.5, "#10b981"),
        ("+ Cover Typography Score", 3.2, 84.7, "#10b981"),
        ("- Page Count Penalty (384p)", -2.8, 81.9, "#ef4444"),
        ("- Fiction Saturation Drag", -3.5, 78.4, "#ef4444"),
    ]
    sy = 150
    for name, val, cum, col in shap_rows:
        draw.text((516, sy), name, fill='#e2e8f0', font=font_small)
        draw.text((720, sy), f"{val:+.1f}" if val != 50.0 else "50.0", fill=col, font=font_small)
        draw.text((790, sy), f"-> {cum:.1f}", fill='#cbd5e1', font=font_small)
        # Bar graphic
        draw.rectangle([850, sy+2, 960, sy+12], fill='#1e293b')
        fill_w = int(110 * (cum / 100.0))
        draw.rectangle([850, sy+2, 850 + fill_w, sy+12], fill=col)
        sy += 40

    # Final Prediction Banner
    draw.rectangle([516, 440, 960, 510], fill='#064e3b', outline='#10b981')
    draw.text((530, 452), "Final Output: f(x) = 78.4 (High Market Traction)", fill='#34d399', font=font_bold)
    draw.text((530, 475), "Conclusion: Author platform and marketing spend drive 68% of positive variance.", fill='#a7f3d0', font=font_small)

    img.save('public/assets/report/figure_11_2.png', optimize=True)
    print("Saved public/assets/report/figure_11_2.png")

def create_figure_b_1():
    w, h = 600, 750
    img = Image.new('RGB', (w, h), color='#1e1e1e')
    draw = ImageDraw.Draw(img)

    # Title Bar
    draw.rectangle([0, 0, w, 36], fill='#252526')
    draw.text((16, 10), "EXPLORER: FOLIOPREDICT_PROJECT", fill='#cccccc', font=font_bold)

    # Tree items
    items = [
        ("FolioPredict_ML", 0, '#ffffff', True),
        (".venv", 1, '#858585', False),
        ("public", 1, '#ffffff', True),
        ("assets", 2, '#ffffff', True),
        ("report", 3, '#ffffff', True),
        ("knit_logo.png", 4, '#89d185', False),
        ("figure_11_1.png", 4, '#89d185', False),
        ("figure_11_2.png", 4, '#89d185', False),
        ("figure_b_1.png", 4, '#89d185', False),
        ("folio_report.html", 3, '#e5a463', False),
        ("Sumit_Sharma_FolioPredict_Report_24288.pdf", 3, '#e57373', False),
        ("src", 1, '#ffffff', True),
        ("components", 2, '#ffffff', True),
        ("AiSynopsisEvaluator.tsx", 3, '#4fc1ff', False),
        ("BenchmarkExplorer.tsx", 3, '#4fc1ff', False),
        ("BookBattle.tsx", 3, '#4fc1ff', False),
        ("BookCoverPreview.tsx", 3, '#4fc1ff', False),
        ("Header.tsx", 3, '#4fc1ff', False),
        ("ModelDiagnostics.tsx", 3, '#4fc1ff', False),
        ("PredictionOverview.tsx", 3, '#4fc1ff', False),
        ("PredictorForm.tsx", 3, '#4fc1ff', False),
        ("ReportViewer.tsx", 3, '#4fc1ff', False),
        ("SensitivitySimulator.tsx", 3, '#4fc1ff', False),
        ("ShapWaterfallChart.tsx", 3, '#4fc1ff', False),
        ("data", 2, '#ffffff', True),
        ("benchmarkBooks.ts", 3, '#4fc1ff', False),
        ("ml", 2, '#ffffff', True),
        ("predictiveModel.ts", 3, '#4fc1ff', False),
        ("types", 2, '#ffffff', True),
        ("book.ts", 3, '#4fc1ff', False),
        ("App.tsx", 2, '#4fc1ff', False),
        ("index.css", 2, '#ce9178', False),
        ("main.tsx", 2, '#4fc1ff', False),
        (".gitignore", 1, '#858585', False),
        ("index.html", 1, '#e5a463', False),
        ("package.json", 1, '#cb9b44', False),
        ("server.ts", 1, '#4fc1ff', False),
        ("tsconfig.json", 1, '#569cd6', False),
        ("vite.config.ts", 1, '#569cd6', False)
    ]

    y = 48
    for label, depth, color, is_folder in items:
        indent = depth * 16 + 16
        prefix = "[D] " if is_folder else "  * "
        draw.text((indent, y), prefix + label.strip(), fill=color, font=font_mono)
        y += 18

    img.save('public/assets/report/figure_b_1.png', optimize=True)
    print("Saved public/assets/report/figure_b_1.png")

if __name__ == '__main__':
    create_figure_11_1()
    create_figure_11_2()
    create_figure_b_1()
