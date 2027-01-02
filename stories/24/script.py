# (scene, Hindi line, pause after, who)   धुंध में पतंग?
CAST={ # केकड़ा (nosy red crab), पतंग (patched pink kite, scared), मछुआरे की बिटिया (yellow raincoat), पापा (fisherman lost in the fog)
"C":dict(voice="hm_psi",pitch=3,speed=1.27),
"K":dict(voice="hf_beta",pitch=4,speed=1.25),
"G":dict(voice="hf_alpha",pitch=4,speed=1.19),
"F":dict(voice="hm_omega",pitch=-2,speed=1.17),
}
S=[
(1,"इतनी धुंध में पतंग कौन उड़ाता है?",.2,"C"),
(2,"मत छोड़ो! मैं पहले से फटी हूँ!",.2,"K"),
(3,"डर मत! किसी को रास्ता दिखाना है।",.25,"G"),
(4,"पर हवा तो सामने से है!",.75,"K"),
(5,"अरे! ये तो और ऊपर चली गई!",.35,"C"),
(6,"वो रही रोशनी! घर उधर है!",.45,"F"),
(7,"पापा! आप आ गए!",.55,"G"),
(8,"हवा सामने हो, तभी पतंग उड़ती है।",.4,"K"),
(9,"तो मुझे भी उड़ाओ ना!",.75,"C"),
]
PRE={6:.35}
SFX=[(1,"foghorn"),(2,"boing"),(3,"heart"),(4,"wind"),(5,"rise"),(6,"shine"),(7,"splash"),(8,"morning"),(9,"pop")]
