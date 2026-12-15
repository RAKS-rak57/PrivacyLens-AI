import os, subprocess

html_wrapper = os.path.abspath('diagrams/pptx_extracted/render_svg.html')
png_output = os.path.abspath('diagrams/pptx_extracted/architecture_from_pptx.png')
pdf_test = os.path.abspath('diagrams/pptx_extracted/test.pdf')

browsers = [
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe'
]

for b in browsers:
    if not os.path.exists(b):
        continue
    print("Testing browser:", b)
    # Test print-to-pdf
    cmd_pdf = [
        b,
        '--headless=new',
        '--no-sandbox',
        '--disable-gpu',
        '--allow-file-access-from-files',
        f'--print-to-pdf={pdf_test}',
        html_wrapper
    ]
    res = subprocess.run(cmd_pdf, capture_output=True, text=True)
    print("PDF returncode:", res.returncode, "PDF exists:", os.path.exists(pdf_test))
    if os.path.exists(pdf_test):
        print("PDF size:", os.path.getsize(pdf_test))
        break

# Test screenshot
for b in browsers:
    if not os.path.exists(b):
        continue
    cmd_img = [
        b,
        '--headless=new',
        '--no-sandbox',
        '--disable-gpu',
        '--allow-file-access-from-files',
        f'--screenshot={png_output}',
        '--window-size=2722,2102',
        html_wrapper
    ]
    res = subprocess.run(cmd_img, capture_output=True, text=True)
    print("Screenshot returncode:", res.returncode, "PNG exists:", os.path.exists(png_output))
    if os.path.exists(png_output):
        print("PNG size:", os.path.getsize(png_output))
        break
