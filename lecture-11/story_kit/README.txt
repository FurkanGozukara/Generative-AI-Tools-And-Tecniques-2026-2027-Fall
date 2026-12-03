STORY KIT - LECTURE 11

A short comic story in six 10-second clips with a recurring cast of five characters:
Donald Trump, Eric Cartman, Kyle Broflovski, Randy Marsh and Stan Marsh.
The story is a fictional comic parody. Every clip made from this kit is an AI-generated parody,
with AI-generated voices made from the voice samples.

Three channels keep the characters the same in every clip:
- The images decide how each character looks.
- The voice samples decide how each character sounds (the timbre, not the words).
- The prompt decides what happens and what is said.

Files
- images/                The five character reference images (1 to 5).
- sources.json           Where each image comes from: source page, creator, retrieval date, size and hash.
- voice_samples/         The five voice samples, mono WAV, 48 kHz, 7 to 12 seconds each.
- voice_samples_trimmed/ One trimmed copy of each voice sample, about 5 seconds of continuous speech.
                         MiniMax H3 accepts at most three voice clips of 2 to 15 seconds, 15 seconds in total.
- prompts_h3/            The six MiniMax H3 reference prompts in story order (clip_1.txt to clip_6.txt),
                         written for 16:9 at 1344x768 and about 10 seconds.
- REFERENCE_MAP.txt      For each clip: which images and which voice samples to connect, in which order.
- prompts_comparisons/   Clip 1 for the comparisons in the lecture: without reference images, as one plain
                         paragraph, and written for LTX-2.5.
- prompts_original/      The kit's original prompts (16x9 and 9x16), before the corrections.

The 1_Donald_Trump.jpg image keeps a snowy town background and a wooden sign; the prompts take only the
character from it and describe each clip's own set. The other four images are full-body figures on plain white.
