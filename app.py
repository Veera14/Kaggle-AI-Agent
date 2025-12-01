import os
import json
from uuid import uuid4
from typing import List, Dict, Any, Tuple

import gradio as gr
from loguru import logger
from project.main_agent import run_agent


# Import the unified multi-agent entrypoint.
# Your repository must provide: project/main_agent.py with a run_agent(user_input: str)
from project.main_agent import run_agent

LOG_FILE = "spaces_app.log"

# Configure loguru for JSON structured logging
logger.remove()
logger.add(
    LOG_FILE,
    rotation="1 MB",
    enqueue=True,
    serialize=True,  # write JSON lines
    backtrace=False,
    diagnose=False,
)


def log_interaction(
    session_id: str,
    user_input: str,
    agent_output: Any,
    history_len: int,
) -> None:
    """Log a single interaction as JSON using loguru."""
    record = {
        "event": "interaction",
        "session_id": session_id,
        "user_input": user_input,
        "agent_output": agent_output,
        "history_len": history_len,
    }
    logger.info(record)


def read_log_tail(path: str, max_lines: int = 50) -> str:
    """Return the last N lines from the log file as a string."""
    if not os.path.exists(path):
        return "No logs yet."
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
    except Exception as e:
        return f"Error reading logs: {e}"
    tail = lines[-max_lines:]
    return "".join(tail) if tail else "Log file is empty."


def format_history_markdown(history: List[Dict[str, str]]) -> str:
    """Render conversation history as simple markdown (no bubble UI)."""
    if not history:
        return "### Conversation\n_No messages yet. Start by typing below._"
    md_lines = ["### Conversation"]
    for turn in history:
        role = turn.get("role", "user")
        content = turn.get("content", "")
        if role == "user":
            prefix = "**You:**"
        else:
            prefix = "**Agent:**"
        md_lines.append(f"{prefix} {content}")
    return "\n\n".join(md_lines)


def chat_fn(
    user_input: str,
    history: List[Dict[str, str]] = None,
    session_id: str = "",
) -> Tuple[str, List[Dict[str, str]], str, str, str]:
    """Main Gradio callback that calls run_agent and updates UI + logs."""
    history = history or []
    if not session_id:
        session_id = str(uuid4())

    if not user_input.strip():
        md = format_history_markdown(history)
        logs = read_log_tail(LOG_FILE)
        return md, history, session_id, logs, ""

    history.append({"role": "user", "content": user_input})

    try:
        agent_output = run_agent(user_input)
    except Exception as e:
        agent_output = f"Backend error: {e}"

    if isinstance(agent_output, (dict, list)):
        pretty = json.dumps(agent_output, indent=2, ensure_ascii=False)
    else:
        pretty = str(agent_output)

    history.append({"role": "assistant", "content": pretty})

    log_interaction(
        session_id=session_id,
        user_input=user_input,
        agent_output=agent_output,
        history_len=len(history),
    )

    md = format_history_markdown(history)
    logs = read_log_tail(LOG_FILE)

    return md, history, session_id, logs, ""


def clear_fn() -> Tuple[str, List[Dict[str, str]], str, str, str]:
    """Clear conversation and (optionally) keep logs."""
    history: List[Dict[str, str]] = []
    session_id = str(uuid4())
    md = format_history_markdown(history)
    logs = read_log_tail(LOG_FILE)
    return md, history, session_id, logs, ""


with gr.Blocks(title="Multi-Agent Chat – Kaggle AI Agent") as demo:
    gr.Markdown(
        """
        # 🤖 Multi-Agent Chat
        This Space connects to your multi-agent system via `run_agent(user_input)`.

        - Type a message below to interact.
        - Conversation is rendered as Markdown (no chat bubbles).
        - Logs are recorded to `spaces_app.log` and visible in the Logs panel.
        """
    )

    state_history = gr.State([])
    state_session_id = gr.State("")

    with gr.Row():
        with gr.Column(scale=3):
            conversation_md = gr.Markdown(
                value="### Conversation\n_No messages yet. Start by typing below._",
                label="Conversation",
            )

            user_input = gr.Textbox(
                label="Your message",
                placeholder="Describe your situation or ask something...",
                lines=3,
                show_label=True,
            )

            with gr.Row():
                send_btn = gr.Button("Send", variant="primary")
                clear_btn = gr.Button("Clear Conversation")

        with gr.Column(scale=2):
            with gr.Accordion("📜 Logs (JSON, latest up to 50 lines)", open=False):
                logs_box = gr.Textbox(
                    label="spaces_app.log tail",
                    value="No logs yet.",
                    lines=20,
                    interactive=False,
                    show_label=True,
                )

    send_btn.click(
        fn=chat_fn,
        inputs=[user_input, state_history, state_session_id],
        outputs=[conversation_md, state_history, state_session_id, logs_box, user_input],
    )

    clear_btn.click(
        fn=clear_fn,
        inputs=[],
        outputs=[conversation_md, state_history, state_session_id, logs_box, user_input],
    )

demo.launch(server_name="0.0.0.0", server_port=7860)
