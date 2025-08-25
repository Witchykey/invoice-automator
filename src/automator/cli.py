from __future__ import annotations
import typer
from pathlib import Path
from loguru import logger
from typing import Optional

from .pipeline import Pipeline, PipelineConfig
from .sinks import CsvSink

app = typer.Typer(help="Invoice Automator CLI")

@app.command()
def process(
    path: str = typer.Argument(..., help="PDF file or directory of PDFs"),
    out: str = typer.Option("./out/parsed.csv", help="CSV output path"),
):
    sink_obj = CsvSink(out)
    pipe = Pipeline(PipelineConfig(path="", sink=sink_obj))

    p = Path(path)
    if p.is_dir():
        files = sorted([str(x) for x in p.glob("*.pdf")])
        for f in files:
            pipe.execute_one(f)
    else:
        pipe.execute_one(str(p))

@app.command()
def watch(
    inbox: str = typer.Option("./inbox", help="Folder to watch for new PDFs"),
    out: str = typer.Option("./out/parsed.csv", help="CSV output path"),
):
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
    from time import sleep

    sink_obj = CsvSink(out)
    pipe = Pipeline(PipelineConfig(path="", sink=sink_obj))

    class PDFHandler(FileSystemEventHandler):
        def on_created(self, event):
            if event.is_directory:
                return
            if event.src_path.lower().endswith(".pdf"):
                logger.info(f"New PDF detected: {event.src_path}")
                try:
                    pipe.execute_one(event.src_path)
                except Exception as e:
                    logger.exception(f"Failed to process {event.src_path}: {e}")

    observer = Observer()
    handler = PDFHandler()
    observer.schedule(handler, path=inbox, recursive=False)
    observer.start()
    logger.info(f"Watching folder: {inbox}")
    try:
        while True:
            sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    app()
