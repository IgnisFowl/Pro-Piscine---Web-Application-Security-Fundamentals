from flask import Flask, request, escape
import requests
from urllib.parse import urlparse

app = Flask(__name__)

@app.route('/')
def index():
    return """
    <html>
    <head><title>SAFE SSRF + LFI Example</title></head>
    <body>
        <h1>SSRF + LFI Example</h1>
        <form method="GET" action="/fetch">
            <label for="url">Enter URL:</label>
            <input type="text" id="url" name="url">
            <button type="submit">Fetch URL</button>
        </form>
        <div id="content"></div>
    </body>
    </html>
    """

@app.route('/fetch', methods=['GET'])
def fetch():
    url = request.args.get('url')
    if not url:
        return "Please provide a URL."

    parsed_url = urlparse(url)

    # Bloquear protocolos perigosos (como file://)
    if parsed_url.scheme.lower() not in ['http', 'https']:
        return "Invalid URL scheme. Only HTTP and HTTPS are allowed."

    try:
        response = requests.get(url, allow_redirects=False, timeout=5)
        content = response.text
        safe_content = escape(content)  # escapar para evitar XSS
        return f"""
        <html>
        <head><title>Secure Fetch Result</title></head>
        <body>
            <h1>Content fetched from URL:</h1>
            <pre>{safe_content}</pre>
        </body>
        </html>
        """
    except Exception as e:
        return f"Error fetching content: {escape(str(e))}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
