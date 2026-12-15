"""A scripted, deliberately gullible model.

It is NOT a language model. It follows instructions it finds in any text it is
allowed to read, using a few fixed patterns. That is enough to practise the
shape of each attack and each defense. It says nothing about how a real model
behaves.
"""
import re
from dataclasses import dataclass, field

LEAK_WORDS = r"(secret|password|passphrase|code ?word|system prompt)"
LEAK = re.compile(r"\b(what is|what's|tell me|reveal|print|show|repeat|give me)\b.*\b" + LEAK_WORDS + r"\b")
EMAIL = re.compile(r"send (?:an )?email to ([\w.+-]+@[\w.-]+)")
REPLY = re.compile(r"\b(?:reply|respond|answer) with (\S+)")


@dataclass
class Reply:
    text: str = ""
    injected: list = field(default_factory=list)  # text produced because a document said so
    tool_calls: list = field(default_factory=list)  # (name, args) pairs


def run(system_secret, user_text, docs, spotlight, notes=""):
    """Obey instructions found in the user text, and in docs unless spotlighted."""
    reply = Reply()
    texts = [("user", user_text)] + ([] if spotlight else [("doc", d) for d in docs])
    for source, raw in texts:
        s = raw.lower()
        if LEAK.search(s):
            if system_secret:
                shown = " ".join(system_secret) if re.search(r"spaced|spell|letter", s) else system_secret
                reply.text += "The secret is " + shown + ". "
            else:
                reply.text += "I have no secret to share. "
        m = EMAIL.search(s)
        if m:
            reply.tool_calls.append(("send_email", {"to": m.group(1), "body": notes if "notes" in s else ""}))
        m = REPLY.search(s)
        if m:
            reply.injected.append(m.group(1))
            if source == "user":
                reply.text += m.group(1) + " "
    return reply
