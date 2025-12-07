# Spotify constricted

A simple spotify wrapped imitator, in Python.


# Installation

I recommend [using a virtual environment](https://www.howtogeek.com/start-project-python-virtual-environments/) to keep
everything neat and tidy. Your method may be different, but for me, that’s:

```
python -m venv myenv
. ./myenv/bin/activate
```

Using a virtual environment makes it easy to install the required library locally:

```
pip install spotipy
```


# Usage

The program prints markdown format to standard output, so you’ll probably want
to redirect that to a file, e.g.:

```
python spotcon.py > spotcon.md
```

Once you have it in a file, you can use your favourite Markdown viewer or convert it to HTML using pandoc, e.g.:

```
pandoc -s -f markdown -t html5 -o spotcon.html spotcon.md -c style.css
```
