# (scene, Hindi line, pause after, who)   माँ छुपकर क्या लिखती है?
CAST={ # पेंसिल (turquoise pencil, curious), रबर (pink eraser in a blue sleeve, gets smaller), मुन्नी (girl with round red glasses)
"P":dict(voice="hf_beta",pitch=3,speed=1.2),
"R":dict(voice="hm_omega",pitch=2,speed=1.2),
"M":dict(voice="hf_alpha",pitch=5,speed=1.2),
}
S=[
(1,"माँ आधी रात को छुपकर क्या लिखती है?",.15,"P"),
(2,"श्श! मुन्नी को पता न चले!",.22,"R"),
(3,"उफ़! फिर गलत लिख दिया।",.15,"P"),
(4,"तू लिखती जा, मैं मिटाता हूँ।",.35,"R"),
(5,"अरे! तू तो आधा रह गया!",.15,"P"),
(5,"पर माँ के अक्षर देख!",.45,"R"),
(6,"माँ! ये शाबाशी आपने लिखी?",.45,"M"),
(7,"गलती मिटती है, सीख रहती है।",.45,"R"),
(8,"अब पापा भी सीखेंगे?",.12,"P"),
(8,"फिर तो नया रबर मँगवाओ!",.45,"R"),
]
PRE={}
SFX=[(1,"scribble"),(2,"pop"),(3,"boing"),(4,"rub"),(5,"cricket"),(6,"morning"),(7,"heart"),(8,"scribble")]
