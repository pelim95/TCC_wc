from typing import Optional

import typer

from .operation import get_bytes, get_lines, get_words, get_characters

app = typer.Typer(name="ccwc", add_completion=False, help="This is a wc tool from TheCodeChallenge.fyi")


@app.command()
def wc(
        file: Optional[str] = typer.Argument(
            None,
            help="File Path"
        ),
        c: bool = typer.Option(False, "-c", help="Return bytes in the file"),
        l: bool = typer.Option(False, "-l", help="Return lines in the file"),
        w: bool = typer.Option(False, "-w", help="Return words in the file"),
        m: bool = typer.Option(False, "-m", help="Return characters in the file"),
):
    file = file or "test.txt"
    if c:
        print(f"{get_bytes(file)} {file}")
    elif l:
        print(f"{get_lines(file)} {file}")
    elif w:
        print(f"{get_words(file)} {file}")
    elif m:
        print(f"{get_characters(file)} {file}")
    else:
        print(f"{get_lines(file)} {get_words(file)} {get_bytes(file)} {file}")
