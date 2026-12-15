import os, subprocess, zipfile
import xml.etree.ElementTree as ET

# 1. Inspect slide1 text
with zipfile.ZipFile('CRYPTOGRAPHY CAPSTONE ARCHITECTURE DIAGRAM .pptx', 'r') as z:
    slide_xml = z.read('ppt/slides/slide1.xml').decode('utf-8', errors='ignore')
    # find all a:t tags
    root = ET.fromstring(slide_xml)
    texts = []
    for elem in root.iter():
        if elem.tag.endswith('}t'):
            if elem.text:
                texts.append(elem.text)
    print("Slide texts found:", len(texts))
    if texts:
        print("First few texts:", texts[:10])

# 2. Render SVG to high-res PNG using Chrome or Edge headless
svg_path = os.path.abspath('diagrams/pptx_extracted/ppt/media/image1.svg')
html_wrapper = os.path.abspath('diagrams/pptx_extracted/render_svg.html')
png_output = os.path.abspath('diagrams/pptx_extracted/architecture_from_pptx.png')

with open(html_wrapper, 'w', encoding='utf-8') as f:
    f.write(f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ margin: 0; padding: 0; background: white; }}
  img {{ width: 100%; height: auto; display: block; }}
</style>
</head>
<body>
<img src="{svg_path.replace(chr(92), '/')}" />
</body>
</html>''')

chrome_exe = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
cmd = [
    chrome_exe,
    '--headless',
    '--disable-gpu',
    '--screenshot=' + png_output,
    '--window-size=2722,2102',
    html_wrapper
]

res = subprocess.run(cmd, capture_output=True, text=True)
print("Chrome screenshot returncode:", res.returncode)
if os.path.exists(png_output):
    print("Successfully generated PNG from PPTX SVG, size:", os.path.getsize(png_output))
else:
    print("Failed to generate PNG screenshot")
