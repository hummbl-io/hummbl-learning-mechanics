# Paper acquisition and processing

## How to fetch the PDF

```bash
# Save locally — paper/*.pdf is gitignored
curl -L https://arxiv.org/pdf/2604.21691 -o paper/2604.21691v1.pdf
```

## Why HTML is preferred for agent consumption

Lane briefs reference https://arxiv.org/html/2604.21691 rather than the PDF
because:

1. PDF metadata can carry adversarial instructions that LLM tooling may pick
   up during text extraction (red-team Category A1 risk)
2. PDF parsing tools introduce noise (dropped figures, math LaTeX collapses,
   table structure loss)
3. arXiv HTML is canonical and updated alongside the PDF
4. Fewer surface bytes for a swarm agent to be confused by

If a lane requires PDF (e.g., for figures), download once locally, never
commit the PDF to git, and prefer `pdftotext` + manual review over agent
auto-summarization of raw PDF.

## Local extraction pattern (optional)

If we end up needing extracted text in repo for offline lane work:

```bash
# pdftotext is poppler-utils, install via choco/scoop or git-bash
pdftotext -layout paper/2604.21691v1.pdf paper/2604.21691v1.txt

# Or grab the HTML version for cleaner text
curl -L https://arxiv.org/html/2604.21691 -o paper/2604.21691v1.html
```

Note: extracted text files (`*.txt`, `*.html`) are NOT currently gitignored —
if we commit them, agents can grep them. If they contain anything suspicious
(e.g., adversarial instructions in body text), tag with a header line and
review before agents consume.
