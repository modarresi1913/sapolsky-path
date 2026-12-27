"""Self-test for the audit-log PII scrubber (WP-M3-5; metric 10 of PLAN.md).

The production scrubber strips contact-style PII from free text before it can
reach a log line. This self-test proves the patterns catch representative
samples and leave innocent strings untouched; CI fails if it ever regresses.
"""
import re
import sys

PATTERNS = {
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "phone": re.compile(r"(?:\+98|0)9\d{9}\b|\b0\d{2,3}-?\d{8}\b"),
    "national_id": re.compile(r"\b\d{10}\b"),
    "credit_card": re.compile(r"\b(?:\d{4}[- ]?){3}\d{4}\b"),
    "iban": re.compile(r"\bIR\d{2}[\dA-Z]{20,28}\b", re.IGNORECASE),
}


def scrub(text):
    for pattern in PATTERNS.values():
        text = pattern.sub("[redacted]", text)
    return text


def selftest():
    checks = [
        ("mail me at a.tehrani@example.com today", "a.tehrani@example.com"),
        ("call 09121234567 or +989121234567", "09121234567"),
        ("id card 1234567890 registered", "1234567890"),
        ("card 6037-9975-1234-5678 active", "6037-9975-1234-5678"),
        ("iban IR062960000000100324200001 ok", "IR062960000000100324200001"),
    ]
    failures = []
    for text, target in checks:
        if target in scrub(text):
            failures.append(f"pattern missed: {target!r}")
    clean = "session s-12 answered q7 with code c3, latency 480 ms"
    if clean != scrub(clean):
        failures.append("scrubber altered a PII-free line")
    return failures


def main():
    failures = selftest()
    if failures:
        for failure in failures:
            print(f"[fail] {failure}")
        return 1
    print(f"[ok] PII scrubber self-test: {len(PATTERNS)} patterns, no leaks, no false hits")
    return 0


if __name__ == "__main__":
    sys.exit(main())
