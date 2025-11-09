import os
from sentiment import Twitter
from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/results', methods=['GET', 'POST'])
def results():

    if request.method == "GET":
        return redirect(url_for('index'))

    # Creating a Twitter instance and scraping the tweets
    csv_path = os.path.join(os.getcwd(), "tweet.csv")
    twitter = Twitter(csv_path)

    # Performing sentiment analysis on the tweets
    df = twitter.twitter_sentiment()

    # Generating plot of dataframe
    plot_html = twitter.create_sentiment_plot(df)

    context = dict(
        plot_html=plot_html,
        data=df.to_dict('records')
    )

    return render_template('results.html', **context)


if __name__ == "__main__":
    app.run(debug=True)
