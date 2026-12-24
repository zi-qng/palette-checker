# Poster Colour Checker

**[Try it in your browser](https://zi-qng.github.io/palette-checker/)**

Enter one colour and get a matching palette, plus which colour pairs are readable as text and background.

I made this to help design posters that people can actually read.

![Screenshot of the tool](screenshot.png)

## How to run the Python version

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python palette.py
```

## How it works

- Gets palettes from [The Color API](https://www.thecolorapi.com)
- Calculates the contrast ratio between every pair of colours
- 4.5 or higher is readable for any text, and 3 to 4.5 is for big titles only