from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head><title>Profile Card Generator</title>
<style>
body{font-family:Arial;max-width:500px;margin:40px auto;padding:20px}
input,textarea{width:100%;padding:10px;margin:8px 0}
button{padding:10px 20px;background:#6c5ce7;color:white;border:none;cursor:pointer}
.card{border:1px solid #ddd;padding:20px;border-radius:10px;margin-top:20px;text-align:center}
.card img{width:120px;height:120px;border-radius:50%;object-fit:cover}
.error{color:red;margin-top:10px}
</style>
</head>
<body>
<h1>Profile Card Generator</h1>
<input id="name" placeholder="Name">
<textarea id="bio" placeholder="Bio (max 200 chars)"></textarea>
<input id="image" placeholder="Image URL (https://...)">
<button onclick="submitProfile()">Generate Card</button>
<p id="error" class="error"></p>
<div id="result"></div>
<script>
async function submitProfile(){
  const data = {
    name: document.getElementById('name').value,
    bio: document.getElementById('bio').value,
    image_url: document.getElementById('image').value
  };
  const res = await fetch('/profile', {
    method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify(data)
  });
  const result = await res.json();
  const err = document.getElementById('error');
  const out = document.getElementById('result');
  if(!res.ok){ err.textContent = result.error; out.innerHTML=''; return; }
  err.textContent='';
  out.innerHTML='';
  const card = document.createElement('div');
  card.className='card';
  const img = document.createElement('img');
  img.src = result.image_url;
  const h = document.createElement('h2');
  h.textContent = result.name;
  const p = document.createElement('p');
  p.textContent = result.bio;
  card.append(img,h,p);
  out.append(card);
}
</script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/profile', methods=['POST'])
def profile():
    data = request.get_json() or {}
    name = data.get('name','').strip()
    bio = data.get('bio','').strip()
    image_url = data.get('image_url','').strip()

    if not name or not bio or not image_url:
        return jsonify({"error": "All fields are required."}), 400
    if len(bio) > 200:
        return jsonify({"error": "Bio must be 200 characters or less."}), 400
    if not image_url.startswith('https://'):
        return jsonify({"error": "Image URL must start with https://"}), 400

    return jsonify({"name": name, "bio": bio, "image_url": image_url})

if __name__ == '__main__':
    app.run(debug=True)
