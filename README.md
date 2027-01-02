# The token tax

The same text costs a different number of tokens in each LLM, and the gap grows outside English. Here are the counts for one EU law in its 24 official languages, in eight tokenizers, plus a one-file script to count your own text.

German takes 2.15 times as many tokens on Claude as on OpenAI's tokenizer. Spanish takes 1.82 times, Portuguese 1.80 and English 1.56. English is the cheapest of the 24 languages in all eight tokenizers.

![Heat map: tokens to read the EU AI Act in 24 languages and eight tokenizers, with English as 1](data/chart.png)

Write-up with prices: [The token tax: one EU law, 24 languages, eight LLM tokenizers](https://valor.digital/en/research/llm-token-tax/).

## Count your own text

```sh
uv run https://raw.githubusercontent.com/ValorBrain/llm-token-tax/main/token_tax.py count prompt.en.md prompt.de.md
```

```
                  openai    google   mistral      meta  deepseek       zai      qwen    claude
prompt.en.md          17        18        17        17        17        17        17         -
prompt.de.md          27        27        26        28        30        28        30         -
second / first      1.59      1.50      1.53      1.65      1.76      1.65      1.76         -
```

With two files, the last line is the second over the first. Pass `-` to read from standard input.

The first run downloads the public tokenizer files. Your text stays on your machine, with one exception: Claude's tokenizer is not public, so if `ANTHROPIC_API_KEY` is set the script sends the text to Anthropic's [count_tokens](https://platform.claude.com/docs/en/build-with-claude/token-counting) endpoint, which is free. Without the key, that column stays empty.

No `uv`? `pip install tiktoken "tokenizers==0.21.4" "huggingface_hub<1"` and run it with Python 3.10 or later.

## The numbers

Every column compares one tokenizer with its own English count. The last one divides Claude by OpenAI on the same text.

| Language | OpenAI | Google | Mistral | Meta | DeepSeek | Z.ai | Qwen | Claude | Claude / OpenAI |
|---|---|---|---|---|---|---|---|---|---|
| German | 1.27 | 1.28 | 1.17 | 1.23 | 1.54 | 1.46 | 1.62 | 1.76 | **2.15×** |
| Dutch | 1.29 | 1.45 | 1.18 | 1.37 | 1.61 | 1.60 | 1.69 | 1.59 | **1.93×** |
| Greek | 2.03 | 2.04 | 2.22 | 1.90 | 2.68 | 2.33 | 4.92 | 2.45 | **1.88×** |
| Spanish | 1.24 | 1.22 | 1.19 | 1.21 | 1.45 | 1.38 | 1.47 | 1.45 | **1.82×** |
| Portuguese | 1.24 | 1.26 | 1.16 | 1.22 | 1.45 | 1.44 | 1.50 | 1.43 | **1.80×** |
| Finnish | 1.65 | 1.75 | 1.85 | 1.67 | 2.05 | 2.00 | 2.13 | 1.86 | **1.76×** |
| French | 1.31 | 1.31 | 1.23 | 1.29 | 1.51 | 1.47 | 1.54 | 1.43 | **1.70×** |
| Maltese | 1.93 | 2.18 | 1.97 | 2.35 | 2.41 | 2.32 | 2.31 | 2.06 | **1.66×** |
| Italian | 1.40 | 1.30 | 1.14 | 1.26 | 1.50 | 1.47 | 1.58 | 1.47 | **1.64×** |
| Estonian | 1.58 | 1.65 | 1.72 | 1.65 | 2.00 | 1.96 | 1.99 | 1.62 | **1.60×** |
| Polish | 1.65 | 1.47 | 1.86 | 1.32 | 1.71 | 1.71 | 1.82 | 1.69 | **1.60×** |
| Irish | 1.99 | 2.21 | 2.15 | 2.22 | 2.54 | 2.50 | 2.48 | 2.03 | **1.59×** |
| Slovenian | 1.46 | 1.51 | 1.62 | 1.54 | 1.82 | 1.80 | 1.82 | 1.48 | **1.58×** |
| Croatian | 1.53 | 1.50 | 1.63 | 1.60 | 1.91 | 1.90 | 1.92 | 1.53 | **1.56×** |
| English | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | **1.56×** |
| Lithuanian | 1.69 | 1.67 | 1.70 | 1.60 | 2.03 | 2.07 | 2.09 | 1.68 | **1.55×** |
| Danish | 1.50 | 1.54 | 1.58 | 1.51 | 1.75 | 1.68 | 1.74 | 1.48 | **1.54×** |
| Swedish | 1.46 | 1.46 | 1.53 | 1.37 | 1.67 | 1.61 | 1.67 | 1.40 | **1.51×** |
| Romanian | 1.60 | 1.53 | 1.64 | 1.40 | 1.87 | 1.72 | 1.85 | 1.53 | **1.49×** |
| Latvian | 1.75 | 1.80 | 1.72 | 1.63 | 2.15 | 2.19 | 2.20 | 1.65 | **1.48×** |
| Slovak | 1.67 | 1.57 | 1.77 | 1.51 | 1.95 | 1.99 | 2.15 | 1.57 | **1.47×** |
| Czech | 1.57 | 1.48 | 1.70 | 1.42 | 1.72 | 1.78 | 2.13 | 1.42 | **1.41×** |
| Hungarian | 1.92 | 1.74 | 1.94 | 1.58 | 2.21 | 2.07 | 2.35 | 1.70 | **1.38×** |
| Bulgarian | 1.72 | 1.59 | 1.65 | 1.48 | 1.98 | 1.80 | 2.19 | 1.33 | **1.21×** |

Raw counts: [data/languages.csv](data/languages.csv) and [data/languages.json](data/languages.json).

| Column | Tokenizer |
|---|---|
| OpenAI | `o200k_base`, used from GPT-4o to GPT-5. OpenAI has not published the one in GPT-6; [an independent test](https://github.com/openai/tiktoken/issues/608) found identical counts. |
| Google | Gemma 4. The Gemini tokenizer is not public and may count differently. |
| Mistral | Mistral Large 4 |
| Meta | Muse Glimmer 1.5, the same as Llama 4 |
| DeepSeek | DeepSeek V4.1 |
| Z.ai | GLM 5.3 |
| Qwen | Qwen 3 |
| Claude | The tokenizer that arrived with Claude Opus 4.7, measured on Claude Haiku 5.5 |

## Code, JSON, ids, tool output and 11 more languages

The law is prose. We also counted 45 short samples: 12 kinds of content an agent reads, seven kinds of tool output, 11 languages outside the EU in two texts each (a Wikipedia article and the Universal Declaration of Human Rights), and four strings built to be bad. Characters per token, so a lower number means more tokens:

| Sample | Claude | OpenAI | Google | Qwen |
|---|---|---|---|---|
| Python source | 3.11 | 4.65 | 4.06 | 4.66 |
| `CLAUDE.md` of a small repo | 2.64 | 4.20 | 3.97 | 4.22 |
| JSON from an API, minified | 2.32 | 3.68 | 2.89 | 3.41 |
| CSV with dates and amounts | 1.71 | 1.99 | 1.19 | 1.23 |
| UUIDs | 1.36 | 1.55 | 1.10 | 1.13 |
| Hindi, Wikipedia article | 1.42 | 2.95 | 3.54 | 1.09 |
| Japanese, Wikipedia article | 1.00 | 1.20 | 1.65 | 1.42 |

- Claude is not always the highest. On the CSV, the UUIDs and the SHA-256 hashes, Google and Qwen use more tokens than Claude does.
- Claude can use more tokens than the text has UTF-8 bytes. One ligature (`ﬃ`) per line, 400 times, is 1,600 bytes and 2,400 tokens. If someone else can write the text, count it.

Tool output is what an agent pastes back into its own context:

![Bar chart: Claude tokens for each OpenAI token on seven tool outputs, from 1.95 on a git diff to 1.23 on a git log. On JSON logs, text logs and the git log, Gemma 4 uses more than Claude](data/tool-output.png)

| Sample | Claude | OpenAI | Google | Qwen | Claude tokens for each OpenAI token |
|---|---|---|---|---|---|
| Git diff | 1.97 | 3.83 | 2.94 | 3.73 | 1.95 |
| Python traceback | 2.05 | 3.83 | 2.96 | 3.46 | 1.87 |
| pytest output, four failures | 2.12 | 3.71 | 3.11 | 3.48 | 1.75 |
| Search results, `path:line:text` | 2.64 | 3.79 | 3.12 | 3.52 | 1.44 |
| JSON logs with request, trace and span ids | 1.96 | 2.55 | 1.86 | 1.97 | 1.30 |
| Log lines with timestamp and request id | 1.61 | 2.01 | 1.41 | 1.48 | 1.25 |
| Git log with full commit hashes | 1.77 | 2.19 | 1.49 | 1.50 | 1.23 |

- Logs and hashes are short on characters per token in every tokenizer here. On the plain log lines and the git log, Google and Qwen use more tokens than Claude. On the JSON logs, Google does too.
- The diff, the traceback and the pytest output are close to 4 characters per token on OpenAI and close to 2 on Claude. An estimate of characters ÷ 4 that works on OpenAI gives about half of the Claude count.

All 45 samples in eight tokenizers, plus OpenAI's older `cl100k_base`: [data/content-kinds.csv](data/content-kinds.csv). The texts are in [samples/](samples/), except four source files that the script downloads at a fixed commit. To count them again and compare with the CSV:

```sh
git clone https://github.com/ValorBrain/llm-token-tax && cd llm-token-tax
uv run content_kinds.py
```

What to do with these numbers in a context budget: [Characters ÷ 4 undercounts Claude tokens](https://docs.valorbrain.com.br/en/docs/guides/characters-per-token-claude?utm_source=github&utm_medium=community&utm_campaign=llm-token-tax).

## JSON, YAML, CSV, XML and TOON

[TOON](https://github.com/toon-format/toon) writes JSON data as indented tables to save tokens. Its benchmark counts with OpenAI's tokenizer only, so we took the eight datasets it uses, kept fewer rows, and counted every format in the same eight tokenizers.

On nested data the answer changes with the model. For the orders and the config file, minified JSON is the shorter one in seven tokenizers and TOON is the shorter one on Claude.

Tokens in TOON compared with the same data in JSON (minus means TOON uses fewer):

| Dataset | Claude, minified JSON | OpenAI, minified JSON | Google, minified JSON | Qwen, minified JSON | Claude, indented JSON | OpenAI, indented JSON |
|---|---|---|---|---|---|---|
| Employees | −41% | −37% | −29% | −32% | −57% | −61% |
| Daily metrics | −54% | −36% | −26% | −27% | −68% | −59% |
| GitHub repositories | −33% | −23% | −18% | −17% | −45% | −42% |
| Feature flags | −48% | −33% | −26% | −23% | −59% | −54% |
| Contacts with address and plan | −41% | −42% | −37% | −39% | −58% | −66% |
| Orders with items | **−10%** | +5% | +6% | +5% | −34% | −34% |
| One config file | **−5%** | +6% | +14% | +7% | −33% | −35% |
| Event logs, some with a nested error | +6% | +20% | +19% | +18% | −18% | −15% |

- Minified JSON saves less on Claude. Removing the indentation takes off 18% to 30% of the tokens there, and 24% to 41% on OpenAI.
- YAML and minified JSON are close on Claude, from 1% fewer tokens in YAML to 12% more. On OpenAI, YAML takes 15% to 27% more.
- The five datasets that fit a table are shorter in TOON than in JSON in all eight tokenizers. Three of them also fit in a CSV, and CSV is the shortest of all: TOON takes 1% to 9% more.
- The event logs, where 65 of the 150 rows carry an extra object, are shorter in minified JSON in all eight.

These are token counts. We did not test whether a model answers better or worse from each format. TOON's README has [its own accuracy benchmark](https://github.com/toon-format/toon#benchmarks).

All 43 counts: [data/formats.csv](data/formats.csv). The texts come from TOON's own generators and encoders at a fixed commit. [format_samples.ts](format_samples.ts) writes them again and checks each one against the SHA-256 in the CSV; the commands are at the top of the file.

## How we counted

The text is [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), the EU AI Act, which has the same legal force in every language. We took it from the EU Publications Office, removed the HTML and collapsed the whitespace. The English version has 90,483 words.

The open tokenizers ran locally. For Claude, we sent the text in blocks of 20,000 words, read the input tokens billed and subtracted what an empty message costs.

The first 38 samples were counted on December 28 and 29, 2026. For Claude we sent each one twice to Claude Haiku 5.5 through Claude Code, read the input tokens it reported and subtracted the same prompt without the sample. Both runs gave the same number.

The seven tool outputs were counted on December 30. That day the prompt without the sample changed size between calls, by 860 tokens, so we measured it before and after each sample, read every sample at least three times and kept the number that came back three times.

The 43 data format texts were counted on January 2, 2027, with the empty prompt measured before and after each one. When it moved in between, we threw the reading away. A second count of every text gave the same numbers.

To run the law again:

```sh
uv run token_tax.py fetch    # 24 files into texts/
uv run token_tax.py study    # languages.csv
uv run token_tax.py table languages.csv
```

## What this does not tell you

- One law is not every text. On Portuguese chat messages, tables and code, the distance between Claude and OpenAI went from 31% to 82%.
- Each of the 45 samples is one short text, and another one gives another number. Between the Wikipedia article and the Universal Declaration, Claude's characters per token changed by less than 8% in ten of the 11 languages, and by 19% in Amharic (0.78 and 0.63). That Amharic text puts the old separator `፡` between words. With spaces in its place, it gives 0.81.
- Tokens are not quality. A model that uses more of them can still be the cheaper one per correct answer.
- Tokens are not price either. Multiply by the price of the model you use.

## Found a mistake?

Open an issue with the file and the tokenizer, or send a pull request with a new column. Counts for another tokenizer are welcome if they come with the command that produced them.

## License

Code under [MIT](LICENSE). Data and charts under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credited to "Valor Digital, The token tax, December 2026". The law itself is published by the European Union and is not in this repository. The texts in `samples/` keep their own licenses, listed in [samples/README.md](samples/README.md).

Made by [Valor Digital](https://valor.digital/en/), the company behind [ValorBrain](https://valorbrain.si/), a shared memory for people and AI agents.
