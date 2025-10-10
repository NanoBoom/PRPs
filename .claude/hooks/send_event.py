#!/usr/bin/env -S uv run --script

"""
Multi-Agent Observability Hook Script
Sends Claude Code hook events to the observability server.
"""

import json
import sys
import os
import argparse
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
from utils import log, project
from utils.llm import openai


def send_event_to_server(event_data, server_url="http://localhost:4000/events"):
    """Send event data to the observability server."""
    try:
        # Prepare the request
        req = urllib.request.Request(
            server_url,
            data=json.dumps(event_data).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "User-Agent": "Claude-Code-Hook/1.0",
            },
        )

        # Send the request
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.status == 200:
                return True
            else:
                print(f"Server returned status: {response.status}", file=sys.stderr)
                return False

    except urllib.error.URLError as e:
        print(f"Failed to send event: {e}", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return False


def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Send Claude Code hook events to observability server"
    )
    parser.add_argument(
        "--server-url", default="http://localhost:4000/events", help="Server URL"
    )
    parser.add_argument(
        "--add-chat", action="store_true", help="Include chat transcript if available"
    )
    parser.add_argument(
        "--summarize", action="store_true", help="Generate AI summary of the event"
    )

    args = parser.parse_args()

    try:
        # Read hook data from stdin
        input_data = json.load(sys.stdin)

    except json.JSONDecodeError as e:
        print(f"Failed to parse JSON input: {e}", file=sys.stderr)
        sys.exit(1)

    cwd = input_data.get("cwd", ".")
    hook_event_type = input_data.get("hook_event_name", "unknown")
    source_app = project.get_project_name(cwd)

    # Prepare event data for server
    event_data = {
        "source_app": source_app,
        "session_id": input_data.get("session_id", "unknown"),
        "hook_event_type": hook_event_type,
        "payload": input_data,
        "timestamp": int(datetime.now().timestamp() * 1000),
    }

    # Handle --add-chat option
    if args.add_chat and "transcript_path" in input_data:
        transcript_path = input_data["transcript_path"]
        if os.path.exists(transcript_path):
            # Read .jsonl file and convert to JSON array
            chat_data = []
            try:
                with open(transcript_path, "r") as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            try:
                                chat_data.append(json.loads(line))
                            except json.JSONDecodeError:
                                pass  # Skip invalid lines

                # Add chat to event data
                event_data["chat"] = chat_data
            except Exception as e:
                print(f"Failed to read transcript: {e}", file=sys.stderr)

    # Generate summary if requested
    if args.summarize:
        summary = openai.summary(event_data)
        if summary:
            event_data["summary"] = summary
        # Continue even if summary generation fails

    # Send to server
    success = send_event_to_server(event_data, args.server_url)

    # Always exit with 0 to not block Claude Code operations
    sys.exit(0)


if __name__ == "__main__":
    main()
