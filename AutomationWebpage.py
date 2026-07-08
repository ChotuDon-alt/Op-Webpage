from flask import Flask, redirect

app = Flask(__name__)

def layout(title, content):
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg-start: #0b0f19;
            --bg-end: #111827;
            --card-bg: rgba(17, 24, 39, 0.7);
            --card-border: rgba(255, 255, 255, 0.08);
            --text-primary: #f3f4f6;
            --text-secondary: #9ca3af;
            --accent-primary: #6366f1;
            --accent-secondary: #4f46e5;
            --success: #10b981;
            --hover-bg: rgba(255, 255, 255, 0.03);
        }}
        
        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}
        
        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: linear-gradient(135deg, var(--bg-start), var(--bg-end));
            color: var(--text-primary);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
            overflow-x: hidden;
        }}
        
        .container {{
            width: 100%;
            max-width: 600px;
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            border: 1px solid var(--card-border);
            border-radius: 24px;
            padding: 40px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
            text-align: center;
            animation: fadeIn 0.6s ease-out;
        }}
        
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(20px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        
        h1 {{
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 12px;
            background: linear-gradient(to right, #a5b4fc, #818cf8, #6366f1);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1.2;
        }}
        
        p.subtitle {{
            font-size: 1.1rem;
            color: var(--text-secondary);
            margin-bottom: 30px;
            font-weight: 400;
        }}
        
        .menu-list {{
            display: flex;
            flex-direction: column;
            gap: 16px;
            margin-bottom: 30px;
        }}
        
        .menu-item {{
            display: block;
            text-decoration: none;
            color: var(--text-primary);
            background: var(--hover-bg);
            border: 1px solid var(--card-border);
            padding: 16px 20px;
            border-radius: 12px;
            font-size: 1.05rem;
            font-weight: 500;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            text-align: left;
            position: relative;
            overflow: hidden;
        }}
        
        .menu-item:hover {{
            background: rgba(99, 102, 241, 0.1);
            border-color: var(--accent-primary);
            transform: translateY(-2px);
            box-shadow: 0 4px 20px rgba(99, 102, 241, 0.15);
        }}
        
        .menu-item::after {{
            content: "→";
            position: absolute;
            right: 20px;
            opacity: 0;
            transform: translateX(-10px);
            transition: all 0.3s ease;
            color: var(--accent-primary);
        }}
        
        .menu-item:hover::after {{
            opacity: 1;
            transform: translateX(0);
        }}
        
        .info-card {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 24px;
            text-align: left;
            margin-bottom: 30px;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }}
        
        .info-row {{
            display: flex;
            justify-content: space-between;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
            padding-bottom: 10px;
        }}
        
        .info-row:last-child {{
            border-bottom: none;
            padding-bottom: 0;
        }}
        
        .info-label {{
            color: var(--text-secondary);
            font-weight: 500;
        }}
        
        .info-value {{
            font-weight: 600;
            color: var(--text-primary);
        }}
        
        ol {{
            text-align: left;
            padding-left: 20px;
            margin-bottom: 30px;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}
        
        li {{
            font-size: 1.1rem;
            color: var(--text-primary);
        }}
        
        li strong {{
            color: var(--accent-primary);
        }}
        
        .btn-home {{
            display: inline-block;
            text-decoration: none;
            background: linear-gradient(135deg, var(--accent-primary), var(--accent-secondary));
            color: white;
            padding: 12px 30px;
            border-radius: 50px;
            font-weight: 600;
            font-size: 1rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
        }}
        
        .btn-home:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.5);
        }}
        
        .footer {{
            margin-top: 30px;
            font-size: 0.85rem;
            color: var(--text-secondary);
            border-top: 1px solid rgba(255, 255, 255, 0.05);
            padding-top: 20px;
        }}
        
        .footer a {{
            color: var(--accent-primary);
            text-decoration: none;
            font-weight: 500;
        }}
        
        .footer a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <div class="container">
        {content}
    </div>
</body>
</html>"""


@app.route("/")
def index():
    return redirect("/home")


@app.route("/home")
def home():
    content = """
        <h1>Automated Webpage</h1>
        <p class="subtitle">A web application demonstrating various features and personal info.</p>
        <div class="menu-list">
            <a href="/about" class="menu-item">About Us</a>
            <a href="/learn" class="menu-item">Computer Languages Learned</a>
            <a href="/residenceschool" class="menu-item">Residence & School</a>
            <a href="/library" class="menu-item">Library Used</a>
            <a href="/class" class="menu-item">Class & Roll Number</a>
        </div>
        <div class="footer">
            Created By: Worker &bull; <a href="mailto:dogeshbhau@gmail.com">dogeshbhau@gmail.com</a>
        </div>
    """
    return layout("AutomatedWebpage", content)


@app.route("/about")
def about():
    content = """
        <h1>About Us</h1>
        <p class="subtitle">Information about owner and interests</p>
        <div class="info-card">
            <div class="info-row">
                <span class="info-label">Name</span>
                <span class="info-value" style="color: #f43f5e;">PIPAA TIGER</span>
            </div>
            <div class="info-row">
                <span class="info-label">Ownership</span>
                <span class="info-value">IPL</span>
            </div>
            <div class="info-row">
                <span class="info-label">Favourite Sport</span>
                <span class="info-value">Cricket</span>
            </div>
            <div class="info-row">
                <span class="info-label">IPL Co-Owner</span>
                <span class="info-value">Supreme Shri Fathom Man</span>
            </div>
        </div>
        <a href="/home" class="btn-home">Back to Home</a>
    """
    return layout("About Us", content)


@app.route("/learn")
def learn():
    content = """
        <h1>Computer Languages Learnt</h1>
        <p class="subtitle">My coding and programming journey so far</p>
        <ol>
            <li><strong>HTML</strong> - Basic Level</li>
            <li><strong>Batch</strong> - Intermediate Level</li>
            <li><strong>Python</strong> - Basic Level</li>
        </ol>
        <a href="/home" class="btn-home">Back to Home</a>
    """
    return layout("Computer Languages Learnt", content)


@app.route("/residenceschool")
def residenceschool():
    content = """
        <h1>Residence & School</h1>
        <p class="subtitle">Location details and educational institution</p>
        <div class="info-card">
            <div class="info-row" style="flex-direction: column; gap: 8px;">
                <span class="info-label">Residence</span>
                <span class="info-value" style="font-weight: normal; line-height: 1.4;">NPN 5T, Havaai Adaa, Tommy Market, Antarctica</span>
            </div>
            <div class="info-row" style="flex-direction: column; gap: 8px;">
                <span class="info-label">School</span>
                <span class="info-value" style="font-weight: normal; line-height: 1.4;">BIHARI LAL PUBLIC SCHOOL, NPN block, Delhi, England</span>
            </div>
        </div>
        <a href="/home" class="btn-home">Back to Home</a>
    """
    return layout("Residence & School", content)


@app.route("/library")
def library():
    content = """
        <h1>Library Used</h1>
        <p class="subtitle">The technology driving this application</p>
        <div class="info-card" style="text-align: center; justify-content: center;">
            <p style="font-size: 1.25rem; font-weight: 600; color: #10b981;">Flask</p>
            <p style="font-size: 0.95rem; color: var(--text-secondary);">A lightweight WSGI web application framework in Python.</p>
        </div>
        <a href="/home" class="btn-home">Back to Home</a>
    """
    return layout("Library", content)


@app.route("/class")
def student_class():
    content = """
        <h1>Class & Roll Number</h1>
        <p class="subtitle">Student academic identification</p>
        <div class="info-card">
            <div class="info-row">
                <span class="info-label">Class</span>
                <span class="info-value">VIII G</span>
            </div>
            <div class="info-row">
                <span class="info-label">Roll Number</span>
                <span class="info-value">31</span>
            </div>
        </div>
        <a href="/home" class="btn-home">Back to Home</a>
    """
    return layout("Class", content)


import os
if (__name__) == "__main__":
    port=int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

