import os, subprocess

html_path = os.path.abspath('PrivacyLens_Complete_Project_Documentation.html')
pdf_path = os.path.abspath('PrivacyLens_Complete_Project_Documentation.pdf')

edge_exe = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(edge_exe):
    edge_exe = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

cmd = [
    edge_exe,
    '--headless=new',
    '--no-sandbox',
    '--disable-gpu',
    '--allow-file-access-from-files',
    '--run-all-compositor-stages-before-draw',
    '--print-to-pdf-no-header',
    f'--print-to-pdf={pdf_path}',
    html_path
]

print("Executing Edge Headless to generate PDF...")
res = subprocess.run(cmd, capture_output=True, text=True)
print("Process return code:", res.returncode)

if os.path.exists(pdf_path):
    size_kb = os.path.getsize(pdf_path) / 1024
    print(f"SUCCESS: PDF created at: {pdf_path}")
    print(f"File size: {size_kb:.2f} KB")
else:
    print("ERROR: PDF was not created. Stdout:", res.stdout, "Stderr:", res.stderr)
