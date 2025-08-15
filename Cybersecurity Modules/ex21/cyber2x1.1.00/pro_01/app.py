from flask import Flask, request, render_template, abort
import json
import subprocess

app = Flask(__name__)

# Lista branca de comandos permitidos para execução
ALLOWED_COMMANDS = {
    "id": "id",
    "whoami": "whoami",
    "uname": "uname -a",
    "date": "date",
}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        data = request.form['data']
        try:
            # Em vez de desserializar pickle, parseamos JSON
            json_data = json.loads(data)

            # Esperamos que o json_data seja um dicionário com um campo 'command'
            command_key = json_data.get("command")

            # Valida comando contra a whitelist
            if command_key not in ALLOWED_COMMANDS:
                result = "Comando não permitido."
            else:
                # Executa o comando seguro da whitelist
                cmd = ALLOWED_COMMANDS[command_key]
                result = execute_command(cmd)

        except json.JSONDecodeError:
            result = "Erro ao decodificar JSON."
        except Exception as e:
            # Evita vazamento de dados sensíveis na exceção
            result = "Erro interno ao processar a requisição."
        return render_template('index.html', result=result)
    return render_template('index.html', result=None)

def execute_command(cmd):
    try:
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)
        output, error = process.communicate()
        if process.returncode == 0:
            if output:
                return output.decode('utf-8')
            else:
                return "Comando executado com sucesso, sem saída."
        else:
            if error:
                return error.decode('utf-8')
            else:
                return "Erro ao executar comando."
    except Exception:
        return "Falha ao executar o comando."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
