import tkinter as tk
import nltk
nltk.download("punkt_tab", force=True)
from textblob import TextBlob
from newspaper import Article

def summarize():
    url = utext.get('1.0', "end").strip()
    article = Article(url)

    article.download()
    article.parse()
    article.nlp()

    title.config(state='normal')
    author.config(state='normal')
    publication.config(state='normal')
    summary.config(state='normal')
    sentiment.config(state='normal')

    title.delete('1.0', 'end')
    title.insert('1.0', article.title)

    author.delete('1.0', 'end')
    author.insert('1.0', article.authors)

    publication.delete('1.0', 'end')
    publication.insert('1.0', article.publish_date)

    summary.delete('1.0', 'end')
    summary.insert('1.0', article.summary)

    analysis = TextBlob(article.text)
    sentiment.delete('1.0', 'end')
    sentiment.insert('1.0',
        f'Polarity: {analysis.polarity}, '
        f'Sentiment: {"positive" if analysis.polarity > 0 else "negative" if analysis.polarity < 0 else "neutral"}'
    )

    title.config(state='disabled')
    author.config(state='disabled')
    publication.config(state='disabled')
    summary.config(state='disabled')
    sentiment.config(state='disabled')


root = tk.Tk()
root.title("News Article Summarizer")
root.geometry('1200x700')

# Title
tlabel = tk.Label(root, text="Title")
tlabel.grid(row=0, column=0, sticky="w")
title = tk.Text(root, height=1, width=140, bg='#dddddd', state='disabled')
title.grid(row=0, column=1)

# Author
alabel = tk.Label(root, text="Author")
alabel.grid(row=1, column=0, sticky="w")
author = tk.Text(root, height=1, width=140, bg='#dddddd', state='disabled')
author.grid(row=1, column=1)

# Publication Date
plabel = tk.Label(root, text="Publication Date")
plabel.grid(row=2, column=0, sticky="w")
publication = tk.Text(root, height=1, width=140, bg='#dddddd', state='disabled')
publication.grid(row=2, column=1)

# Summary
slabel = tk.Label(root, text="Summary")
slabel.grid(row=3, column=0, sticky="nw")
summary = tk.Text(root, height=10, width=140, bg='#dddddd', state='disabled')
summary.grid(row=3, column=1)

# Sentiment Analysis
salabel = tk.Label(root, text="Sentiment Analysis")
salabel.grid(row=4, column=0, sticky="nw")
sentiment = tk.Text(root, height=5, width=140, bg='#dddddd', state='disabled')
sentiment.grid(row=4, column=1)

# URL
ulabel = tk.Label(root, text="URL")
ulabel.grid(row=5, column=0, sticky="w")
utext = tk.Text(root, height=1, width=140)
utext.grid(row=5, column=1)

# Summarize Button
btn = tk.Button(root, text="Summarize", command=summarize)
btn.grid(row=6, column=1, pady=10)

root.mainloop()

