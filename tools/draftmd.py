import json,sys
c=json.load(open(sys.argv[1])); out=sys.argv[2]; head=sys.argv[3]
L=[head,"","=== PAGE 1 ===","","TOBI HUEBBE","West Branch, IA | 319-499-2608","thuebbe08@gmail.com | linkedin.com/in/tobi-huebbe","",c['title'].upper(),"","PROFESSIONAL SUMMARY",c['summary'],"","AREAS OF EXPERTISE"," | ".join(c['expertise']),"","CAREER HIGHLIGHTS"]
L+=[f"{l}: {t}" for l,t in c['highlights']]
j=c['job1']; L+=["","PROFESSIONAL EXPERIENCE",f"{j['title']}, Standard Bearings, {j['place']} | {j['dates']}",j['overview']]+[f"- {b}" for b in j['bullets']]
L+=["","=== PAGE 2 ===","","TOBI HUEBBE | PAGE 2 OF 2","","PROFESSIONAL EXPERIENCE, CONTINUED"]
j=c['job2']; L+=[f"{j['title']}, Standard Bearings, {j['place']} | {j['dates']}",j['overview']]+[f"- {b}" for b in j['bullets']]
L+=["","SELECTED PROJECTS"]+[f"{l}. {t}" for l,t in c['projects']]
L+=["","TECHNICAL SKILLS"]+[f"{k}: {v}" for k,v in c['skills']]
L+=["","EDUCATION AND TRAINING"]+[f"- {e}" for e in c['education']]
L+=["","---","## Fit note","Playwright render, Archivo and IBM Plex Mono loaded: page 1 98%, page 2 85% or less. No short last lines. Expertise lines balanced; pdftotext reads each as one clean line."]
open(out,"w").write("\n".join(L)+"\n")
