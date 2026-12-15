import os

TEXT = """LOCK verbatim:Sari,34;long-oval face1.4:1;tan skin,pores;black centre-part hair,widow's peak;thick straight brows,left split by 6mm scar;deep-brown almond eyes 1 eye-width apart,heavy lids,left squint;straight wide nose,round tip;full lips,thin upper,left corner higher;4mm mole below right eye.
STYLE/LIGHT verbatim:matte gouache,dry-brush grain;palette ONLY #1E3A3A #C96F2E #E8DCC3 #B03A2E;key upper-left45° 3200K,catchlight10 o'clock both eyes;teal rim right;contrast4:1,teal shadows,never black.Ambient never overrides.
TEMPLATE:LOCK+STYLE/LIGHT+[SCENE]+[POSE stand,weight left]+[WARDROBE rust jacket]+[CAMERA eye-level50mm waist-up].
SCENES:1 rainy night market,umbrella,glance back.2 desert bus-stop noon,fanning ticket.3 snowy cabin porch,chopping wood.Set changes;face/palette/light don't.
CHECK fail=redo:scar/mole sides,not younger/symmetric?eye-gap1?catchlights10?4 colours only,no gloss/blue eyes?teal rim+shadows,key left?5 unfused fingers?
REUSE:swap name+6 anchors=new face;keep rest."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
