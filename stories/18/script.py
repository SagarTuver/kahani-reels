# (scene, Hindi line, pause after, who)   खाली गमले को मफ़लर?
CAST={ # चिड़िया (curious brown sparrow), बीज (small marigold seed in the dark soil, later the flower), लड़का (boy who gave away his own muffler); his grandmother without lines
"P":dict(voice="hf_alpha",pitch=5,speed=1.16),
"N":dict(voice="hm_psi",pitch=5,speed=1.1),
"B":dict(voice="hf_beta",pitch=2,speed=1.08),
}
S=[
(1,"खाली गमले को मफ़लर किसने पहनाया?",.15,"P"),
(2,"खाली नहीं है! मैं नीचे दबा हूँ!",.2,"N"),
(3,"हाय! तुम्हें किसने दबाया?",.15,"P"),
(4,"पता नहीं... बस अँधेरा है।",.25,"N"),
(5,"श्श्श! कोई आ रहा है!",.3,"P"),
(6,"मेरा मफ़लर गरम है ना?",.35,"B"),
(7,"दबे नहीं हो, बोए गए हो।",.35,"P"),
(8,"दादी! आपका गेंदा खिल गया!",.3,"B"),
(9,"अब मफ़लर तुम पहनो!",.6,"N"),
]
PRE={8:1.45}  # seconds of silent picture before the line (the seed grows)
SFX=[(1,"chirp"),(2,"boing"),(3,"chirp"),(4,"drop"),(5,"steps"),(6,"wind"),(7,"heart"),(8,"grow"),(9,"shine")]
