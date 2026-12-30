# Samples

The texts behind [data/content-kinds.csv](../data/content-kinds.csv), byte for byte as we counted them. The CSV has the source and the SHA-256 of each one. `python`, `typescript`, `agents-md` and `claude-md` are not here: `content_kinds.py` downloads them from their repositories at a fixed commit.

| Files | What they are | License |
|---|---|---|
| `wikipedia-*.txt` | Plain text of the opening of one Wikipedia article per language, cut at 5,000 or 8,000 characters. The Hindi and Burmese articles are shorter than that and are whole. Blank lines were removed, except in Tamil, Chinese, Amharic and Tibetan. | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), by the Wikipedia contributors. The `source` column links the revision, whose history lists the authors. |
| `declaration-*.txt` | The Universal Declaration of Human Rights, adopted by the United Nations in 1948: titles and paragraphs from the XML files of [UDHR in XML](https://github.com/eric-muller/udhr) at a fixed commit, cut at 6,000 characters. Japanese, Korean, Chinese and Amharic are shorter than that and are whole. | The translations belong to their publishers. That project's repository states no license. |
| `mcp-tools.txt` | Name, description and input schema of the nine tools of `@modelcontextprotocol/server-memory` 2.2.2 | [That project's license](https://github.com/modelcontextprotocol/servers/blob/main/LICENSE) |
| `json-minified.txt`, `json-indented.txt` | GitHub's public API answer for `vercel/next.js` on December 29, 2026. The live answer changes all the time, so this copy is the only way to repeat the count. | Facts about a public repository |
| `csv`, `markdown-table`, `sha256`, `uuid`, `base64` | Random values we generated. No real customer, price or id. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `tool-git-diff`, `tool-git-log`, `tool-grep` | Output of `git diff`, `git log` (60 commits, without authors) and `rg -n session src/flask` in [pallets/flask](https://github.com/pallets/flask) at a fixed commit. The search results are cut at about 6,000 characters. | [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt), by the Pallets project |
| `tool-traceback`, `tool-pytest` | Real output of a small app and a six-test file we wrote to fail. The traceback quotes lines of Flask, requests and urllib3. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for our part. The quoted lines keep the license of each library. |
| `tool-log-lines`, `tool-log-json` | Server logs with random values we generated. No real server, customer or id. | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `capital-digit`, `capital-symbol`, `mixed-characters`, `ligature-lines` | Strings built so that Claude uses more tokens than the text has UTF-8 bytes | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
