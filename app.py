from flask import Flask, request, render_template_string
import os

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Profile Card Generator</title>
<style>
  body { font-family: 'Segoe UI', sans-serif; background: #f0f2f5; display:flex; flex-direction:column; align-items:center; padding:30px; margin:0; }
  h1 { color: #1c1e21; }
  form { background:white; padding:25px; border-radius:20px; box-shadow:0 10px 30px rgba(0,0,0,0.1); width:320px; }
  label { font-weight:bold; font-size:14px; }
  input { width:100%; padding:12px; margin:8px 0 15px 0; border:1px solid #ddd; border-radius:10px; box-sizing:border-box; }
  button { width:100%; padding:12px; background:linear-gradient(45deg,#feda75,#fa7e1e,#d62976,#962fbf,#4f5bd5); color:white; border:none; border-radius:10px; font-weight:bold; cursor:pointer; font-size:16px; }
  button:hover { opacity:0.9; }
  .card { margin-top:25px; background:white; width:320px; border-radius:25px; overflow:hidden; text-align:center; box-shadow:0 15px 35px rgba(0,0,0,0.15); padding-bottom:20px; }
  .card-top { height:110px; background:linear-gradient(45deg,#feda75,#fa7e1e,#d62976,#962fbf,#4f5bd5); }
  .card img { width:120px; height:120px; border-radius:50%; border:5px solid white; margin-top:-60px; object-fit:cover; background:white; }
  .card h2 { margin:10px 0 5px 0; font-size:24px; }
  .card p { color:#666; margin:0 20px; }
  .badge { display:inline-block; background:#e7f3ff; color:#1877f2; padding:5px 12px; border-radius:20px; font-size:12px; font-weight:bold; margin-top:12px; }
  .stats { display:flex; justify-content:space-around; margin-top:15px; border-top:1px solid #eee; padding-top:12px; }
  .stats b { display:block; font-size:16px; }
  .stats span { font-size:12px; color:#888; }
</style>
</head>
<body>
<h1>✨ Profile Card Generator ✨</h1>
<form method="POST">
  <label>Un Peru:</label>
  <input type="text" name="name" placeholder="Ex: Nadhini" required>
  <label>Unna Pathi:</label>
  <input type="text" name="bio" placeholder="Ex: I love coding" required>
  <label>Photo URL:</label>
  <input type="text" name="photo" placeholder="Paste photo link" required>
  <button type="submit">Generate Card 🚀</button>
</form>

{% if name %}
<div class="card">
  <div class="card-top"></div>
  <img src="{{ photo }}">
  <h2>{{ name }}</h2>
  <p>{{ bio }}</p>
  <div class="badge">✨ VERIFIED CREATOR ✨</div>
  <div class="stats">
    <div><b>1.2K</b><span>Followers</span></div>
    <div><b>180</b><span>Following</span></div>
    <div><b>45</b><span>Posts</span></div>
  </div>
</div>
{% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    name = bio = photo = None
    if request.method == 'POST':
        name = request.form.get('name')
        bio = request.form.get('bio')
        photo = request.form.get('photo')
    return render_template_string(HTML, name=name, bio=bio, photo=photo)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=True)