import os
from flask import Flask

os.makedirs("templates", exist_ok=True)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write('''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Bedava Takipçi Paneli</title>
    <style>
        body { font-family: sans-serif; text-align: center; padding: 50px; background: #fafafa; }
        .box { background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.05); display: inline-block; }
        input { padding: 12px; width: 280px; border: 1px solid #ddd; border-radius: 4px; font-size: 16px; }
        button { padding: 12px 25px; background: #28a745; color: white; border: none; border-radius: 4px; cursor: pointer; font-weight: bold; font-size: 16px; }
        button:hover { background: #218838; }
    </style>
</head>
<body>
    <div class="box">
        <h2>🎁 Günlük Ücretsiz 20 Takipçi 🎁</h2>
        <p>Kanal linkini yaz, şifresiz ve ücretsiz anında gönderilsin!</p>
        <form action="/gonder" method="POST">
            <input type="text" name="link" placeholder="YouTube Kanal Linki" required><br><br>
            <button type="submit">Bedava Takipçi Al</button>
        </form>
    </div>
</body>
</html>''')

app = Flask(__name__)

@app.route('/')
def ana_sayfa():
    return open("templates/index.html", "r", encoding="utf-8").read()

@app.route('/gonder', methods=['POST'])
def gonder():
    kanal_linki = request.form.get('link')
    reklam_linki = "https://link-kisaltma-siteniz.com/reklam" 
    return f'''
    <div style="text-align:center; padding:50px; font-family:sans-serif;">
        <h3>İşlem Başlatıldı!</h3>
        <p>"{kanal_linki}" kanalı için işlem sıraya alındı.</p>
        <p><b>Son Adım:</b> Takipçilerin aktif olması için aşağıdaki bağlantıdan doğrulama reklamını geçmeniz gerekiyor:</p>
        <a href="{reklam_linki}" target="_blank" style="padding:10px 20px; background:#ffc107; color:black; text-decoration:none; font-weight:bold; border-radius:5px;">Reklamı Geç ve Doğrula</a>
    </div>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
