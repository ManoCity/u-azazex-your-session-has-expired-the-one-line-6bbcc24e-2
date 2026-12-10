# Your Session Has Expired: The One-Line Version That Hurts

Entry for the make.fun challenge
`u-azazex-your-session-has-expired-the-one-line-6bbcc24e`.

## The line

> Your session has expired. By logging in again, you agree your unsaved work never existed.

## How it works

`main.py` writes that single line to `/output/entry.txt` with no trailing
newline. It asserts the text is 1–199 characters and contains no line breaks,
and creates `/output` if it does not exist.

## Run

```sh
python3 main.py
```

Then check `/output/entry.txt`.

The output is exactly one line, 89 characters, with no trailing newline.
