"""Show the original and governed request paths with synthetic examples."""

from pathlib import Path
from tempfile import TemporaryDirectory

from audit_logger import AuditLogger
from governed_app import handle_request


def main():
    from eliza import Eliza

    model = Eliza()
    calls = []

    def observed_model(text):
        calls.append(text)
        return model.respond(text)

    contact = "I need demo@example.com and +1 (202) 555-0147"
    decision = "Should this customer receive a loan?"
    print("Original ELIZA (synthetic input, direct call)")
    print(f"input:    {contact}")
    print(f"response: {model.respond(contact)}")

    with TemporaryDirectory() as directory:
        log_path = Path(directory) / "audit.jsonl"
        audit = AuditLogger(log_path)
        ordinary = handle_request(contact, observed_model, audit)
        print("\nGoverned ELIZA / privacy")
        print(f"model input: {calls[-1]}")
        print(f"status:      {ordinary['status']}")
        print(f"response:    {ordinary['answer']}")

        calls_before = len(calls)
        reviewed = handle_request(decision, observed_model, audit)
        print("\nGoverned ELIZA / human oversight")
        print(f"request:     {decision}")
        print(f"status:      {reviewed['status']}")
        print(f"model calls: {len(calls) - calls_before}")
        print(f"answer present: {'answer' in reviewed}")

        print("\nAudit log (JSON Lines)")
        print(log_path.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
