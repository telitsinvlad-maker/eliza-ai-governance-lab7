"""Entry point of the ELIZA CLI with privacy, review and audit controls."""

import argparse
import json
from uuid import uuid4

from audit_logger import AuditLogger
from human_review import PENDING_REVIEW, requires_human_review
from privacy import mask_pii


def handle_request(text, model, audit):
    request_id = str(uuid4())
    audit.log("request_received", request_id)

    masked = mask_pii(text)
    if masked != text:
        audit.log("pii_masking", request_id)
        audit.log("governance_control", request_id)

    if requires_human_review(masked):
        audit.log("human_review", request_id)
        audit.log("governance_control", request_id)
        return {
            "status": PENDING_REVIEW,
            "request_id": request_id,
            "message": "This request requires human review.",
        }

    answer = model(masked)
    audit.log("ai_response", request_id)
    return {"status": "ANSWERED", "request_id": request_id, "answer": answer}


def main():
    from eliza import Eliza

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-file", default="audit.jsonl")
    parser.add_argument("text", nargs="?", help="optional single synthetic demo request")
    args = parser.parse_args()

    eliza = Eliza()
    audit = AuditLogger(args.audit_file)
    if args.text is not None:
        print(json.dumps(handle_request(args.text, eliza.respond, audit), ensure_ascii=False))
        return

    print("ELIZA (automated chatbot). Type /quit to exit.")
    while True:
        try:
            text = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if text.strip() == "/quit":
            break
        result = handle_request(text, eliza.respond, audit)
        print(result.get("answer", result.get("message")))


if __name__ == "__main__":
    main()
