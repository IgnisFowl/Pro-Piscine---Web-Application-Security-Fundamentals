from flask import Flask, request, render_template_string, escape

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <html>
    <head>
        <title>Template Injection App</title>
    </head>
    <body>
        <h1>Template Injection App</h1>
        <form method="POST" action="/render">
            <label for="input">Enter your input:</label>
            <input type="text" id="input" name="input">
            <button type="submit">Render</button>
        </form>
        <div id="result">{{ result|safe }}</div>
    </body>
    </html>
    '''

@app.route('/render', methods=['POST'])
def render():
    user_input = request.form.get('input')
    # Escape user input to prevent injection
    safe_input = escape(user_input) if user_input else ''
    # Use a fixed template that renders the user input as text safely
    template = 'Hello, {{ name }}!'
    try:
        # Pass escaped input as a variable to the template
        result = render_template_string(template, name=safe_input)
    except Exception as e:
        result = f"Error: {str(e)}"
    # Render the main index page passing the safe result
    return render_template_string(index(), result=result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
