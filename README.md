# Finance Explained studio

Makes the share-first videos for Finance Explained (finance.explained.hq on Instagram, TikTok and YouTube). This repo
only **makes** them; posting happens in the private `Yashasdev/act-reels` repo, which downloads finished videos from
this repo's [videos release](../../releases/tag/videos) (`reels/breakdown.py` there, brand `money`).

- `items.json`: every video, in posting order per format. Append only; never reorder or renumber a published id.
  Every number shown or said is computed in the item's `checks`; every real-world claim is in `facts` with a source,
  and only items with `checked` (a separate, blind fact check agreed) are built.
- Formats: `scam` (Spot the Scam: a fake message on a phone, three red flags, what to do, send it to your parents),
  `cheat` (Cheat Sheet: one printed page, a lime highlighter moving down it), `sendto` (Send This To...: a named
  friend and the money they're losing, the math on two cards). More are added as the data says.
- `fs/stage.html`: the studio (soft gray sweep, one real-looking object at a time, the "FOR: ..." audience banner from
  the first frame, captions timed to the narrator). `fs/make.py` draws it frame by frame in headless Chrome
  (Playwright) and joins the frames with FFmpeg. `fs/voice.py`: the narrator, Kokoro `af_heart` (Apache 2.0), every
  line transcribed by faster-whisper and spoken again if a word is off. `bk/`: original music and sound effects,
  composed by code (nothing sampled).
- `.github/workflows/build.yml`: builds and publishes new or changed checked items on every push and once a day.
  Public repos get free Actions minutes.

Local preview: `python -m fs.preview scam-01` (stills, stand-in voice) or `python -m fs.make scam-01` (full video
into `out/`). Tests: `python -m pytest -q tests`.

Rules: no real company named in a scam, no named funds, banks or cards as recommendations, no personalized advice,
example rates stated in every video, "not financial advice" in every caption.

## Credits

Narration: [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0) via kokoro-onnx. Fonts: Latin Modern
(GUST Font License), Inter, JetBrains Mono and Caveat (SIL Open Font License); licenses in `assets/fonts/`.
Music and sounds: composed by code in `bk/`.
