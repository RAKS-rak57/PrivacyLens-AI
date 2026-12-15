import os, subprocess, shutil

pdf_path = os.path.abspath('PrivacyLens_Complete_Project_Documentation.pdf')
static_pdf = os.path.abspath('static/docs/PrivacyLens_Complete_Project_Documentation.pdf')

print('pdf_path exists:', os.path.exists(pdf_path))
try:
    with open(pdf_path, 'r+b') as f:
        print('pdf_path can be opened for writing: YES')
except Exception as e:
    print('pdf_path open failed:', e)

try:
    with open(static_pdf, 'r+b') as f:
        print('static_pdf can be opened for writing: YES')
except Exception as e:
    print('static_pdf open failed:', e)

# Let's generate a fresh new PDF file with the new images
new_pdf_path = os.path.abspath('PrivacyLens_Complete_Documentation_LargeFont.pdf')
edge_exe = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
html_path = os.path.abspath('PrivacyLens_Complete_Project_Documentation.html')

cmd = [
    edge_exe,
    '--headless=new',
    '--no-sandbox',
    '--disable-gpu',
    '--allow-file-access-from-files',
    '--run-all-compositor-stages-before-draw',
    '--print-to-pdf-no-header',
    f'--print-to-pdf={new_pdf_path}',
    html_path
]

res = subprocess.run(cmd, capture_output=True, text=True)
print("New PDF render returncode:", res.returncode)
if os.path.exists(new_pdf_path):
    print("New PDF created, size:", os.path.getsize(new_pdf_path), "bytes")
    # try copying over the root PDF
    try:
        shutil.copyfile(new_pdf_path, pdf_path)
        print("Updated main PDF successfully!")
    except Exception as e:
        print("Could not overwrite main PDF (likely locked by viewer):", e)
    try:
        shutil.copyfile(new_pdf_path, static_pdf)
        print("Updated static PDF successfully!")
    except Exception as e:
        print("Could not overwrite static PDF (likely locked by viewer):", e)
