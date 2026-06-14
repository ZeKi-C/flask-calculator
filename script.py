from flask import Flask, render_template, request
import os  # 需要导入os库

app = Flask(__name__)

def add_two_numbers(a, b):
    """返回两个数的和"""
    return a + b

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        try:
            x = float(request.form['num1'])
            y = float(request.form['num2'])
            result = add_two_numbers(x, y)
        except ValueError:
            result = "请输入有效的数字"
    return render_template('index.html', result=result)

if __name__ == '__main__':
    # 本地调试用
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))