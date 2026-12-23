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

## How we counted

The text is [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), the EU AI Act, which has the same legal force in every language. We took it from the EU Publications Office, removed the HTML and collapsed the whitespace. The English version has 90,483 words.

The open tokenizers ran locally. For Claude, we sent the text in blocks of 20,000 words, read the input tokens billed and subtracted what an empty message costs.

To run it again:

```sh
uv run token_tax.py fetch    # 24 files into texts/
uv run token_tax.py study    # languages.csv
uv run token_tax.py table languages.csv
```

## What this does not tell you

- One law is not every text. On Portuguese chat messages, tables and code, the distance between Claude and OpenAI went from 31% to 82%.
- Tokens are not quality. A model that uses more of them can still be the cheaper one per correct answer.
- Tokens are not price either. Multiply by the price of the model you use.

## Found a mistake?

Open an issue with the file and the tokenizer, or send a pull request with a new column. Counts for another tokenizer are welcome if they come with the command that produced them.

## License

Code under [MIT](LICENSE). Data and charts under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credited to "Valor Digital, The token tax, December 2026". The law itself is published by the European Union and is not in this repository.

Made by [Valor Digital](https://valor.digital/en/), the company behind [ValorBrain](https://valorbrain.si/), a shared memory for people and AI agents.
