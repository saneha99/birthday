import os

def get_b64(filename):
    with open(filename, 'r') as f:
        return f.read()

img1 = get_b64('img1.txt')
img2 = get_b64('img2.txt')
img3 = get_b64('img3.txt')
img4 = get_b64('img4.txt')
music = get_b64('music.txt')

html_path = 'birthday3d_1.html'
with open(html_path, 'r') as f:
    html_content = f.read()

# Replace photo URLs
html_content = html_content.replace("'WhatsApp Image 2026-04-02 at 03.13.31 (1).jpeg'", f"'data:image/jpeg;base64,{img1}'")
html_content = html_content.replace("'WhatsApp Image 2026-04-02 at 03.13.31.jpeg'", f"'data:image/jpeg;base64,{img2}'")
html_content = html_content.replace("'Photo on 24-11-25 at 1.08 PM.jpg'", f"'data:image/jpeg;base64,{img3}'")
html_content = html_content.replace("'WhatsApp Image 2025-09-13 at 23.50.02.jpeg'", f"'data:image/jpeg;base64,{img4}'")

# Replace music URL
html_content = html_content.replace("const musicURL = 'Tenu Sang Rakhna Jigra 128 Kbps.mp3';", f"const musicURL = 'data:audio/mpeg;base64,{music}';")

with open(html_path, 'w') as f:
    f.write(html_content)

print("HTML updated with Base64 assets!")
