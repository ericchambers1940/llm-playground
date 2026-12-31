#!/usr/bin/env python3
# filepath: c:\Users\Eric\Desktop\llm-playground\scripts\review_ansible.py

import json
import os
import sys
import urllib.request
import urllib.error


def review_playbook(playbook_path: str, ollama_url: str, model: str) -> None:
    """
    Send an Ansible playbook to Ollama for a review.

    Parameters
    ----------
    playbook_path : str
        Path to the playbook file to review.
    ollama_url : str
        Base URL of the Ollama instance.
    model : str
        The model name to use for the request.
    """
    if not os.path.isfile(playbook_path):
        print(f"Error: Playbook file not found at '{playbook_path}'", file=sys.stderr)
        sys.exit(1)

    with open(playbook_path, "r", encoding="utf-8") as f:
        playbook_content = f.read()

    payload = json.dumps(
        {
            "model": model,
            "stream": False,
            "options": {"temperature": 0.1, "num_ctx": 8192},
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a senior DevOps engineer. Review the provided "
                        "Ansible playbook strictly for idempotency issues, hardcoded "
                        "secrets, blast radius, and deprecated modules. Be concise."
                    ),
                },
                {"role": "user", "content": playbook_content},
            ],
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{ollama_url.rstrip('/')}/api/chat",
        data=payload,
        headers={"Content-Type": "application/json"},
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            # Ollama returns a dict with a "message" key containing the assistant response
            if isinstance(result, dict) and "message" in result and "content" in result["message"]:
                print(result["message"]["content"])
            else:
                print(f"Unexpected response from Ollama: {result}", file=sys.stderr)
                sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Error communicating with Ollama at {ollama_url}: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # Accept a single argument – the path to the playbook.
    target_file = sys.argv[1] if len(sys.argv) > 1 else "site.yml"

    # Default to the host‑internal URL unless overridden.
    url = os.getenv("OLLAMA_URL", "http://host.docker.internal:11434")

    # Prefer MODEL_NAME (used in Jenkins) over OLLAMA_MODEL for consistency.
    model_name = os.getenv("MODEL_NAME") or os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b")

    review_playbook(target_file, url, model_name)