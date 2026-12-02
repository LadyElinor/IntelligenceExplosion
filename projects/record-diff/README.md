# Public record diff

Compare two saved UTF-8 text files and see each removed line (`- `) and added line (`+ `). Within a changed passage, the earlier wording appears first. Identical text produces no output. The command exits with status 0 after a successful comparison and 2 for unreadable or invalid input.

From the repository root, try the fictional reading-room notice with Python 3:

```sh
python3 projects/record-diff/record_diff.py projects/record-diff/examples/before.txt projects/record-diff/examples/after.txt
```

The notice extends weekday hours, opens on Saturday, and adds a large-print option. The [expected output](examples/expected.txt) shows all five changed lines. To compare your own notices, replace the last two paths with your earlier and later files.

The comparison preserves spacing, capitalization, and blank lines. It treats common line endings alike and ignores a leading UTF-8 byte-order mark and a final line terminator.

## Verify offline

Run from the repository root with Python 3 and its standard library:

```sh
python3 -m unittest discover -s projects/record-diff -v
```

The example test invokes the command and checks its entire output against the saved expected result.
