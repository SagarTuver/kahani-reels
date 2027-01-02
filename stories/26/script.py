# (scene, Hindi line, pause after, who)   रोटी पर मोमबत्ती क्यों?
CAST={ # रोटी (puffed phulka on a stack, worried aunty), मोमबत्ती (small candle stuck in her), टिन्नी (girl with two hair buns), काका (night guard of the building); neighbours and their candles without lines
"R":dict(voice="hf_beta",pitch=0,speed=1.27),
"M":dict(voice="hf_alpha",pitch=6,speed=1.24),
"T":dict(voice="hf_beta",pitch=5,speed=1.2),
"K":dict(voice="hm_omega",pitch=-3,speed=1.22),
}
S=[
(1,"मेरे ऊपर मोमबत्ती क्यों लगाई?",.2,"R"),
(2,"श्श! आज किसी का जन्मदिन है!",.35,"M"),
(3,"बाप रे! सबको मेरी ही लौ चाहिए!",.2,"M"),
(4,"मत दे! तू ख़त्म हो जाएगी!",.2,"R"),
(5,"देखो! मैं तो ज़रा भी नहीं घटी!",.3,"M"),
(6,"इतनी रोशनी? किसके लिए?",.3,"K"),
(7,"आपके लिए काका! जन्मदिन मुबारक!",.5,"T"),
(8,"रोशनी बाँटने से घटती नहीं।",.35,"M"),
(9,"पर मुझे मत बाँटना!",.85,"R"),
]
PRE={3:.3,5:.6,6:.3}
SFX=[(1,"boing"),(2,"ting"),(3,"off"),(4,"heart"),(5,"shine"),(6,"rise"),(7,"morning"),(8,"heart"),(9,"pop")]
