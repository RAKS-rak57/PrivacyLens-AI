import shutil, os

src = 'diagrams/pptx_extracted/architecture_from_pptx.png'
dst1 = 'diagrams/00_user_pptx_architecture.png'
dst2 = 'static/img/diagrams/00_user_pptx_architecture.png'
if os.path.exists(src):
    shutil.copy(src, dst1)
    shutil.copy(src, dst2)
    print('Copied PPTX architecture to:', dst1, 'and', dst2)

for f in sorted(os.listdir('diagrams')):
    if f.endswith('.png'):
        print(f, os.path.getsize(os.path.join('diagrams', f)), 'bytes')
