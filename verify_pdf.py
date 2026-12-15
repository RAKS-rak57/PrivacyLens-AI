import os, shutil

pdf = 'PrivacyLens_Complete_Project_Documentation.pdf'
print('PDF File exists:', os.path.exists(pdf))
print('PDF File size:', os.path.getsize(pdf), 'bytes')

# Copy to static so it can also be accessed via web browser / viewer
os.makedirs('static/docs', exist_ok=True)
shutil.copy(pdf, 'static/docs/PrivacyLens_Complete_Project_Documentation.pdf')
print('Copied to static/docs/PrivacyLens_Complete_Project_Documentation.pdf')

with open(pdf, 'rb') as f:
    content = f.read()
    page_count = content.count(b'/Type /Page\n') + content.count(b'/Type /Page ') + content.count(b'/Type/Page')
    print('Estimated page count:', page_count)
