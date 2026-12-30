# कहानी से हौसला: daily reel maker

## NOW, FIRST: six reels for Friday 2027-01-01 and Saturday 2027-01-02 (user asked 2026-12-30). On these two days this section wins over everything below and over the "two per day" limit.
- User's words: 6 reels before 2 pm on Friday and Saturday, trending, with proper motivational thoughts. Read as 3 a day, all posted before 14:00 India time. If the user writes otherwise, change it here.
- Slots, India time, each day: "morning" 9:00 (the daily task), "midday" 11:15 and "noon" 13:15 (one-time tasks). On 2026-12-30 the four one-time tasks were not yet set up: they wait for the user's yes. Until they exist, morning and evening run as usual. Exactly three reels on each of these days, one per slot; the evening run finds three reels and stops. A slot that cannot be posted before 14:00 is skipped, never posted late.
- Format stays talk, 15-20 s, two or three voices. New for these six: the last spoken line (or the one before the loop line) is a motivational thought of under 9 words, said by a character, true to the story. The same thought is in the description.
- What our numbers say: a question to be answered plus a hidden act of love held people longest (02, 05: 5.7-6.0 s). Shouting panic without a question held them least (11: 1.7 s). So: an odd sight and a question in line 1, the answer near the end.
- Theme per slot (check this week's trends first; a better trending pattern may replace the story, but keep the six clearly different in props, colours and voices):
  1. Fri morning: a new 2027 diary is afraid of being left empty after five days, like the old ones. Thought: रोज़ एक पन्ना काफ़ी है।
  2. Fri midday: the fast second hand teases the slow hour hand of a clock. Thought: धीरे चलो, पर रुको मत।
  3. Fri noon: a seed in a dark flower pot thinks it was buried. Thought: दबे नहीं हो, बोए गए हो।
  4. Sat morning: a one-rupee coin feels useless in a clay money box. No earning claims. Thought: छोटी शुरुआत भी शुरुआत है।
  5. Sat midday: a pencil is ashamed of its mistakes, the eraser gets smaller each time. Thought: गलती मिटती है, सीख रहती है।
  6. Sat noon: a patched old kite is afraid of the wind before Uttarayan. Differ clearly from story 01. Thought: हवा सामने हो, तभी पतंग उड़ती है।
- After Saturday go back to 9:00 and 19:30, and compare these six with the others on 2027-01-04.

## NOW: talking-objects test, 2 reels a day (user approved 2026-12-28). This section wins over anything below that differs.
Why: the first 7 reels (39-52 s, one narrator, slow stories) got 85-248 plays and viewers left after 2.8-6.0 s, with 0 shares and 0 comments. What went viral in 2026 was odd sights, comedy and talking things, not slow moral tales.
- Slots, India time: morning 9:00 and evening 19:30, one reel each, at most two a day. log.json gets "slot": "morning" or "evening". A slot already in log.json for today is done. Never post an old slot late to catch up.
- Length 15-20 s in total. 3 to 6 scenes. No nine-scene rule, no weekday types, no logo end card.
- Lead characters are talking objects or animals of our own design (old slipper and new boot, tawa and roti, pencil and eraser, candle and bulb, school bag and tiffin). Funny, with one honest feeling. Not a copy or look-alike of a known character, channel or viral series. New characters, setting and colours in every reel; the two reels of a day must differ clearly.
- Second 0: the quarrel, danger or absurd sight is already happening, and the first line starts at once. Title of 2-4 words on frame 0. No setting the scene.
- Dialogue only, 2 or 3 voices (CAST in script.py), 5 to 8 short lines, under 9 words each. A new shot or visible action every 1.5-2.5 s. Big faces that fill the frame.
- A twist in the last 3-4 s that is funny or touching. The last line leads back to the first when possible, so the reel loops. A moral only if a character can say it in under 8 words; do not preach.
- Comedy never at the cost of looks, body, gender, caste, religion, region or poverty.
- Tools: setup.sh copies stories/talk (CAST voices with pitch and speed, music MOOD and TURN, SFX, lip(t, who) for mouths, face() in lib.py for objects, any number of scenes). render.sh handles any number of scenes. The script.py and scenes in stories/talk are only a sound test: replace all of them.
- Description: one hook line, one question people want to answer, 3 to 5 hashtags with #कहानीसेहौसला and #HindiKahani.
- log.json also gets "format": "talk", "seconds" and "characters".
- Test dates: evening of 2026-12-28 to 2027-01-03. Goal: average watch time above 6 s and above 40 % of the length. From 2027-01-04 on: compare talk with the old format in the first run of that day, tell the user the plain numbers, keep what works better, and write the decision here.
- Numbers from Windsor.ai can be up to a day old. Compare reels at a similar age.

Original Hindi motivational stories: 2D animation drawn in code, Kokoro (Apache-2.0) voice `hm_omega`, original synthesized music, Baloo 2 font (OFL).

## Making reel NN (next number after the last in log.json)
1. `./setup.sh NN` copies stories/talk as the starting point (for the old format copy stories/06 by hand). stories/03 is the best example of the current short format (39 s, title on frame 0, school ground, runners, girls with braids).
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
