import subprocess
import re
import os

def build_pdf():
    # Read the generated html
    with open('public/folio_report.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Create a print-only version without toolbar and with strict page height
    html_print = html.replace('.toolbar {', '.toolbar { display: none !important; ')
    html_print = html_print.replace('padding: 20px 0;', 'padding: 0; background: white;')
    html_print = html_print.replace('background-color: #f1f5f9;', 'background-color: #ffffff;')

    with open('/tmp/folio_print.html', 'w', encoding='utf-8') as f:
        f.write(html_print)

    pdf_output = 'public/Sumit_Sharma_FolioPredict_Report_24288.pdf'
    
    # Run wkhtmltopdf with 0 margins since .page has exact padding and 210mm x 297mm size
    cmd = [
        'wkhtmltopdf',
        '--page-size', 'A4',
        '--orientation', 'Portrait',
        '--margin-top', '0mm',
        '--margin-bottom', '0mm',
        '--margin-left', '0mm',
        '--margin-right', '0mm',
        '--enable-local-file-access',
        '--encoding', 'UTF-8',
        '/tmp/folio_print.html',
        pdf_output
    ]
    
    res = subprocess.run(cmd, capture_output=True, text=True)
    print("wkhtmltopdf stdout:", res.stdout)
    print("wkhtmltopdf stderr:", res.stderr)
    
    # Check page count
    with open(pdf_output, 'rb') as f:
        content = f.read()
        pages = re.findall(rb'/Type\s*/Page[^s]', content)
        print("Generated PDF pages:", len(pages))

    # Also copy to root and artifact directory
    subprocess.run(['cp', pdf_output, 'Sumit_Sharma_FolioPredict_Report_24288.pdf'])
    artifact_dir = '/.aistudio/artifacts/brain/7036f007-b6de-4f32-a2de-e0e845aca286'
    if os.path.exists(artifact_dir):
        subprocess.run(['cp', pdf_output, os.path.join(artifact_dir, 'Sumit_Sharma_FolioPredict_Report_24288.pdf')])
    print("Copied to Sumit_Sharma_FolioPredict_Report_24288.pdf and artifact directory")

if __name__ == '__main__':
    build_pdf()
