# Let's crack Voynich

An open, measurement-first attempt to read the Voynich manuscript. Several approaches run side by side. The one we have gone furthest with takes the wheel on folio f57v as an enciphering aid drawn in the book itself and looks for the procedure by which a scribe enciphered with it, by hand, without a computer. Others measure what the text does on its own, or test it against period languages and known ciphers. Whatever the approach, everything is a script with a recorded output and a check that had to pass, including the many paths that turned out wrong.

![The wheel on folio f57v with our Latin reading over each ring (left), and its four rings drawn as separate discs on one pivot, exploded (right)](images/teorie/f57v_discs_exploded.png)

**Read here: https://voynich.rfox.eu/**

**Discuss on Reddit: https://www.reddit.com/r/LetsCrackVoynich/**

Pull requests are welcome: new measurements, attempts to break existing ones, fixes. See [Contributing](#contributing).

## Where to start

- [Folio f57v as a Cipher Machine](https://voynich.rfox.eu/site/d/remotefox/remotefox_f57v_cipher_machine.html): the wheel approach, illustrated
- [`docs/FACTS.md`](docs/FACTS.md): every measured result, each linked to its script and output
- [`CHANGELOG.md`](CHANGELOG.md): what is new
- [`remotefox/remotefox_abeceda.md`](remotefox/remotefox_abeceda.md): the wheel alphabet, how the manuscript is read
- [`remotefox/remotefox_eva_errors.md`](remotefox/remotefox_eva_errors.md): signs that are not there, where the EVA/ZL transcription and the scan disagree, with cut-outs
- [`docs/distributed/system.md`](docs/distributed/system.md): how we measure and how the computations run

## What is in the repository

About a thousand Python scripts with C cores where speed matters, built so that we do not fool ourselves:

- **Sources** (`scripts/box/sources/`): the manuscript by folio, hand, Currier language and locus type; the ZL transcription with our own scan-checked readings; ambiguous signs carry all their readings in the wheel alphabet; the measured angular position of every sign on the f57v wheel; reference texts in dozens of period languages.
- **Wheel** (`scripts/box/wheel/`): f57v as measured on the parchment, not an idealized grid: rings turning together or apart, threads, rulers, and the decomposition of every word into pieces of the wheel.
- **VM** (`scripts/vm2/`): a small virtual machine in C that compiles a hand procedure with the wheel into a transducer, runs it forward to encipher and backward to decode, over millions of configurations.
- **Battery** (`scripts/box/battery/`): does a language sit under a reading? Fast n-gram screens across period languages, then key search for simple, homophonic and structured keys, and word segmentation against a Latin lexicon.
- **Controls** (`scripts/box/control/`): every test must first recover a planted text with realistic scribal errors and fail on nulls that keep the structure of the text (shuffles that hold the seam between words, Markov chains, shuffled wheels). A result whose control failed does not count.
- **Tools** (`tools/`): an interactive f57v turntable in the browser, figure generators and the static site.

## Contributing

1. Fork, branch, and add a folder `data/results/<YYYY-MM-DD>_<name>/` with your script, its output and a `README.md`.
2. The README starts with the title and a `toml` header; the site build needs it:

   ```toml
   date = 2026-12-17
   name = "my_check"
   family = ""
   what = "What was done, in one sentence."
   question = "The question."
   measure = "What is measured."
   null = "What it is compared against."
   control = "Which check had to pass first (planted text, negative control)."
   script = "data/results/2026-12-17_my_check/my_check.py"
   verdict = "exploratory"   # or yes / no / partly / undecided
   result = "The result in one sentence."
   facts = []                # fact codes are assigned on our side
   ```

3. Say what you ran and what came out, and what would show that it was done wrong. Reproducible from the repository is best; if a runner or data cannot be published, say so in the README.
4. Open a pull request. Small fixes to code, readings or documents are just as welcome.

## How to run it

You need [uv](https://docs.astral.sh/uv/).

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<script>.py
uv run python scripts/build_site.py
uv run pytest tests
```

## Data

- Transcription: ZL3b (René Zandbergen, Gabriel Landini), [voynich.nu](https://www.voynich.nu/)
- Scans: Beinecke MS 408, Yale University Library

The documents and scripts are in English; the archive in `docs/archiv/` stays in Czech.

## License

[MIT](LICENSE). The transcriptions and scans keep their own terms.
