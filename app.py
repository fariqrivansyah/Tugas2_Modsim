from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        arrival_time = float(request.form['arrival_time'])
        service_time = float(request.form['service_time'])

        if arrival_time <= 0 or service_time <= 0:
            return "Input harus bernilai positif!"

        # Perhitungan
        lamda = 1 / arrival_time
        mu = 1 / service_time
        rho = lamda / (2 * mu)
        W = 1 / (mu - lamda / 2)
        Wq = (lamda ** 2) / (2 * mu * (mu - lamda / 2))

        return render_template(
            'result.html',
            lamda=lamda,
            mu=mu,
            rho=rho,
            W=W,
            Wq=Wq
        )

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
