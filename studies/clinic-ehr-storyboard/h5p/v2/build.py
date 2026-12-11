"""Add six synchronized, narrated H5P video scenes to the versioned branch graph."""
import json
import subprocess
import tempfile
import uuid
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
VOICE = STUDY / "interactive/v2"
ART = STUDY / "interactive/v1/panels"
STEPS = [
    ("Dino checks in", "Visit Rabbit Nurse", 7),
    ("At the second desk", "Compare the forms", 8),
    ("Two forms, one address", "Choose a change", 1),
    ("One shared record", "Choose a trial plan", 5),
    ("Test it at both desks", "Review your plan", 9),
    ("What you applied", "See your ending", -1),
]
GREEN, CREAM = "#173d32", "#fff9e9"
FONT = ImageFont.truetype("DejaVuSans.ttf", 34)
BOLD = ImageFont.truetype("DejaVuSans-Bold.ttf", 29)
RATE = 12


def studio_data(filename, key):
    script = "require(process.argv[1]); console.log(JSON.stringify(globalThis[process.argv[2]]))"
    return json.loads(subprocess.check_output(["node", "-e", script, str(VOICE / filename), key]))


def render(art, speaker, words, anchors, next_action=None):
    canvas = Image.new("RGB", (856, 750), CREAM)
    canvas.paste(art, (0, 0))
    draw = ImageDraw.Draw(canvas)
    if speaker:
        name = "Rabbit Nurse" if speaker == "Nurse" else speaker
        width = round(draw.textlength(name, font=BOLD)) + 32
        pos = anchors.get(speaker)
        x = round(856 * pos[0] / 100) if pos else 24
        y = round(540 * pos[1] / 100) if pos else 22
        left = max(8, min(x - width // 2, 848 - width)) if pos else x
        top = max(5, y - 60) if pos else y
        draw.rounded_rectangle((left, top, left+width, top+44), 12, fill=GREEN, outline=CREAM, width=2)
        draw.text((left+16, top+4), name, font=BOLD, fill="white")
        if pos:
            draw.polygon([(x-9,top+42),(x+9,top+42),(x,top+55)],fill=GREEN)
    if next_action:
        draw.rounded_rectangle((20, 16, 836, 132), 16, fill=GREEN)
        draw.text((42,26), "Your next step",font=BOLD,fill="#fae598")
        draw.text((42,72),next_action+"  ↗",font=FONT,fill="white")
    if words:
        lines = []
        for word in words.split():
            if lines and draw.textlength(lines[-1]+" "+word,font=FONT) <= 805:
                lines[-1] += " "+word
            else:
                lines.append(word)
        draw.multiline_text((24,555),"\n".join(lines),font=FONT,fill=GREEN,spacing=6)
    return canvas


def timecode(t):
    ms = round(t * 1000)
    return f"00:{ms//60000:02}:{ms//1000%60:02}.{ms%1000:03}"


def clip(scene, script, cues, files, temp):
    title, action, destination = STEPS[scene-1]
    sound = VOICE / f"audio/scene-{scene}.mp3"
    duration = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration",
                                              "-of","csv=p=0",str(sound)]))
    with Image.open(ART / f"scene-{scene}.webp") as original:
        art = original.convert("RGB")
    frames, tracks = [], ["WEBVTT", ""]
    for i, ((start,end), line) in enumerate(zip(cues,script["lines"],strict=True)):
        speaker, words = line[:2]
        frame = render(art, speaker, words, script.get("anchors",{}))
        path = temp / f"{scene}-{i}.png"
        frame.save(path)
        frames.append((path, start))
        tracks.extend([f"{timecode(start)} --> {timecode(end)}",
                       f"{'Rabbit Nurse' if speaker=='Nurse' else speaker}: {words}", ""])
    final = temp / f"{scene}-next.png"
    render(art, None, script["lines"][-1][1], {},action).save(final)
    frames.append((final, duration))
    commands = []
    for index,(path,start) in enumerate(frames):
        stop = frames[index+1][1] if index+1<len(frames) else duration+2
        commands.extend([f"file '{path}'",f"duration {stop-(start if index else 0):.4f}"])
    commands.append(f"file '{final}'")
    playlist = temp / "frames.txt"
    playlist.write_text("\n".join(commands)+"\n")
    video = temp / f"scene-{scene}.webm"
    subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-f","concat","-safe","0","-i",str(playlist),
                    "-i",str(sound),"-vf",f"fps={RATE},format=yuv420p","-c:v","libvpx-vp9","-crf","34","-b:v","0",
                    "-deadline","realtime","-cpu-used","6","-row-mt","1","-threads","2","-c:a","libopus","-b:a","56k",
                    str(video)],check=True)
    media=f"videos/scene-{scene}.webm"; track=f"files/scene-{scene}.vtt"
    files["content/"+media] = video.read_bytes()
    chapter=f"files/chapter-{scene}.vtt"
    files["content/"+chapter]=f"WEBVTT\n\n00:00:00.000 --> {timecode(duration+2)}\n{title}\n".encode()
    files["content/"+track] = "\n".join(tracks).encode()
    return {"type":{"library":"H5P.Video 1.6","params":{
        "sources":[{"path":media,"mime":"video/webm"}],"visuals":{"fit":True,"controls":True},
        "playback":{"autoplay":True,"loop":False},"a11y":[{"label":"Scene","kind":"chapters","srcLang":"en","track":{"path":chapter,"mime":"text/vtt"}},{"label":"English","kind":"captions",
        "srcLang":"en","track":{"path":track,"mime":"text/vtt"}}]},
        "subContentId":str(uuid.uuid5(uuid.NAMESPACE_URL,"woodland-clinic/h5p/v2/"+title)),
        "metadata":{"title":title,"license":"U","contentType":"Video"}},
        "showContentTitle":False,"proceedButtonText":action,"nextContentId":destination,
        "forceContentFinished":"disabled","contentBehaviour":"useBehavioural","feedback":{}}


def build():
    with zipfile.ZipFile(HERE.parent/"v1/Woodland_Clinic.h5p") as source:
        files={n:source.read(n) for n in source.namelist() if not n.startswith("content/audio/")}
    data=json.loads(files["content/content.json"]); graph=data["branchingScenario"]; nodes=graph["content"]
    positive=nodes[6]["feedback"]
    scripts=studio_data("spoken.js","clinicSpokenScenes"); cues=studio_data("audio-cues.js","clinicAudioCues")
    with tempfile.TemporaryDirectory() as work:
        clips=[clip(i+1,script,cues[i],files,Path(work)) for i,script in enumerate(scripts)]
    nodes[0], nodes[4], nodes[6]=clips[0],clips[3],clips[4]
    nodes.extend([clips[1],clips[2],clips[5]])
    nodes[9]["feedback"]=positive
    graph["l10n"]["startScreenButtonText"]="Start with sound"
    graph["startScreen"]["startScreenSubtitle"]="<p>Follow Dino through two desks. Listen, then use the arrow at the top right to continue. At each decision, choose what the team does next.</p>"
    meta=json.loads(files["h5p.json"])
    meta["preloadedDependencies"]=[dep for dep in meta["preloadedDependencies"] if dep["machineName"]!="H5P.Audio"]
    meta["preloadedDependencies"].insert(0,{"machineName":"H5P.Video","majorVersion":"1","minorVersion":"6"})
    for name,value in [("content/content.json",data),("h5p.json",meta)]:
        files[name]=json.dumps(value,ensure_ascii=False,indent=2).encode()
    with zipfile.ZipFile(HERE/"Woodland_Clinic.h5p","w") as out:
        for name,value in sorted(files.items()):
            out.writestr(zipfile.ZipInfo(name,(2026,12,11,0,0,0)),value,compress_type=zipfile.ZIP_DEFLATED)


if __name__=="__main__":
    build()
