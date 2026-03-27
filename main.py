from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    team_name = None
    error_msg = None
    bg_color = "#ffffff"

    if request.method == 'POST':
        reg = request.form.get('registered')
        med = request.form.get('medical')
        grade = request.form.get('grade')
        section = request.form.get('section')

        if not reg or not med:
            error_msg = "🚨 Access Denied: Please complete Registration and Medical checks."
        else:
            if grade in ['8', '9']:
                if section == 'Emerald':
                    team_name = "Red Bulldogs"
                    bg_color = "#ffebee"
                else:
                    team_name = "Blue Bears"
                    bg_color = "#e3f2fd"
            
            elif grade in ['7', '10']:
                if section == 'Emerald':
                    team_name = "Green Hornets"
                    bg_color = "#e8f5e9"
                else:
                    team_name = "Yellow Tigers"
                    bg_color = "#fffde7"

    return render_template('main.html', team=team_name, error=error_msg, color=bg_color)

if __name__ == '__main__':
    print("--- Server Starting! Go to http://127.0.0.1:5000 ---")
    app.run(debug=True)