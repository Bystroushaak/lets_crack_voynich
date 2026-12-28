# System: how we measure and how it runs

The system has two parts. **Deciphering** is the main one: wheel machines from f57v, built from a grammar of human operations, read the manuscript in the wheel alphabet, and we look for which of them reads it as a language better than the null. It runs in the pool as task families, and every family has a check with a planted text. **Text description** is older and still in use: one set of measures over several forms of the corpus, with which anything can be compared with anything (a piece of the manuscript, a machine, a real language). The conditions of the sieve of machines came out of the description. Measuring makes sense only as a narrowing of brute force; the goal is to read the manuscript (RemoteFox 19 Oct).

What the crackers measure and what came out is on the page [Bruteforcer](bruteforcer.md); this page says how we measure and how the pool runs. The agreements of 13 Oct, by which the first cracker came about, are in the [archive](../archiv/lamac_design_2026-10-15.md).

## Deciphering chain

1. **[Reading the manuscript by the canon](#reading-the-manuscript).** The ZL3b transcription is never read as bare EVA: a word is composed of wheel steps and every word carries all its readings as alternatives.
2. **[Machine from the grammar](#grammar-of-machines).** A wheel program (input, move or edit of a piece, output), a turning rule, a unit of the plaintext, a key and a scribe. What RemoteFox said about the mechanism is fixed; what the agent or the code added is a search axis, not a fixed choice.
3. **[Family in the pool](#task-families).** One idea about enciphering and a tool that goes through all of it: brute force by programs, sieve of machines, skeleton of the wheel with a state, soft solver. Jobs are pieces of up to an hour and run on the machines of the pool ([how it runs](#how-the-pool-runs)).
4. **[Check with a planted text](#check).** The tool must find blind our text enciphered by a known machine, in the shape of the manuscript, with foreign pieces and with local scribe errors. Until the check passes, "does not read the manuscript" means only "weak".
5. **[Judges of the read text](#judges-of-the-read-text).** Trigrams and a dictionary of period languages, word → word linkage and word diversity against the band of languages of the same shape.
6. **Verdict and write-up.** The manuscript's gain over the null computed by the same code, a candidate as an outlier against the whole family; the result goes to [EXPERIMENTY](../archiv/EXPERIMENTY_do_2026-10-29.md), [FAKTA](../FACTS.md), the [register of theories](../teorie/README.md) and the page of the family ([families of experiments](rodiny/README.md)).

## Reading the manuscript

The canon is the [Alphabet](../../remotefox/remotefox_abeceda.md); the code is one shared library, `scripts/canon_alphabet.py` (`unit_readings`), and `scripts/archive/fingerprints.py` (`readings`, alphabet of units). The manuscript is read from the file `data/ZL3b-n.txt`, as `scripts/figures/label_pages.py` reads it, not through the merging in the corpus.

- **Word units:** the family `a` (`ain`, `aiin`, `air`, `ar`, `al`, `am` …) is one unit as written; another run of `i` is `i`.
- **Bench:** `ch` = `e e`; a sign written into a bench (`ckh`, `cth`, `cph`, `cfh`) = `e` + sign + `e` in all three orders; `sh` = a bench with `s`, `r` or `d` (nine readings).
- **Others:** a bare `c` is `e`, before a bare gallows also a begun bench with it (I111); `g` = `m`, a bare `h` and `I` = `e`, `j` = `d`, `b` = `i n`, `u` = `an`; a numbered sign is one sign.
- **`k` and `t` are two letters**, `p` and `f` separately, merging only as an option (`merge_pf`). **`r` and `s` are two letters**, but the transcription confuses them; measurements on which something stands are reported also with `rs_hook` (a bare `r`/`s` as both readings).
- **Alternatives per occurrence:** a word takes the reading that the wheel program composes (the fewest uncovered glyphs, then the fewest pieces); one fixed reading for the whole book only as an explicitly recorded temporary bound.

The pieces that the wheel writes go through the same conversion. A cracker, sieve or measurement that reads the transcription differently does not go into the pool.

## Grammar of machines

A machine is a wheel program and a turning rule (`scripts/archive/analysis/sieve_grammar.py`, with axes `scripts/archive/sieve_axes.py`):

| part | what it chooses | how many |
|---|---|---|
| input | ring 1 to 4 × grain (item, only one-sign items, unit inside an item); the cell of the key is a sign, not an item: all items of the same sign carry the same letter | 12 |
| move | shift of the position before the output: below, above, opposite, quadrant, against, next, previous, twin | 8 |
| edit | what is written from the piece: half, first or last 1 to 3 units, mark, cut before or after a unit, transcription of the extreme unit by the item one ring up or down | 43 |
| output | ring 1 to 4 × where (on the ray, a piece of the neighbouring ring above or below the item, exactly under the arc of the letter) | 12 and more |
| turn | when and by how much: none, per page, per line, after a word, after a letter, by the last unit of the previous word, line indicator; step k 0 to 16 | |

A program is an input, 0 to 2 moves or edits and an output: lengths 2, 3 and 4 give 144, 7,344 and 374,544 programs. Above that stand axes that are walked through, not chosen:

- **cell:** which item of the sign the scribe takes (any, the first, the nearest to the beak, in quadrant 1);
- **quadrant automaton:** a graph of transitions between the four quadrants of the centre (inscriptions, hands, views, free), triggered by a letter, word or line, drives the input, the output or both;
- **scribe:** the unit of the plaintext (letter, group of 1 to 3 letters, syllable, word), the share of foreign pieces F 0.14 to 0.5 and where they go (inside a word, a whole word, a word carrying the seam), whether a foreign piece moves the state, where `q` comes from (only from the wheel, before `o` after a word in `-y`, before `o` with `k`, `t`, `p`, `f` after it), the setting mark (first sign of a line, first or last sign of a word; stateful or pseudorandom);
- **scribe errors only local:** a wrong piece or a copying error inside a piece, ~4% of letters; never a slipped turn or a skipped step that would throw the state off for the rest of the line (RemoteFox 22 Oct: what throws off a line, the scribe scrapes off and rewrites);
- **hand:** every scribe could have had his own setting and procedure, so the conditions are judged by hands 1, 2 and 3; hands 4 and 5 have too little text for the conditions and are never cut.

The axes of theories (A input of the state to L direction of walking and start) and the rule "what RemoteFox said vs what the agent added" are in the [register of theories](../teorie/README.md).

## Task families

A family = one idea about how the wheel enciphers, with a tool and a check. The register is `docs/distributed/rodiny/rodiny.toml`: the pattern of the job name, the page, the status, and the fields `remotefox` (what RemoteFox said about the mechanism, with a date) and `agent` (what the agent added or the code forced: a search axis, not a fixed choice). The dashboard takes the family by the first match of the pattern; a job that no pattern knows is shown at the top. The prefix of the job line (`hruba:`, `sieve_pool:`, `kostra_p2v4:` …) determines the script that runs the job. The pages and verdicts are in [families of experiments](rodiny/README.md). Today these are running or standing in line:

- **[Brute force by programs](rodiny/hruba_sila.md)** (`scripts/archive/lamac_hruba.py`): every wheel program gives a table of pieces, the manuscript is chopped into it and the key (item → letter) is annealed under the trigrams of a language, in nine period languages; in the pool by shards of programs. Score s3c: gain per written piece against a null that regroups the pieces of the program into cells with the same occupancy, an average over five draws; a program for which the null does not get away from its own split is not measurable. Score s2 does not see a partial cipher (I140), s3b has a noisy null from a single draw. Every record also carries the word → word linkage (fields `wl_*`: the excess of mutual information of neighbouring words in a line over shuffling for whole words, inside, core, length and the 20 commonest, its z, word diversity and the class `degenerate` / `garbage` / `language` / `none` against the band of period languages of the same shape); the order of programs does not change the fields. When results are collected it is watched whether some reading got outside `degenerate` (so far always an artifact, not a reading).
- **[Sieve of machines](rodiny/sito_stroju.md)** (`scripts/archive/sieve_pool.py`): machines from the grammar with all the axes that cannot write a text with the properties of the manuscript, brute force need not try. Tier 1 without a key and text on the program, read-back (a reader with the wheel, key and setting must chop the text unambiguously, `scripts/archive/analysis/sieve_readback.py`), tiers 2 and 3 on the generated text against the band of the manuscript by hands. The conditions M1 to M28 are measured by `scripts/archive/analysis/sieve_targets.py` in the coarse alphabet in which the alternatives of the canon merge, with a tolerance from the difference of even and odd pages; the check left 13 (I168). In the pool by hundreds of cores per job: first a cut only over the machines that can be read back, after it a complement over the others. The targets of the sieve go with the code bundle as `scripts/archive/sieve_targets.json`.
- **[Skeleton of the wheel with a state](rodiny/kostra.md)** (`scripts/kostra_*.py`): one procedure from the parts of the wheel for the whole book, only the setting changes; tiers from the cheapest, tier 4 is the Latin inscription on f66r (Rosetta).
- **[Soft solver](rodiny/solver.md)** (`scripts/archive/solver_kolo.py`, `scripts/archive/solver_kolo_motion.py`): an HMM with a position on the wheel under every word and a motion between words.
- **Cracker of the key by state** (`scripts/archive/lamac.py`, of 13 Oct): a key sign → letters for every state of the device; it reads signs as glyphs of the transcription, not in the canon, so today it does not go into the pool.

A family gets into the pool via [`try`](#quick-trial-try) (a check run and a measurement of the time of a piece) and the job file `data/<family>_jobs.txt`; the controller enqueues it after the code is deployed.

## Check

Before anything goes into the pool, the tool must find a planted machine (`--plant`, the `check` checks in the sieve):

- **plant in the shape of the manuscript:** pages and word counts in lines from the manuscript, word lengths in pieces as in the manuscript, plaintext across word boundaries;
- **partial cipher:** foreign pieces inserted between letters (F 0.3 to 0.8), taken from the manuscript so that the coverage of the program looks like on the manuscript;
- **local scribe errors** (~4%); a tolerance that lets the state slip makes false hits (Rosetta 22 Oct: all 990 hits stood on a slip);
- the plant must come out first with a clear gain, a shuffled text must not win; the prediction is written into the printout before the manuscript. If it fails, the tool is fixed.

The verdict is the manuscript's gain over the null computed by the same code (shuffled text, regrouped cells, shuffled wheels, a seam null that keeps the seam, a page null). A candidate from a large family is an outlier against the distribution of the whole family (z over the median and MAD, with the number of programs); "significant" only after the second half of the manuscript or in a related language. Distinct programs are counted, not records.

## Judges of the read text

- **Language model** (`scripts/language_model.py`): a group of texts from `data/period` through the medieval merging of the alphabet; bits per symbol under trigrams, chopping into dictionary words, index of coincidence; a quiet set (the scribe left out, say, the vowels) as an option.
- **Word → word linkage** (`scripts/word_link.py`, RemoteFox's trial measure of 23 Oct): mutual information of neighbouring words in a line (whole words, inside without the extreme units, core without two units from each side, length, the 20 commonest) over shuffling the words in a line or over a null that keeps the seam; beside it word diversity against the band of period languages of the same shape. The class `degenerate` (repetition of the type `aiai aiaia`) and `garbage` (above the upper edge of the band) is never promoted. The measure sees the correctness of the state and turn, it is blind to the key (I162); the manuscript itself has a linkage of ~0 and all the readings of the crackers so far are `degenerate` (I163). Whether it becomes the standard will be decided by false alarms in brute force.

## How the pool runs

A page for a person who has never seen the system: say, someone who lends a machine, or who wants to know where the computing happens. The crackers run at once on the machines of the pool (around eight, x86 and aarch64, from 2 to 14 slots). They have no shared folder and are not reached over ssh: everything goes through a job queue and a key → value store that stands outside the pool. They are driven by the controller, one machine on which the main Claude thread runs.

### Overall

![Architecture: at the bottom the machines of the pool, one runner on each; in the middle the queue and the store: the job queue (topics, messages in flight, results, failures), kv (code bundle, machines, pause, orders, checkpoints) and metrics (core-time, queue over time). The machines take jobs from the queue and return finished ones and failures, from kv they read orders and code and write checkpoints and heartbeats into it, to metrics they report core-time; when connecting they download the bootstrap and the data bundle from storage. At the top the controller: Claude drives the control plane lamac_api.py (enqueueing, orders, code deployment) and does the hourly check, collecting results moves results and checkpoints to data/checkpoints/ and Claude verifies them and writes them into the write-ups and pages. The dashboard lamac_dashboard.py reads the queue every 30 s and writes the queue over time.](../../images/lamac/architektura.svg)

A job is one line of cracker arguments, for example `hruba: --shard 1 --shards 75 --lang latin --cap 1 --turns prevring --score s3c --sample 18 …` or `sieve_pool: run --space l2 --readback cut --shard 0 --shards 17323 …`. The line is sent to the queue and the first free slot on any machine takes it. The machine computes and keeps saving a checkpoint to the store, so anyone else can finish the job. A finished result waits in the result queue until the controller collects and records it.

### Machines

One of the machines of the pool is also the controller. A machine that carries other work too gets deliberately fewer slots than cores; a machine that its owner switches off is not watched.

The runner does not start more jobs than the machine has cores (by default it leaves one core free). It starts another job only when it fits in memory: every round it reads the memory of the running jobs and for every family remembers the highest peak it ever showed (it shares it via the store, so a new machine starts with what the pool has already learnt). A job is started when its family fits into the free memory above a small reserve for the system; nothing is reserved for what the running jobs may still take (RemoteFox 20 Oct: "if it dies, it dies"). Every job has `oom_score_adj` 1000, so when memory runs out the kernel kills the job, not the runner.

### Queue and store

| where | what is there | how long |
|---|---|---|
| job queue | message = job line + topic | until done; a taken message returns by itself after 48 h |
| result queue | a finished job: name, line, machine, time, last state; for `try` the whole output | until collected |
| failure queue | a job that failed: line, machine, the end of the error printout | until fixed and sent again |
| store, per job | who holds it (machine, PID), heartbeat, state for the dashboard, checkpoint | heartbeat 15 min, state a day, checkpoint 30 days |
| store, per machine | heartbeat of the machine (slots, free memory, running / paused, code version), the last 200 lines of the log, a waiting order | heartbeat 2 min, log a day |
| store, per family | the highest memory peak of the family | |
| store, shared | priority of topics, code bundle with a manifest, `try` scripts | `try` a day |

**Topics** are the order in which the runner asks the queue: quick trials `try` always first, then ordinary jobs, last the slow ones; jobs that need data of only some machines (the list of wheel programs, the tables of the wheel) are taken only by those machines. **Priority** is a message in the store that the runner reads every round: the order of topics, which families are slow (taken last) and which are not to be taken at all now (parked aside and returned after a change). A job that lacks the result of a lower tier waits a while and returns by itself; if the lower tier does not arrive within 12 hours, it goes to failures.

**A job has 48 hours.** A message that the runner took returns to the queue by itself after 48 hours, even if everything else were lost. Hence no job may run longer, and hence the jobs are cut into pieces of up to an hour (better 10 to 30 minutes) that run everywhere at once.

### Life of one job

![Life of a job: in the queue → taken (record in flight, heartbeat every minute) → running (checkpoint to the store at most once a minute) → done (message to the result queue) → collected (collect-results) → written up → put aside (lamac_put_aside.py). A stopped, lost or after-a-failure repaired job returns to the queue and continues from the checkpoint.](../../images/lamac/zivot_ulohy.svg)

A job that stops (the machine is shutting down, new code is being deployed, or a job of a higher topic is waiting) saves a checkpoint and its message goes back to the queue. When a machine disappears, its heartbeat expires within a quarter of an hour and any other runner returns the message. A job that fails with an error goes to the failure queue, not back: the error would otherwise circle round the machines. A job that the kernel kills for lack of memory returns to the queue; at the third kill it goes to failures.

Before the runner confirms or returns a message, it re-reads the record of who holds the job; it acts only if its machine and PID still stand there. Whether a job is done is decided by the checkpoint in the store, not by a local file on the machine.

Every job reports progress in one line (`<job> @<machine>  <part> k/n <description>  NN %  … left N min  running M min`) through `box.report`, at most once per 20 s; the dashboard shows it at the machine on which the job runs.

### Runner: one per machine

On every machine exactly one runner runs as a system service (`scripts/lamac_queue.py`). Every 20 seconds:

1. Jobs that ended: a finished one is confirmed, a failed one goes to the failure queue, a killed one back to the queue.
2. Heartbeat, state and memory of every running job to the store.
3. Jobs whose holder stopped beating are returned to the queue.
4. Free slots are filled by priority as long as the family fits in memory. When the slots are full and a job of a higher topic waits, it stops one job of the lowest topic and frees the slot.
5. It reads the order that waits for it and answers it.

Stopping the service is a polite shutdown: the runner asks all jobs to save, after two minutes it finishes off those that did not respond (their checkpoint is from the last save), returns the messages to the queue and ends. It leaves no pause flag behind: the system sends the same thing at every machine shutdown, service restart and deployment over ssh, and the machine is then to return to the pool by itself. After starting, the runner first reads the pause, number of slots and cores from the store; until the store answers it waits (says so once) and takes nothing, not even by the default number of slots. Then it takes over the jobs of its machine that are still running.

### Control plane and new code

The pool is controlled by messages from the controller (`scripts/lamac_api.py`), not over ssh: pausing and resuming a machine, restarting the runner, deploying a new version of the code, stopping one job, maintenance (save jobs, return them and end), priority and the number of slots. The runner holds only one waiting order per machine: a second order to the same machine overwrites the first. Both pause and maintenance write into the store a pause flag that survives a restart of the runner and of the machine: a machine sent an order from the pool takes nothing after the next start until `resume` arrives (5 Nov: a machine left in the morning for maintenance, started after noon and took eleven jobs by the saved number of slots).

**New code:** all scripts (`scripts/*.py`), the `scripts/box/` kit and the data that jobs read beside them (`scripts/*.json`, for example the sieve targets) are packed, a sha256 of every file is written into the manifest and the bundle goes to the store as a numbered version. Other files the bundle does not carry; a job reads its data via `lamac.bundle_file(name)`, beside the deployed scripts, never by the path of its main script. The runner downloads the bundle, checks every file against the manifest, builds a new `scripts` folder beside, checks it, swaps it with the old one by a single rename and checks again; if something does not match, it restores the old one. The three last versions stay in the store as a way back. A machine that was off during deployment installs the new bundle itself at start; the dashboard marks a machine that is not on the latest version. Running jobs finish with the old code, so a fix of a measurement goes as pause → deploy → resume.

### Quick trial: `try`

`scripts/lamac_api.py try [--hosts …] [--timeout s] <script.py> [args…]` runs a script on the pool without deployment: the script goes to the store, the line to the queue before everything else, the first free slot downloads it, checks the sha256 and runs it from a temporary folder with the working directory `data/` and the deployed scripts on the import path. The output (stdout and stderr, at most 40,000 characters) goes to the result queue and on collection is saved to `data/try/<name>.txt`. `try` has no checkpoint: a stopped one returns and starts again. It serves for a check run of a new family and for measuring how long one piece takes; bulk work goes as jobs.

### Dashboard

`scripts/lamac_dashboard.py` → `data/lamac_dashboard.html` is the page from which one reads what is going on: at the top a live picture of the architecture (controller, queue, store and metrics, machines with a honeycomb of cores, the last order), under it the machines and their cores, computing time, the queue over 24 hours (by topics or by families), what runs where and the task families in the order in which the runners get to them: what runs, what waits, done of the total, failures, a link to the family page. It is generated every 30 s on one machine of the pool; beside the time of generation it counts in red how old the content is. The reading of the queue (one pass per refresh), the checkpoints and the progress of jobs are shared by `scripts/pool/lamac_view.py`.

### Results: from a finished job to a write-up

Collecting results (from `data/`) goes through the result queue: it copies the checkpoint of every finished job from the store to `data/checkpoints/`, the `try` output to `data/try/`, writes the message to `data/results_log.jsonl` and only then confirms it in the queue. Then the result is verified (printout, check passed?, verdict) and written up by the protocol (EXPERIMENTY, FAKTA, ZMENY). Finally `scripts/pool/lamac_put_aside.py <job>`: first a local copy of the checkpoint, then a move to `data/checkpoints/zpracovano/`, and only then deletion from the store. The job thereby disappears from the dashboard.

**Failures** have in the failure queue the job line, the machine and the end of the error printout. The cause is fixed in the code (with a test), deployed and the job goes back to the queue.

### How a new machine connects

The controller issues the machine a name and access. On the new machine (Debian or Ubuntu, Python 3.9 and up, no sudo) it is then enough to run one script, `scripts/pool/lamac_bootstrap.py`, which does it by itself and on a second run only updates:

1. installs uv into `~/.local/bin`;
2. writes the access file for the owner only;
3. downloads the code bundle and checks every file against the manifest;
4. downloads the data bundle (texts of languages, the list of wheel programs) and checks its sha256;
5. `uv sync` (Python 3.14, otherwise 3.13);
6. sets up the runner service: for an ordinary user as a user service that runs even without a login;
7. leaves the owner in the home directory a README and scripts to start, stop and set the number of slots;
8. prints the state of the service and the end of the log.

For whoever lends a machine: jobs run under his ordinary user with the lowest priority, take at most as many slots as the machine has cores, and when memory runs out the job fails, not his things. Stopping the service is safe at any time: jobs in progress are saved and finished elsewhere.

### Lessons that shaped the system

- **Pieces of an hour.** The first runs of the theory took days and weeks on one core (RemoteFox 15 Oct: "I'm not waiting 22 days for nothing"). Now every phase × seed is its own job and the verdict is assembled by the dashboard; brute force and the sieve are shards by hundreds.
- **One runner = one service.** A restart is stopping and starting the service, nothing is killed by PID. Two runners on one machine would not see each other and the jobs would run twice.
- **Messages instead of ssh.** Stopping, starting, deploying code, reading the log and failures goes through orders in the store; ssh is only for connecting a machine and for debugging.
- **The store decides what is done.** On the afternoon of 15 Oct the runners on three machines ticked off 43 pieces of theories as done by the morning's local copies. Now only the checkpoint in the store counts, and a local copy that the store does not know about the runner deletes.
- **Delete data only after collection.** A result is confirmed only after its checkpoint is at the controller; it is deleted from the store only after the write-up.
- **Spare the queue.** On the morning of 15 Oct the machines sent over 80 queries a second and the queue stopped responding. Now the runner keeps one connection, beats from a thread once a minute and sends a checkpoint at most once a minute.
- **Memory per family.** One common peak made every new family the heaviest (20 Oct: the memory of brute force follows the corpus of the language, 155 MB Latin, 1,150 MB Castilian); now every family has its own and the reserve for growth is not held.
- **Job data travel with the bundle.** On 22 Oct three batches of the sieve failed because they looked for their file with targets beside the script that `try` ran from a temporary folder; since then the bundle carries `scripts/*.json` too and jobs look for them via `lamac.bundle_file`.

## Describing text by one route

A text from any source (a piece of the manuscript, a machine, a real language) goes through the same treatment, is measured by the same set of measures, and then two such texts are compared: one gives a range, the other is to fit into it. Every cell of the scheme leads to a page that describes it. This part reads the transcription as it is written (EVA, `sh` and bench as one glyph), not in the canon; the numbers describe the shape of the text, they are not a test of a theory. The conditions of the sieve take the forms of the corpus and the measures from it, but measure them again in the wheel alphabet. The pages are in the folder [Corpora and measures](korpusy/korpusy.md).

![Scheme of measuring: sources of text, forms of text, one set of measures, comparison of two sources](korpusy/system.svg)

Three principles:

- **Spaces are the least reliable thing in the transcription.** Glued words are a habit of the scribe and after a drawing in the middle of a line writing starts again as at the start of a line. Hence there is a form of the text split into separate words, a flag of a line interrupted by a drawing and three samples that keep continuous and interrupted text apart.
- **A form of the text must earn its place.** Before anything is measured against a form, the measures in it must tell the manuscript from a text without words ([fourth review](../pozorovani/recenze_2026-10-06_b.md): after splitting words "to the end" the share of words written once comes out the same for the manuscript and for its signs in random order). The split to the end thereby failed and is not a corpus; the spaces found again failed the check on languages. Both are described in the [corpora](korpusy/korpusy.md#what-did-not-become-a-corpus).
- **Anything is compared with anything.** A comparison is a function of two texts and the system also holds texts of real languages, also damaged in the same way as the manuscript (glued, glued and split again).

### Four boxes

1. **Sources of text.** Pieces of the manuscript (language A and B, hands, halves, [continuous and drawing-interrupted text](korpusy/korpusy.md#lines-interrupted-by-a-drawing)), [machines and ciphers](korpusy/stroje.md) and [texts of languages](korpusy/jazyky.md), as they are and also glued by the habit of the manuscript.
2. **[Forms of the text](korpusy/korpusy.md).** The transcription does not change. All words are in one table (`data/corpus/tokens.tsv`) with a position and with layers of edits; a form is a list of layers that are switched on. There are six: as written, cleaned, carefully split, freely split, split into separate words and the [bucket corpus](korpusy/korpusy.md#bucket-corpus), where every unit is one bucket start, core, ending. The text of a machine goes through the same layers; against the bucket corpus the machines have not been measured yet.
3. **[Measures](korpusy/miry.md).** One function takes a text (paragraphs, lines, words) and returns 38 numbers. It does not matter to it who wrote the text. For every form it is measured [which measures in it tell the manuscript from a text without words](korpusy/miry.md#which-measures-hold-in-which-form).
4. **[Comparison](korpusy/srovnani.md).** The range is taken from how the whole and the two halves of the same text differ. The result is the number of measures that the second text has in the range and a list of those that it does not; it is counted both ways. Finished results: [tables of the manuscript](korpusy/tabulky.md), [machines](korpusy/vysledky_stroju.md) (822 runs: 66 machines from the [overview of machines](../archiv/hypotezy_agenti/mechanismus.md), two forms of the Naibbe cipher, the manual for scribes and four checks), [languages](korpusy/vysledky_jazyku.md).

### Safeguards

- **The same text as before.** The corpus "as written" gives into a word the same paragraphs as the old reader of the transcription (`tests/test_corpus.py`). The old columns of the word table are byte for byte the same after adding new ones, and the old cells of the tables of measures too.
- **Stored runs of machines can be repeated.** The machines have fixed seeds; when a new form is added, the old forms are not recomputed. Verified on the first text of each of the 73 machines in the old forms: every number came out the same.
- **Every layer has a check on a text with a known answer.** Extra sign: 24.1% of the first words of a line against 2.1% for the second words. Careful cut: 85 to 90% of boundaries correct. Cut into separate words: 74% of glued pairs correct, 9% otherwise, 12% left whole. Bucket corpus: 96.8% of true units returned whole, 78.1% of merged boundaries found, 77.7% of separately written pieces glued back; a pair glued across a space the manuscript writes elsewhere as one word in 64%, for the control words in 23%.
- **The scale has measured references.** A homogeneous sample of the same text (every second page B) has 36 measures of 36, outside the sample 30 to 35; another part of the manuscript 21 to 28; language A 17 to 24; two works in the same real speech 18 to 25, unrelated languages 8 to 12 ([comparison](korpusy/srovnani.md#a-ruler-between-languages)). A text from the chain of signs of the manuscript has 17 to 23 itself (A46): the scale largely measures the shape of the word.
- **Ranges are from the data.** From the lowest to the highest value of the text and its two halves, extended on both sides by their span, by at least 5% of the value.

## How to run it

Everything from the directory `data/`, before the command `PYTHONPATH=../scripts` and the project's Python (`uv run --project .. python`, or a venv). Heavy runs belong in the pool via [`try`](#quick-trial-try); the result lands in `data/try/`.

| step | command | what comes out |
|---|---|---|
| sieve targets (conditions M1 to M28) | `../scripts/archive/analysis/sieve_targets.py` (`--add M28 …` only the new ones) | `scripts/archive/sieve_targets.json`, goes with the code bundle to the machines |
| sieve check in the pool | `try ../scripts/archive/sieve_pool.py check --plants 0:5`, then `sieve_pool.py check-summary try/…` | `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`, `scripts/archive/sieve_pool_check.json` |
| sieve jobs | `../scripts/archive/sieve_pool.py jobs --space l2 --cores-per-job 100` | job file; summary `sieve_pool.py summary` |
| brute force check | `try ../scripts/archive/lamac_hruba.py … --plant "<program>" --plant-shape manuscript --plant-foreign 0.8 --plant-foreign-mode insert --plant-errors 0.04` | printout with FOUND / close / MISSED and the rank of the plant |
| word → word linkage | `../scripts/archive/analysis/word_link_check.py` | check, manuscript and read-back |
| build the corpus | `../scripts/corpus.py build` | `data/corpus/tokens.tsv` |
| dictionary by layers | `../scripts/corpus.py table` | `data/corpus/table_run.txt` |
| measure pieces of the manuscript | `../scripts/metrics.py tables` | `data/metrics/tables/*.tsv` (about four minutes) |
| measure machines | `../scripts/metrics.py machines` | `data/metrics/machines.jsonl`; computes only the forms missing from a run and keeps the machine's text in `data/metrics/texts/` (outside git) |
| verify stored runs | `../scripts/metrics.py verify` | writes the machine's text again and the numbers must come out to the last digit |
| measure languages | `../scripts/metrics.py languages` | `data/metrics/languages.jsonl` (hours; resumes where it ended) |
| compare a selection of sources both ways | `../scripts/metrics.py compare` | `data/metrics/sources.jsonl`, printout `data/metrics/compare_run.txt` |
| sort machines and languages | `../scripts/metrics.py summary` | `data/metrics/machines_*.tsv`, `data/metrics/languages_summary.txt` |
| pages with tables | `../scripts/metrics.py markdown` | `docs/distributed/korpusy/tabulky.md`, `vysledky_stroju.md`, `vysledky_jazyku.md` |
| check of forms | `../scripts/archive/analysis/extreme_corpora.py earn` | which measures tell the manuscript from a text without words, and where |
| scheme of text description | `../scripts/figures/system_diagram.py` | `docs/distributed/korpusy/system.svg` (takes the forms from the list in `metrics.py`) |

## How to add something

- **A new task family:** a row in `docs/distributed/rodiny/rodiny.toml` with the fields `remotefox` (what he said about the mechanism, with a date) and `agent` (what the agent or the code added: an axis, not a fixed choice), the prefix of the program in `lamac_queue.SCRIPTS`, the name pattern into the dashboard test; reading through `canon_alphabet`; a check with a planted text; pieces of up to an hour; the job's data as `scripts/<name>.json`, read via `lamac.bundle_file`.
- **A new theory:** a row in `docs/teorie/teorie.toml` (who, status, verdict, FAKTA codes, axes).
- **A new sieve condition:** a row in `CONDITIONS` in `scripts/archive/analysis/sieve_targets.py`, `--add` computes it without changing the old targets; into the sieve only after a check that the planted machines pass in ≥ 95%.
- **A new text edit:** a new column and layer in `scripts/corpus.py`, with a check on a text with a known answer. Then write it into `STUDIED` in `scripts/metrics.py`, run `tables` and `extreme_corpora.py earn`. It belongs in `STACKS` (and thereby to the machines and the sieve targets) only when the measures in it tell the manuscript from its shuffled signs.
- **A new description measure:** a row in the function `measured` in `scripts/metrics.py` and a Czech name into `MEASURES`.
- **A new description machine:** an entry in the list `MACHINES` in `scripts/archive/analysis/unglued_machines.py`; a function that returns the text as paragraphs of lines of words is enough.
- **A new comparison:** `metrics.source_of(name, text, form)` for both texts and `metrics.similar(reference, text, form)`.

## What the system does not have yet

- **A bridge between the sieve and brute force:** the survivors of the sieve (programs of the grammar) are not yet translated into programs of brute force; brute force runs over its own families of programs separately.
- **Word → word linkage in the sieve:** M28 is measured in the targets, it has not yet entered the check of the sieve.
- **Hands 4 and 5 in the sieve:** 544 and 874 words of paragraphs are not enough for the conditions, undecidable.
- **Coverage 0.2 to 0.4 in brute force:** the main run anneals only programs that write at least 0.4 of the pieces of the manuscript; a sparser cipher is a complement.
- **The table "what the text asks of the device"** from `docs/archiv/hypotezy_agenti/mechanismus.md` (discs, cells of the table, real sheets). It reads real sheets and quires that the machine does not have.
- **One-off experiments** in `EXPERIMENTY.md` stay as they were, with their reading and their printout; what stands on a reading before the canon or on a defective score is in the [remeasurement audit](../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md).
- **Four bolder layers** (end of line, number of commas, spelling of the hand, start of a word by the previous ending) are described in the [corpora](korpusy/korpusy.md#what-is-not-yet-a-layer).
- **Machines of description against the bucket corpus.** The form has a table and passed the check with shuffled signs, but the stored runs of machines do not have it yet: `metrics.py machines` computes it (only the missing form), then `summary` and `markdown`. Until then the scripts that read the results of machines across all forms (`scripts/archive/analysis/machines_rerank.py`, `scripts/archive/analysis/extreme_corpora.py machines`) crash on a form without runs.
- **Common ground for the manuscript and languages.** A form that would not depend on the scribe's spaces or on the pattern of the word (spaces found again) failed the check; languages are therefore compared with the manuscript as it is written, and as damaged by the same habit.
- **A piece of writing as a line.** The samples of interrupted text take a line as it is in the transcription; the part of a line on one side of a drawing is not measured as a separate line.
- **Fix of one measure.** "Ending → next core" is measured against a shuffle that does not keep the first and last word of a line; the recomputation is in `TODO.md`.

**Files:** `scripts/lamac_queue.py` (runner), `scripts/lamac_api.py` (queue, store, control plane, `try`, results), `scripts/pool/lamac_api_setup.py`, `scripts/pool/lamac_bootstrap.py` (connecting a machine), `scripts/lamac_dashboard.py` (dashboard), `scripts/pool/lamac_view.py` (what the dashboards read), `scripts/pool/lamac_metrics.py` (core-time and queue over time), `scripts/pool/lamac_put_aside.py` (putting aside after write-up), `scripts/pool/lamac_deploy.py` (backup deployment when the control plane is down), `scripts/archive/lamac_hruba_resplit.py` (splitting brute force into hour shards), `scripts/archive/lamac_hruba_read.py` (reading the records of brute force), `docs/distributed/rodiny/rodiny.toml` (task families); pictures `scripts/figures/lamac_system_figures.py` → `images/lamac/`.

## How to run experiments

The scripts are in `scripts/`, each has in its header what it measures. They are run from the folder `data/`, because the paths to data are relative to it; the printout goes to its own folder `data/results/YYYY-MM-DD_<jmeno>/` (with a result `README.md`):

```
cd data && mkdir -p results/$(date +%F)_<jmeno> && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py > results/$(date +%F)_<jmeno>/<jmeno>_run.txt
timeout -s KILL 300 uv run pytest -q tests/<dotčená část>   # not the whole suite: the agent runs only the tests of her code, the controller runs the whole suite when merging
```

The dependencies are in `pyproject.toml` (`uv sync`). The tests in `tests/` are the [sieve of facts](../archiv/EXPERIMENTY_do_2026-10-29.md#sito-faktu): 21 measured properties of Voynich B with ranges that both halves of the text must pass.

Shared modules on which almost everything stands:

- `scripts/q_marker.py`: reading the transcription (IVTFF format).
- `scripts/lines.py`: paragraphs, lines and the division of a word into signs.
- `scripts/pages.py`: pages with section, hand, quire and sheet.
- `scripts/word_parts.py`: division of a word into start, core and ending.
- `scripts/variants.py`: merging free forms.
- `scripts/archive/facts.py`: sieve of facts.
- `scripts/lm_gain.py`: word linkage and reading of comparison texts.

Generated pages: `scripts/archive/part_catalog.py` ([catalogue of word parts](../gramatika/KATALOG.md)), `scripts/archive/analysis/parallels.py` ([parallel places](../gramatika/PARALELY.md)), `scripts/figures/label_pages.py` ([labels](../popisky/PREHLED.md)), `scripts/archive/gen_e.py recipe` ([manual for scribes](../gramatika/navod_pisare.md)), `scripts/tools/corpus_table.py` (overview of comparison texts); [FAKTA](../FACTS.md) and [TODO](../archiv/TODO_2026-11-06.md) from `docs/fakta/fakta.toml` and `docs/todo/todo.toml` (one writes by hand only into the TOML), [Pokusy](../EXPERIMENTS.md) from the headers of the result READMEs. The presentation is built by `uv run python scripts/build_site.py` from the project root; after a change of the documents it is run again.

## Pitfalls in measuring

- Bootstrap by pages with replacement is unusable for the measures of repetition of words and pairs: repeated pages themselves produce repeated words. Instead of it random halves of pages without repetition.

What burned us and what is good to know before anything is remeasured:

- Graph matching of two halves of Voynich is unstable (±10–20 points); infer nothing from smaller differences.
- A sample of a language glued from several works fluctuates more than a single text (it has twice already distorted a conclusion).
- EVA ≠ glyphs (`ch`, `sh`, `cth`, `iin`); space `.` certain, `,` uncertain; `<->` interruption by a picture; paragraph `<%>`; locus `P` paragraph, `L` label, `C` circle, `R` ray; page variables `$L` language, `$H` hand, `$I` section (H herbal, B baths, S stars, P pharmacy, Z zodiac, C cosmo, A astro, T text), `$Q` quire, `$B` sheet, `$F` folio.
- A model with free parameters finds the rhythm of word construction and passes it off as a language (attack `parts_hmm.py`, first run): an attack always with a calibration and with a check on a text without content.
- The Wikimedia API returns 429: only with a User-Agent, one at a time, with pauses.
- `.venv` is not carried between machines (Syncthing): `uv run` creates it again on a new machine.
- The column `letter` of the corpus (extra sign before a line) is empty for loci of one word, because the rule is computed only from longer lines. Empty there does not mean "has no extra sign" (I48, night of 7 Oct 2026: "1 of 29" was not a measurement).
- The null for a subset is dealt inside that subset. Dealing across the whole text and then selecting the second words of lines gives a false difference, because the second word has different starts than the rest of the line (I59, first run).
- "The difference against a text dealt again" is not a gain of guessing. A state with many values (the page) makes guessing worse by itself and the number says only that the state carries something that offsets sparse counts; and a null that cancels everything credits the state also with what it has in common with the page or hand (I57).
- An odds ratio is not a ratio of frequencies: "0.10" for the start `o` after `-o` is four times rarer, not ten times (I47).
- One run of a cracker on one split of lines fluctuates by tens of percentage points (I58); likewise one dealing of a planted check by a half (I50, I51). Check at least three times.
- A planted check is compared with random splits of the same planted text, not just with a few named wrong ones (I50, I51).
- Before anything is measured, read the observations on the same folio: the gaps of the marks on the wheel had stood in `docs/pozorovani/f57v_kotouc.md` since 2 Oct (I60).
