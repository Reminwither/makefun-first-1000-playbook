import os
from pathlib import Path

ENTRY_TEXT = (
    "Day 0: pick one trade with money pain — dentists, roofers, med spas — and one painful "
    "admin task: missed-call follow-up. Day 1: your agent builds a demo: it answers a "
    "sample enquiry, books it into a calendar, and drafts the follow-up texts. Record a "
    "90-second screen video. Day 2-3: agent researches 60 local firms, finds the owner's "
    "email, and sends a personal note plus the video; you approve each send. Offer: 'AI "
    "front desk, live in 48 hours, $250 setup + $99/month, first week free.' Day 4-5: agent "
    "handles replies, books calls, you close 2-3 owners on a 15-minute call. Day 6: agent "
    "installs it: calendar, scripts, FAQs from their site. Day 7: collect $250 x 4 = $1,000 "
    "by card link. Startup cost: under $40 in tools and tokens."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
