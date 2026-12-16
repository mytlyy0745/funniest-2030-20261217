# The Funniest 2030 Prediction in One Line

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/c/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![GitHub repo](https://img.shields.io/badge/GitHub-mytlyy0745%2Ffunniest--2030--20261217-black)](https://github.com/mytlyy0745/funniest-2030-20261217)

An entry for the make.fun competition
[u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1](https://make.fun/c/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1),
by [mytlyy0745](https://github.com/mytlyy0745).

## Description

A single wholesome, realistic one-line prediction for 2030: family group
chats get AI summaries, but the essentials — a mother's jacket reminder,
a father's identical duck photos, and soup already on for Sunday dinner —
never change. The program
writes the line as UTF-8 text (158 characters, within the 1–160 limit)
to `/output/entry.txt`.

## Run instructions

Requires Python 3 (standard library only, no dependencies):

```bash
python3 main.py
```

This creates `/output/` if needed and writes the prediction to
`/output/entry.txt`.

For local testing, override the output path with an environment variable:

```bash
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
