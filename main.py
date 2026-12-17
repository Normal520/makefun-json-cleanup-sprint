"""Write the entry text: a Node.js program that cleans up JSON records.

The JavaScript program reads a JSON array of objects from stdin, keeps the
first record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array (every field preserved) to stdout.
"""

from pathlib import Path

ENTRY = """// Read all of stdin, then parse it as a JSON array of records.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => {
  input += chunk;
});
process.stdin.on("end", () => {
  const records = JSON.parse(input);

  // One pass: index by id, keeping only the first record for each id.
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }

  // Sort numerically by id. Using < and > stays exact for
  // negative ids and large safe integers, unlike string order.
  const sorted = [...firstById.values()].sort((a, b) =>
    a.id < b.id ? -1 : a.id > b.id ? 1 : 0
  );

  process.stdout.write(JSON.stringify(sorted));
});
"""


def main() -> None:
    # The harness accepts 1-1000 characters; fail loudly rather than
    # silently writing an entry that would be rejected at the gate.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry text is {len(ENTRY)} characters, need 1-1000")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
