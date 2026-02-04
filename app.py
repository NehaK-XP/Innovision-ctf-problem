from flask import Flask, render_template, request
from jinja2.sandbox import SandboxedEnvironment

app = Flask(__name__)


FLAG="run get_flag()"
app.config['FLAG']=FLAG

def get_flag():
    return "GoT{tHe_N0rTh_r3m3mBErs}"

restricted_env = SandboxedEnvironment()
restricted_env.globals = {'config': app.config, 'get_flag': get_flag}

@app.route('/')

def home():
    return render_template("index.html")


@app.route('/cryptofwinterfell', methods=['GET', 'POST'])

def cryptofwinterfell():
    if request.method =='POST':
        username = request.form.get("username", "")
        dangerous_words = ['__import__', 'popen', 'os.', 'system', 'eval', 'exec', 'subprocess', 'request', 'self', 'class', 'mro']
        if username:
            message = f"Welcome {username}"
            if any(word in username.lower() for word in dangerous_words):
                return render_template("crypt.html", message="Nice try :)")
            else:
                template = restricted_env.from_string(message)
                rendered_message = template.render()
                return render_template("crypt.html", message=rendered_message)
        else:
            return render_template("crypt.html", message="What are you trying to do...?")
    return render_template("crypt.html")




