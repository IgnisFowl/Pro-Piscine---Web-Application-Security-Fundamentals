How to fix this vulnerability:

Do not use render_template_string with raw user input as part of the template itself.

Instead, pass user input as a variable to a safe static template where it is rendered as plain text, not executable code.

Escape the user input properly before rendering to prevent injection.

app.py:

from flask import escape

@app.route('/render', methods=['POST'])
def render():
    user_input = request.form.get('input')
    # Escape user input to prevent HTML/JS injection
    safe_input = escape(user_input) if user_input else ''
    # Render a fixed template string where user input is a variable, not code
    template = 'Hello, {{ name }}!'
    try:
        # Pass the escaped user input as 'name', avoid evaluating input as code
        result = render_template_string(template, name=safe_input)
    except Exception as e:
        result = str(e)
    return render_template_string(index(), result=result)



