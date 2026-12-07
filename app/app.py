"""Gradio application for CMWhisper."""

from functools import lru_cache

import gradio as gr

from cmwhisper.inference import ASREngine


@lru_cache(maxsize=1)
def get_engine() -> ASREngine:
    """Load the ASR engine when first requested."""
    return ASREngine()


def transcribe(audio_path: str | None) -> str:
    """Handle transcription requests."""
    if audio_path is None:
        raise gr.Error("Please record or upload audio.")

    return get_engine().transcribe(audio_path)


def create_app() -> gr.Blocks:
    """Build the Gradio user interface."""
    with gr.Blocks(title="CMWhisper") as demo:
        gr.Markdown("# CMWhisper")
        gr.Markdown("Bangla-English Code-Mixed Automatic Speech Recognition")

        audio = gr.Audio(
            sources=["upload", "microphone"],
            type="filepath",
            label="Input Audio",
        )

        output = gr.Textbox(
            label="Transcription",
            lines=6,
        )

        with gr.Row():
            submit = gr.Button("Transcribe", variant="primary")
            gr.ClearButton([audio, output])

        submit.click(
            fn=transcribe,
            inputs=audio,
            outputs=output,
        )

    return demo


if __name__ == "__main__":
    create_app().launch()
