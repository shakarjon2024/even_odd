from flask import Flask, render_template

app = Flask(__name__)


@app.route('/even-odd')
def even_odd():
    num = 10
    result = "Even" if num % 2 == 0 else "Odd"
    return render_template('even_odd',num=num, result=result)



if __name__ == '__main__':
    app.run(debug=True)
