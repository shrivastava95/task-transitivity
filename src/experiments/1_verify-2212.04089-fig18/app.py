from __future__ import annotations

from pathlib import Path

import gradio as gr


ROOT = Path(__file__).resolve().parents[3]
FIGURE_PATH = ROOT / "figs" / "1_t5-ft-experiment.png"


def _format_click_log(log: list[dict[str, float]]) -> str:
    if not log:
        return "No clicks yet."

    lines = ["Recorded clicks:"]
    for i, item in enumerate(log, start=1):
        lines.append(f"{i}. x={item['x']}, y={item['y']}")
    return "\n".join(lines)


def record_click(log: list[dict[str, float]] | None, evt: gr.SelectData):
    """
    Gradio sends image selection data through SelectData. On supported versions,
    evt.index contains the clicked x/y pixel coordinates.
    """

    log = list(log or [])
    x, y = evt.index
    log.append({"x": int(x), "y": int(y)})
    return log, _format_click_log(log)


with gr.Blocks(title="Figure Click Logger") as demo:
    gr.Markdown(
        """
        # Figure Click Logger

        Click on the figure below. Each click is appended to the log with its
        pixel coordinates.
        """
    )

    state = gr.State([])
    output = gr.Textbox(label="Click log", lines=12, value="No clicks yet.")

    image = gr.Image(
        value=str(FIGURE_PATH),
        label="Figure",
        interactive=False,
        show_label=True,
        type="numpy",
    )

    image.select(
        fn=record_click,
        inputs=state,
        outputs=[state, output],
    )


if __name__ == "__main__":
    demo.launch()
