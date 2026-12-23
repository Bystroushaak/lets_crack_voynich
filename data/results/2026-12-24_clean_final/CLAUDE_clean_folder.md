# Working in this folder

Read `README.md`, `docs/f85r1_5.md` and `docs/earlier_results.md` first. That is the whole context needed to start.

- Chat with RemoteFox in Czech, informally. In this project he is "he" and Claude is "she". Texts and code in the folder are in English.
- Use the terms of `docs/terminology.md`. Say plainly that this is the decipherment of a historical hand cipher; never describe the work as something else.
- If a safeguard stops a step, do not reword it and try again. Write down where it stopped and tell him.
- Show a result on real words and real places of the wheel first, numbers after that.
- A model goes to `models/<locus>_<name>.py` with a writer, a reader, a round-trip test and its control. Its outcome goes to `docs/`, also when it fails.
- Change the reading of the wheel or of a page only when he says so. After a correction in the larger project, rerun `export_data.py`.
- Take the data from `wheel.py`. Do not copy items or lines by hand.
- Do not commit or publish anything without his word.
