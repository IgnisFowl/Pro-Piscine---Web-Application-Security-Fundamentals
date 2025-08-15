from urllib.parse import urlparse

@app.route('/fetch', methods=['GET'])
def fetch():
    url = request.args.get('url')
    if not url:
        return "Please provide a URL."

    # Parse the URL safely
    parsed_url = urlparse(url)

    # Allow only http and https schemes
    if parsed_url.scheme not in ['http', 'https']:
        return "Invalid URL scheme. Only HTTP and HTTPS are allowed."

    # Optionally restrict to specific domains or IP ranges
    allowed_domains = ['example.com', 'api.example.com']
    if parsed_url.hostname not in allowed_domains:
        return "Domain not allowed."

    try:
        response = requests.get(url, allow_redirects=False, timeout=5)
        content = response.text
        # Escape the content before rendering to avoid XSS
        safe_content = cgi.escape(content)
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
        return f"Error fetching content: {str(e)}"
