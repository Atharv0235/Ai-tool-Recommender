from flask import Flask, render_template

app = Flask(__name__)


# ─── Main Routes ─────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/compare')
def compare():
    return render_template('compare.html')


# ─── Category Routes ──────────────────────────────────────────────────────────
@app.route('/category/<name>')
def category(name):
    valid_categories = {
        'ai-machine-learning',
        'business-marketing',
        'design-creativity',
        'developer-tools',
        'productivity-study',
    }
    if name not in valid_categories:
        name = 'ai-machine-learning'
    return render_template(f'categories/{name}.html')


# ─── Launch Routes ────────────────────────────────────────────────────────────
@app.route('/launches/today')
def todays_launches():
    return render_template('launches/todays-launches.html')


@app.route('/launches/popular')
def popular_this_week():
    return render_template('launches/popular-this-week.html')


# ─── Auth Routes ──────────────────────────────────────────────────────────────
@app.route('/signin')
def signin():
    return render_template('auth/signin.html')


@app.route('/signup')
def signup():
    return render_template('auth/signup.html')


# ─── Entry Point ──────────────────────────────────────────────────────────────
if __name__ == '__main__':
    app.run(debug=True)
