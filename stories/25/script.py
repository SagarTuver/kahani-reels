# (scene, Hindi line, pause after, who)   बकरी के गले में चाबी?
CAST={ # हथौड़ा (boastful hammer with a moustache), चाबी (little brass key on a goat's neck), गोलू (grandson); नानी, चंपा बकरी and the lock without lines
"H":dict(voice="hm_omega",pitch=-3,speed=1.2),
"K":dict(voice="hf_beta",pitch=5,speed=1.18),
"B":dict(voice="hf_alpha",pitch=5,speed=1.12),
}
S=[
(1,"बकरी के गले में चाबी किसने बाँधी?",.2,"H"),
(2,"अरे! नानी तो मुझे ही ढूँढ रही हैं!",.25,"K"),
(3,"हटो! ताला मैं तोड़ता हूँ!",.55,"H"),
(4,"हाय! ये तो हिला तक नहीं!",.25,"H"),
(5,"अब मेरी बारी!",.95,"K"),
(6,"नानी चाबी भूल जाती हैं, चंपा को नहीं!",.55,"B"),
(7,"ज़ोर नहीं, सही कोशिश चाहिए।",.5,"K"),
(8,"अरे! मेरा हत्था मत खाओ!",.9,"H"),
]
PRE={4:.3}
SFX=[(1,"bleat"),(2,"clink"),(3,"zoomup"),(4,"clang"),(5,"unlock"),(6,"morning"),(7,"heart"),(8,"munch")]
