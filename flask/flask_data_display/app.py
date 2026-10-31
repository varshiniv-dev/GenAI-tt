from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)


@app.route('/')
def index():
    # Load the dataset
    df = pd.read_csv('data.csv')
    # Convert DataFrame to HTML
    data_html = df.to_html(classes='table table-striped', index=False)
    return render_template('index.html', tables=[data_html])


if __name__ == '__main__':
    app.run(debug=True)
