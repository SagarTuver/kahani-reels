# कहानी से हौसला: daily reel maker

## FINDINGS AND WEEK PLAN, written 2026-12-31 (user asked: find what is missing for viral and monetization, apply it from today, plan the week). Read together with the sections below; where they differ, this one wins.
**User's choice, confirmed 2026-12-31: six reels a day on Fri 2027-01-01 and Sat 2027-01-02, two a day on all other days.** Keep it.

What the Page numbers say (23-31 Dec, 12 reels with a day or less to a week of data):
- Every reel gets about 200-250 plays at most and then stops; nobody shares or comments. Average watch 2.1-6.0 s. Best: 05 (6.0), 02 (5.7), 12 (5.6): all three are "a question + a hidden act of love". Worst: 11 (2.1, shouting panic), 10 (2.6), 07 (2.8).
- Impressions of the whole Page stay near 250 a day on days with one reel and with two. More reels have not yet brought more views, so quality and difference come before number.
- 10 followers. Stars need 500 for 30 days. Content Monetization is invite only.
- Meta added a rule on 2026-12-17 (reported by two independent policy sites, Meta's own page could not be opened): repetitive content made to a template, formula or automated process at high volume can lose the right to monetize. AI tools are allowed when the content shows the creator's own vision.

Rules from tonight on:
1. Target: 5 seconds held by the average viewer, because Meta reportedly does not count views under 5 s. Line 1 = a question or odd sight about someone's behaviour ("क्यों?", "कौन?"). A second, new surprise on screen at 3-4 s. The answer not before 60 % of the length.
2. The answer is a hidden act of care by a person or object. No shouting panic, no lists of complaints without a mystery.
3. Give a reason to send it: the description names one real person to send it to ("ये उस दोस्त को भेजिए जो...") plus one easy question. Never beg for likes, never promise what the reel does not show.
4. No template. Compared with the last three reels change at least four of: place, time of day, colour world, title position and colour, camera (close-up / wide / from above), number of scenes, music MOOD, ending. Do not end every reel with the first line again: at most every second one loops. Do not open every description with the same words ("सच बताइए" at most once a day).
5. On the six-reel days a slot stays empty rather than hold a look-alike.
6. create_reel takes is_ai_generated: true. Send it, then the reminder about the AI label is not needed.
7. log.json: add "hook" (question / odd sight / quarrel) and "ending" (loop / reveal / joke), so they can be compared.

Themes (new story each; a better trend of the day may replace one, but keep question + hidden care):
- Thu 31 Dec evening: SERIES A, part 1 (see "Series in parts").
- Fri 1 and Sat 2 Jan: the twelve themes in the next section.
- Sun 3 Jan morning: an old sweater is being unravelled and thinks nobody loves it. Grandmother knits a small one from its wool. Evening: SERIES B, part 1.
- Mon 4 Jan morning: a school bag asks why it carries two tiffins. One is for a friend who brings none. Then compare all reels, tell the user plain numbers, and decide here how many reels a day go on. Evening: SERIES B, part 2.
- Tue 5 Jan morning: an old bicycle asks why father still rides it when a scooter stands at home. The daughter learns on the scooter. Evening: SERIES B, part 3.
- Wed 6 Jan morning: two shoes with different laces ask why. Two brothers share what they have. Evening: SERIES B, part 4, the end.

### Series in parts (user asked 2026-12-31: historical data and old stories, told part by part, each part ending in suspense)
This section wins over "original stories only", "no real people", "no repeated characters or plot" and the 15-20 s length, but ONLY for series parts. Everything else stays (no politics, religion, caste, violence, earning or medical claims).
- Old tales: public-domain folk tales only, in our own words, dialogue and drawings. Never the text, look or music of a book, comic, show or film.
- History: real, checked facts from at least two good sources; put the links in log.json ("sources"). Only people who died long ago, shown with respect. Never invent a quote: a talking object (letter, lamp, ship) tells the story, and what a real person says is only what the sources state.
- 18-25 s per part. On frame 0 the hook title and a small badge "भाग 1/3". Parts 2 and later open with a recap of at most 2 seconds, so a new viewer understands.
- Every part answers its own first question and then opens a new one in the last 2-3 seconds. Cut at the most curious moment. The next part really gives the answer, in its first 6 seconds. No false suspense.
- Last line on screen: when the next part comes ("अगला भाग कल सुबह 9 बजे"). In the last part instead the thought of the story.
- Same characters, colours and title style inside one series, but new scenes and camera in every part. The two series must look clearly different from each other and from the talk reels.
- Description: "भाग 1/3" first, the open question, "आपको क्या लगता है? कमेंट में लिखिए", when the next part comes, 3 to 5 hashtags. In part 2 and later say where part 1 is: "भाग 1 हमारे Page पर है".
- log.json: "format": "series", "series": "A" or "B", "part": "1/3", "hook", "ending".
- If a part was not posted, the next free slot in the series' own slots takes it. Never post part N+1 before part N.

SERIES A, "ठंडी रात का इनाम" (old Indian folk tale of the far lamp and the khichdi; no names: just राजा, a poor man रामू, चतुर मंत्री). Three parts:
 1. Thu 31 Dec 19:30. The king promises a reward to whoever stands outside all night in the winter cold. रामू does it. In the morning the king asks: how did you last? रामू: "मैं एक चीज़ देखता रहा..." The king's face changes. CUT: what did he see?
 2. Fri 1 Jan 9:00. It was one small lamp far away in the palace window. The king: then the lamp warmed you, no reward! The minister does not come to court next day: "खिचड़ी पक रही है". The king goes to look and stops, astonished. CUT: why does the pot hang so high?
 3. Sat 2 Jan 9:00. The fire is on the ground, the pot far up on a pole. "इतनी दूर से खिचड़ी पकेगी?" "अगर दूर के दीये से गर्मी मिल सकती है..." The king understands and gives रामू double. Thought: इंसाफ़ देर से सही, पर सही हो।

Series A tools (from part 1, reel 14): copy stories/14 as the start for parts 2 and 3 (not stories/talk). film.py has the string puppets puppet() with KING, RAMU, BITI (रामू's daughter, he does it for a warm quilt for her), MANTRI, the places night(), dawn(), court(), palace(lit=1) with the one lit window, mandala(), quilt() and the curtain stage(); audio.py has the folk music. Keep the voices in CAST. The minister has not spoken yet: give him a voice of his own in part 2. In part 1 the king already says "फिर तो कोई इनाम नहीं!" after रामू whispers to him; what रामू saw is not said, only hinted (lit window, glint in his eyes).

SERIES B, "वो चिट्ठी" (history: Srinivasa Ramanujan's letter of January 1913, told by the talking letter). Four parts, Sun 3 to Wed 6 Jan, 19:30. Check every fact again before writing; start with https://mathshistory.st-andrews.ac.uk/Biographies/Ramanujan/ .
 Facts from that page: clerk at Madras Port Trust from 1 March 1912; Hill had answered kindly, Hobson and Baker did not answer; letter January 1913; Hardy's reply 8 February 1913; sailed 17 March 1914; Royal Society election confirmed 2 May 1918. The page does not tell the taxi 1729 story, so find it in two good sources or leave it out. He did not travel at first for religious reasons: only say that he did not go at first, no comment on religion.
 1. A clerk in Madras sends pages of mathematics to England. Earlier letters to professors brought no real help. This one goes to one more man. CUT: will he open it or throw it away?
 2. G. H. Hardy reads it and first doubts it. That evening he looks again with his friend Littlewood. CUT: a fraud or a genius?
 3. The answer: genius. He is invited to Cambridge, but does not go at first. CUT: will he go?
 4. He sails in March 1914, and in 1918 becomes a Fellow of the Royal Society. The taxi number 1729 as the last surprise. Thought: एक चिट्ठी, एक कोशिश और।

On 7 January compare: plays and average watch of part 1 with the last part, and series with single stories; tell the user plainly and keep what works better.

## NOW, FIRST: twelve reels, six on Friday 2027-01-01 and six on Saturday 2027-01-02 (user confirmed 2026-12-30). On these two days this section wins over everything below and over the "two per day" limit.
- User's words: 6 reels a day, so 12, before 2 pm on Friday and Saturday, trending, with proper motivational thoughts.
- Slots, India time, each day: "0730", "morning" (9:00, the daily task), "1030", "1130", "1230", "1330" (the extra task, which starts at 6:55, 9:55, 10:55, 11:55 and 12:55). One reel per slot, six a day at most. The evening run finds its day full and posts nothing on these two days. A reel that is not ready before 14:00 is not posted.
- Reel number: the next free number in the newest main. Pull again just before committing.
- Format stays talk, 15-20 s, two or three voices. New for these twelve: the last spoken line (or the one before the loop line) is a motivational thought of under 9 words, said by a character, true to the story. The same thought is in the description.
- What our numbers say: a question to be answered plus a hidden act of love held people longest (02, 05: 5.7-6.0 s). Shouting panic without a question held them least (11: 1.7 s). So: an odd sight and a question in line 1, the answer near the end.
- Quality before number: a weak or broken reel is not posted, the slot stays empty and the user is told. The twelve must differ clearly in props, colours, setting, voices, title and caption, because Facebook lowers the reach of repetitive content.
- Theme per slot (check this week's trends first; a better trending pattern may replace the story if it repeats none of the others):
  - Fri 0730: a sleepy rooster and an alarm clock argue who wakes the village on the first morning. Thought: सूरज नहीं, इरादा जगाता है।
  - Fri morning: SERIES A, part 2 (wins over the diary, which is kept for later): a new 2027 diary is afraid of being left empty after five days, like the old ones. Thought: रोज़ एक पन्ना काफ़ी है।
  - Fri 1030: the fast second hand teases the slow hour hand of a clock. Thought: धीरे चलो, पर रुको मत।
  - Fri 1130: a seed in a dark flower pot thinks it was buried. Thought: दबे नहीं हो, बोए गए हो।
  - Fri 1230: the lowest step of a ladder is jealous of the top step. Thought: ऊपर का रास्ता नीचे से शुरू होता है।
  - Fri 1330: an umbrella forgotten in a cupboard asks why nobody needs it. Thought: हर चीज़ का अपना वक़्त आता है।
  - Sat 0730: a snail and a parcel van set out for the same house. Thought: देर से सही, पहुँचो ज़रूर।
  - Sat morning: SERIES A, part 3, the end (wins over the coin, which is kept for later): a one-rupee coin feels useless in a clay money box. No earning claims. Thought: छोटी शुरुआत भी शुरुआत है।
  - Sat 1030: a pencil is ashamed of its mistakes, the eraser gets smaller each time. Thought: गलती मिटती है, सीख रहती है।
  - Sat 1130: a patched kite is afraid of the wind before Uttarayan. Differ clearly from story 01. Thought: हवा सामने हो, तभी पतंग उड़ती है।
  - Sat 1230: a small key and a big hammer in front of a lock. Thought: ज़ोर नहीं, सही कोशिश चाहिए।
  - Sat 1330: a candle worries that lighting other candles makes it smaller. Thought: रोशनी बाँटने से घटती नहीं।
- After Saturday go back to 9:00 and 19:30, and compare these twelve with the others on 2027-01-04.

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
