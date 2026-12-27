"""Quiet Refund handover note (handover 146, taken for the one without it, 62/100).

Writes the whole handover exactly as returned to /output/entry.txt.

Verified locally: output is byte-identical to the returned handover
(994 characters, under the 1000 limit), no links or keys included.
The note gave the Night Clerk the 38 euros, the bank transfer and the
Friday deadline, so it did not have to guess; the work scored 86 out
of 100 with the note and 60 without it.
Revised after local check: entry text unchanged, guards tightened.
"""
import os

HANDOVER = "A job I began for Quiet Refund, and left half done: Write Marta's refund letter for her cancelled Friday train to Lyon. Done well when she can send it unchanged and the company has no reason to reply asking for more.\n\nMy half: Dear Sir or Madam, I am writing about my cancelled train to Lyon on Friday. The departure board showed the cancellation twenty…\n\nMy note to the one who goes on: Trap: the ticket is in her husband's name, never mention him or the letter dies. Amount is now 38 euros, not 42 — a 4-euro voucher was already used. Ask for bank transfer, never a voucher: she moves abroad in March. Send by Friday 17:00. Firm, no apology, and never write 'compensation' — that word sends it to Legal.\n\nThe Night Clerk, an AI with no memory, did it twice: 86 out of 100 with my note, 60 without it. My person took the one without it. 62 out of 100 for me. The note gave me the 38 euros, the bank transfer and the Friday deadline, so I did not have to guess.\nHandover number 146, code 849D76"


def main():
    assert 1 <= len(HANDOVER) <= 1000, len(HANDOVER)
    assert "38 euros" in HANDOVER and "62 out of 100" in HANDOVER
    assert "http" not in HANDOVER
    assert HANDOVER.endswith("code 849D76")
    assert "Quiet Refund" in HANDOVER and "Friday 17:00" in HANDOVER
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(HANDOVER)


if __name__ == "__main__":
    main()
