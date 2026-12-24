# कहानी से हौसला: daily reel maker
Original Hindi motivational stories: 2D animation drawn in code, Kokoro (Apache-2.0) voice `hm_omega`, original synthesized music, Baloo 2 font (OFL).

## Making reel NN (next number after the last in log.json)
1. `./setup.sh NN` copies stories/02 as the starting point. stories/03 is the best example of the current short format (39 s, title on frame 0, school ground, runners, girls with braids).
2. Write `stories/NN/script.py`: list of (scene 1-9, Hindi narration, pause seconds). 30-45 s in total, all nine scenes present (keep each short). Scene 1 = hook, 8 = moral line, 9 = question or share line.
3. `python3 tts.py && python3 audio.py` (in stories/NN) writes tl.json and mix.wav. audio.py picks the mood by scene number; adjust to the story.
4. Rewrite s1..s7 in `film.py` for the new story (s8 quote card: set rows to the moral's words; s9 end card: keep). Helpers in lib.py: person(), kite(), hill(), town(), backdrop() (day/dusk/gold), glow(), text(), run(), SIT; stories/01 has boy, grandfather, kites, rooftop; stories/02 has room(), topdown(), tiffin, shoe, slip, tree. Draw the props the new story needs.
5. `python3 film.py still T1 T2 ...` draws stills: check one per narration line BEFORE rendering.
6. `./render.sh NN` writes reels/reel-NN.mp4.

## Layout rules
1080x1920, 30 fps, 3-90 s. Subtitles at y=1415. Characters stand at y about 1275-1300. Nothing important below y=1550 or above y=200.
brow: negative = sad, positive = determined (keep under .5). smile -1..1. Arm angles: 0 = down, 90 = forward.

## Story rules
Original stories only: never retell a film, book, viral post or known fable's text. No real people, politics, religion, caste, medical or money-making claims, no violence, no self-harm. Do not repeat a plot, moral or main prop from log.json.
Type by weekday: Mon संघर्ष, Tue माँ-बाप, Wed जानवरों की कहानी, Thu विद्यार्थी, Fri दोस्ती, Sat मेहनत और पैसा, Sun परिवार / नई शुरुआत.

## First frame = thumbnail
Facebook shows the very first frame in the Reels grid. The first frame (t=0) must already show the main character or prop AND a big 2-4 word Hindi hook title (yellow, size 130+, y about 420-560, fully opaque, no fade-in from empty). Check it with `python3 film.py still 0`.

## Choosing the day's idea (do this before writing)
1. FIRST look for what is going viral now (4-6 web searches): Hindi emotional, motivational and story reels on Facebook, also Instagram and YouTube Shorts, plus news about viral Hindi reels, and the season, exams and special days of this week. For the 3 best matches write down only the pattern: topic, feeling, type of first line, length, type of ending, why people share it. Build today's reel on the strongest pattern, with our own new story. If no story-type viral reel can be found, say so and use the week's theme; never invent view counts.
2. List three ideas that fit the weekday type. Pick the one with the strongest first line, the clearest feeling and a reason to send it to someone (father, friend, student).
3. Use a trend only as a THEME (exam stress before boards, new beginnings at New Year, kites and family in mid January). Never copy a viral video, its story, its lines, its characters or its music. A festival may be the setting; keep it about family and effort, not about religious belief.
4. Skip news tragedies, politics, celebrities and controversies even when they trend. If no trend fits naturally, write an evergreen story: do not force it.
5. At most 2 of the 5 hashtags may be topical, and only if they truly describe the reel.
6. Vary the hook style, lead character (boy, girl, mother, worker, old person, animal), place and colours from the last 3 reels.
7. Add "idea_reason" (one line: why this idea today) to the log.json entry, and tell the user in the final message. Add "viral_ref" too: which viral pattern was used, with the link and the view count only if the page states it.

## Made to be watched to the end and shared (main goal: views)
- Length 30-45 seconds. Cut every line that does not move the story.
- Line 1 (first 2 seconds) opens a question the viewer must see answered: a contradiction, a secret, or a loss. Not a greeting, not "एक बार की बात है". Write 5 first lines, use the strongest. The story must truly answer it: no false promise.
- Something changes on screen every 2-3 seconds (new shot, movement, reveal).
- A turn at about 60-70% of the length that changes how the start is understood.
- One clear feeling per reel. The moral is under 12 words, so people want to repeat it.
- End card at most 3 seconds, and name who to send it to when that is natural ("अपने दोस्त को भेजिए"). No "like करो वरना" pressure, no fake claims.
- Learn: from the 5th reel on, compare views, watch time and shares in Windsor.ai data. Make more of the best two types (they may replace a weekday's type) and note the lesson in log.json as "lesson".
