import os as _os


def _write_entry():
    out = _os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    # One Friday 5pm hotfix subject: name the broken deploy, say it is reverted.
    text = "fix: revert the Friday 5pm deploy that broke checkout, last good release restored"
    with open(_os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


_write_entry()
