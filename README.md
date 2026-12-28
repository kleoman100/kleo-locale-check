# KLEO Locale Check

Catch broken translation keys and substitutions before shipping a multilingual app.
Python 3.9+ • MIT • No dependencies, network requests or API keys.

A booking page expects `{{name}}`. If the Greek copy uses `{{user}}`, the app may fail to insert the guest's name. This checker flags the affected key without printing the translated sentence.

## Try it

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

Use UTF-8 objects with nested objects and string leaves. Duplicate keys are rejected.
Paths use JSON Pointer escaping. Empty objects are ignored. One issue per leaf.
Placeholders like `{count}` and `{{ user.name }}` may move but must preserve name,
brace style and repetition count. Use only these simple formats. Literal braces,
ICU plurals, printf syntax and arrays are outside scope. This does not assess translation quality.

## Contributing

Please include a tiny synthetic source/target pair, expected result and regression test.
Avoid real customer data. Suggestions for additional placeholder formats are welcome.
