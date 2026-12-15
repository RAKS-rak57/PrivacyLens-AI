import os, sys, shutil

edge_paths = [
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe'
]
for p in edge_paths:
    if os.path.exists(p):
        print('Found browser:', p)

try:
    import reportlab
    print('Reportlab is installed:', reportlab.__version__)
except Exception as e:
    print('Reportlab:', e)

svg_path = 'diagrams/pptx_extracted/ppt/media/image1.svg'
if os.path.exists(svg_path):
    print('image1.svg exists, size:', os.path.getsize(svg_path))
    with open(svg_path, 'r', encoding='utf-8', errors='ignore') as f:
        head = f.read(500)
        print('SVG header preview:\n', head)
