# (scene, Hindi line, pause after, who). Replace everything: this is only a sound test, never publish it.
CAST={ # voice: hm_omega hm_psi hf_alpha hf_beta; pitch in semitones (-5 deep .. +6 tiny); speed
"A":dict(voice="hm_omega",pitch=-3,speed=1.05),
"B":dict(voice="hf_alpha",pitch=3,speed=1.12),
}
S=[
(1,"अरे, तू यहाँ क्या कर रहा है?",.1,"A"),
(1,"मैं तो आज ही आया हूँ!",.2,"B"),
(2,"तो सुन, यहाँ मेरा राज चलता है।",.3,"A"),
]
MOOD="fun"   # fun | tense | warm ; TURN = scene where the music becomes warm
TURN=2
SFX=[(1,"pop"),(2,"boing")]  # (scene, whoosh | pop | boing | hit)
