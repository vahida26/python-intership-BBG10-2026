from flask import Flask, render_template

app = Flask(__name__)

@app.route('/profile')
def profile():
    name = "John Doe"
    age = 20
    languages = ["Python","HTML","JavaScript", "C++"]
    
    return render_template(
        'profile.html',
        name=name,
        age=age,
        languages=languages
    )

if __name__ == '__main__':
    app.run(debug=True)