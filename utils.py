def print_table(headers, rows):
    """Pretty-print a table from list of dicts."""
    if not rows:
        print("  No records found.")
        return
    col_widths = {h: len(h) for h in headers}
    for row in rows:
        for h in headers:
            col_widths[h] = max(col_widths[h], len(str(row.get(h, ""))))
    separator = "+" + "+".join("-" * (w + 2) for w in col_widths.values()) + "+"
    header_row = "|" + "|".join(f" {h:<{col_widths[h]}} " for h in headers) + "|"
    print(separator)
    print(header_row)
    print(separator)
    for row in rows:
        print("|" + "|".join(f" {str(row.get(h,'')):<{col_widths[h]}} " for h in headers) + "|")
    print(separator)
    print(f"  {len(rows)} record(s) found.\n")


def get_input(prompt, required=True, cast=None):
    while True:
        val = input(prompt).strip()
        if not val and required:
            print("  ⚠️  This field is required.")
            continue
        if cast:
            try:
                return cast(val)
            except ValueError:
                print(f"  ⚠️  Invalid format.")
                continue
        return val


def print_header(title):
    width = 50
    print("\n" + "=" * width)
    print(f"  {title}")
    print("=" * width)