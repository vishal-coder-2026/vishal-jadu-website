from flask import Flask, render_template_string, request, redirect, url_for
import webbrowser

app = Flask(__name__)

# Data store karne ke liye list
kharche = []

# Tumhaari Arjun Coding Zone ka perfect code
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Arjun Coding Zone</title>
    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; background: #1e1e1e; color: white; padding: 20px; text-align: center; }
        .container { max-width: 900px; margin: 0 auto; background: #2d2d2d; padding: 30px; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
        h1 { color: #00ffcc; font-size: 32px; text-transform: uppercase; letter-spacing: 2px; }
        .tagline { color: #ff9900; font-weight: bold; font-size: 18px; margin-bottom: 30px; }
        .search-box { width: 70%; padding: 12px; font-size: 16px; border-radius: 25px; border: none; margin-bottom: 20px; outline: none; color: black; }
        .btn { background: #00ffcc; color: black; font-weight: bold; border: none; padding: 12px 25px; font-size: 16px; border-radius: 25px; cursor: pointer; transition: 0.3s; }
        .btn:hover { background: #00b38f; transform: scale(1.05); }
        .btn-yt { background: #ff0000; color: white; } .btn-yt:hover { background: #cc0000; }
        .editor-section { margin-top: 40px; text-align: left; }
        textarea { width: 100%; height: 150px; background: #111; color: #00ff00; font-family: monospace; padding: 15px; border-radius: 10px; border: 1px solid #444; font-size: 16px; box-sizing: border-box; }
        .preview-box { background: white; color: black; padding: 20px; min-height: 100px; border-radius: 10px; margin-top: 15px; text-align: left; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Welcome To Arjun Coding Zone 🚀</h1>
        <p class="tagline">🔥 Google Ko Takkar Dene Ke Liye Pehla Kadam Shuru! 🔥</p>
        
        <form action="https://www.google.com/search" method="GET" target="_blank">
            <input type="text" name="q" class="search-box" placeholder="Arjun Search Engine: Kuch bhi search karein..." required><br>
            <button type="submit" class="btn">Search with Arjun Tool 🔍</button>
        </form>
        
        <br>
        <div style="margin: 20px 0;">
            <a href="https://www.youtube.com" target="_blank" class="btn btn-yt">🎥 Arjun Live YouTube</a>
            <a href="https://www.wikipedia.org" target="_blank" class="btn" style="background:#fff; color:#000;">🌐 Wikipedia</a>
        </div>
        
        <hr style="border-color: #444;">
        
        <div class="editor-section">
            <h3>💻 Mini Code Editor (Niche HTML code likho, turant Jadu dekho):</h3>
            <form method="POST" action="/run_code">
                <textarea name="user_code" placeholder="<h1>Yahan apna HTML code likho...</h1>">{% if code_chalaya %}{{ code_chalaya }}{% endif %}</textarea><br>
                <button type="submit" class="btn" style="background: #ffcc00; color: black; margin-top: 10px;">Run Code (🚀 Dhan Code!)</button>
            </form>
            
            <div class="preview-box">
                <h3>✨ Jadu Output Preview:</h3>
                {% if code_chalaya %}
                    {{ code_chalaya | safe }}
                {% else %}
                    <p style="color: gray;">Yahan aapke code ka jadu dikhega...</p>
                {% endif %}
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/run_code', methods=['POST'])
def run_code():
    user_code = request.form.get('user_code')
    return render_template_string(HTML_TEMPLATE, code_chalaya=user_code)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    
    