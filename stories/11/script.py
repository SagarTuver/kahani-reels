# (scene, Hindi line, pause after, who)
CAST={ # फ़ोन (panicky phone), चार्जर (old taped charger), स्विच (sleepy wall switch)
"P":dict(voice="hf_beta",pitch=4,speed=1.18),
"K":dict(voice="hm_omega",pitch=-1,speed=1.17),
"W":dict(voice="hm_psi",pitch=-5,speed=1.02),
}
S=[
(1,"जल्दी करो! दो परसेंट बचा है!",.12,"P"),
(2,"आ गया! बस गर्दन टेढ़ी रखना!",.15,"K"),
(3,"दिन भर रील किसने चलाई?",.15,"K"),
(4,"मैंने नहीं! मालिक के अँगूठे ने!",.2,"P"),
(5,"आह! सुबह तक पूरा सौ!",1.0,"P"),
(6,"हैं? ये तो एक परसेंट है!",.15,"P"),
(7,"मैं तो रात भर लगा रहा!",.2,"K"),
(8,"भाई, मुझे तो किसी ने दबाया ही नहीं!",.35,"W"),
(9,"जल्दी करो!",.2,"P"),
]
MOOD="fun"
TURN=99
SFX=[(1,"alarm"),(2,"whoosh"),(3,"pop"),(4,"boing"),(5,"clink"),(6,"hit"),(7,"boing"),(8,"yawn"),(9,"alarm")]
