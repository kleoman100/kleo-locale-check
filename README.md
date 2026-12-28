# KLEO Locale Check

Catch missing keys and broken placeholders in JSON translations before a release. Run it offline in a browser or automate it with Python. No account, external libraries or uploads.

**[Download the browser tool](https://github.com/kleoman100/kleo-locale-check/raw/refs/heads/main/index.html)** · [Source and examples](https://github.com/kleoman100/kleo-locale-check/archive/refs/heads/main.zip) · [Report a problem](https://github.com/kleoman100/kleo-locale-check/issues/new)

## Try it in 30 seconds

1. Open the downloaded `index.html` in a modern browser. If your browser shows source, save the file as HTML first.
2. The booking example starts with four issues. Select **Correct example** to see a passing pair.
3. Choose **Clear**, then paste or open both locale files. Click **Check translations**. Download the JSON report if you want to share the paths and issue types.

| Source | Translation | Result |
| --- | --- | --- |
| `Welcome, {{name}}` | `Καλώς ήρθες, {{user}}` | Placeholder mismatch |
| `{count} nights` | `{count} νύχτες` | Pass |
| `Save` | Spaces only | Blank |

The browser uses the last occurrence of a duplicate key. Use the CLI for strict duplicate checks. Both tools check structure, not translation quality. Key paths can contain private information.

## Python CLI

Python 3.9+ · MIT · Standard library only

Run from the repository root (on Windows replace python3 with py).

    python3 check.py en.json el.json
    python3 check.py en.json broken.json
    python3 check.py en.json broken.json --json
    python3 -m unittest -v

The first pair passes. The broken sample produces

    missing /booking/cancel
    blank /booking/nights
    extra /booking/old
    placeholder /booking/welcome
    4 issue(s)

## Use in CI

Run `python3 check.py path/to/base.json path/to/translation.json` as a build step.
Exit codes are 0 for a match, 1 for differences and 2 for input errors.
JSON mode emits an array of issue/path objects on valid inputs. Errors go to stderr.

Use UTF-8 objects with nested objects and string leaves. The CLI rejects duplicate keys.
Paths use JSON Pointer escaping. Empty objects are ignored. One issue per leaf.
Placeholders like `{count}` and `{{ user.name }}` may move but must preserve name,
brace style and repetition count. Use only these simple formats. Literal braces,
ICU plurals, printf syntax and arrays are outside scope. This does not assess translation quality.

## Contributing

Please include a tiny synthetic source/target pair, expected result and regression test.
Avoid real customer data. Suggestions for additional placeholder formats are welcome.

## Did it catch a real bug?

[Share a short example](https://github.com/kleoman100/kleo-locale-check/issues/new) with your framework, the type of error and whether the result was useful. For false positives, include two minimal invented JSON snippets and the result you expected. Never post production files or credentials.
