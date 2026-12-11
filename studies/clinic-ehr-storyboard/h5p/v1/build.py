"""Build the editable Woodland Clinic H5P from the versioned clinic assets."""
import io
import json
import uuid
import zipfile
from html import escape
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
TITLE = "Woodland Clinic: Why Am I Giving My Details Again?"
FILES = {}
ALT = {
    1: "Bird opens Dino’s paper file at reception.",
    2: "Rabbit Nurse holds a separate paper form as Dino looks back at her.",
    3: "Both paper forms show Dino’s address, 12 Fern Lane.",
    4: "Rabbit Nurse and Dino look at the shared record on her screen.",
    5: "Bird and Rabbit Nurse discuss how to run the trial.",
    6: "Dino, Bird and Rabbit Nurse gather together at the clinic.",
}
LIBRARIES = {
    "FontAwesome": "4.5", "H5P.FontIcons": "1.0", "H5P.JoubelUI": "1.3",
    "H5P.Transition": "1.0", "H5P.AdvancedText": "1.1", "H5P.Image": "1.1",
    "H5P.Audio": "1.5", "H5P.CoursePresentation": "1.25",
    "H5P.BranchingQuestion": "1.0", "H5P.BranchingScenario": "1.8",
}


def image_file(scene):
    path = f"images/scene-{scene}.jpg"
    with Image.open(STUDY / f"interactive/v1/panels/scene-{scene}.webp") as art:
        width, height = art.size
        if path not in FILES:
            buffer = io.BytesIO()
            art.convert("RGB").save(buffer, format="JPEG", quality=92, optimize=True)
            FILES[path] = buffer.getvalue()
    return {"path": path, "mime": "image/jpeg", "width": width, "height": height}


def action(name, title, params):
    return {
        "library": f"{name} {LIBRARIES[name]}", "params": params,
        "subContentId": str(uuid.uuid5(uuid.NAMESPACE_URL, "woodland-clinic/h5p/v1/" + name + "/" + title)),
        "metadata": {"title": title, "license": "U", "contentType": name.split(".")[-1]},
    }


def element(widget, x, y, width, height):
    return {"action": widget, "x": x, "y": y, "width": width, "height": height,
            "backgroundOpacity": 0, "displayAsButton": False, "invisible": False,
            "alwaysDisplayComments": False, "buttonSize": "big", "goToSlideType": "specified"}


def slide(scene, title, lines, voiced=False):
    art = action("H5P.Image", title, {"file": image_file(scene), "alt": ALT[scene], "decorative": False})
    paragraphs = []
    for speaker, words in lines:
        label = f"<strong>{escape(speaker)}</strong> " if speaker else ""
        if speaker:
            words = f"“{words}”"
        paragraphs.append(f"<p>{label}{escape(words)}</p>")
    text = action("H5P.AdvancedText", title, {"text": "".join(paragraphs)})
    elements = [element(art, 1, 18, 51, 64), element(text, 54, 5, 44, 74 if voiced else 90)]
    if voiced:
        audio_path = f"audio/scene-{scene}.mp3"
        FILES[audio_path] = (STUDY / f"interactive/v2/{audio_path}").read_bytes()
        audio = action("H5P.Audio", title, {"files": [{"path": audio_path, "mime": "audio/mpeg"}],
                       "playerMode": "minimalistic", "autoplay": False, "controls": True,
                       "fitToWrapper": True, "playAudio": f"Play {title}", "pauseAudio": f"Pause {title}"})
        elements.append(element(audio, 54, 80, 9, 17))
        elements.append(element(action("H5P.AdvancedText", title + " audio label", {"text": "<p>Listen</p>"}), 65, 81, 31, 15))
    return {"slideBackgroundSelector": {"fillSlideBackground": "#fffaf2"},
            "elements": elements, "keywords": [{"main": title}]}


def scene_node(title, slides, destination, button, ending=None):
    widget = action("H5P.CoursePresentation", title, {
        "presentation": {"slides": slides, "keywordListEnabled": False,
                         "globalBackgroundSelector": {"fillGlobalBackground": "#fffaf2"}},
        "override": {"hideSummarySlide": True, "activeSurface": False, "enablePrintButton": False},
    })
    return {"type": widget, "showContentTitle": False, "nextContentId": destination,
            "forceContentFinished": "enabled" if len(slides) > 1 else "disabled",
            "contentBehaviour": "useBehavioural", "proceedButtonText": button, "feedback": ending or {}}


def question(title, prompt, alternatives):
    return {"type": action("H5P.BranchingQuestion", title, {"branchingQuestion": {
        "question": f"<p>{escape(prompt)}</p>", "alternatives": alternatives}}),
        "showContentTitle": False, "forceContentFinished": "disabled", "contentBehaviour": "useBehavioural"}


def option(text, destination, feedback=None):
    return {"text": text, "nextContentId": destination, "feedback": feedback or {}}


def ending(title, body, scene):
    return {"title": title, "subtitle": f"<p>{escape(body)}</p>", "image": image_file(scene)}


def package():
    # Node numbers are H5P's zero-based destinations. Both feedback paths return to 1.
    nodes = [
        scene_node("The two desks", [
            slide(1, "Dino checks in", [
                ("", "Bird finds Dino’s paper file using his medical record (MR) number."),
                ("Bird", "Your address?"), ("Dino", "12 Fern Lane."),
                ("", "You’re the clinic’s improvement lead. Watch what happens at both desks.")], True),
            slide(2, "At the second desk", [
                ("", "Nurse opens a separate paper form."), ("Rabbit Nurse", "Your address?"),
                ("Dino", "Why am I giving my details again? I just gave them at reception.")], True),
        ], 1, "Choose a change"),
        question("Where is the duplicate work?", "Which step would you change at Woodland Clinic?", [
            option("Change how Bird finds Dino’s paper file.", 2),
            option("Let Rabbit Nurse use the address Bird already recorded.", 4),
            option("Remove the identity check at the second desk.", 3)]),
        scene_node("Look at the two forms", [slide(3, "Two forms, one address", [
            ("", "Bird found the right file. Look at what both desks wrote."),
            ("Reception", "12 Fern Lane."), ("Second desk", "12 Fern Lane."),
            ("", "Changing the lookup still leaves two people copying one address.")])], 1, "Try another change"),
        scene_node("What does the identity check do?", [slide(2, "Two jobs at this desk", [
            ("", "Rabbit Nurse uses the identity check to confirm whose record she has."),
            ("", "Now look at the address field. The second form still needs someone to copy it.")])], 1, "Try another change"),
        scene_node("One shared record", [slide(4, "One shared record", [
            ("", "You suggest a shared electronic health record (EHR). Bird enters the address once."),
            ("Rabbit Nurse", "I’ll find your record by MR number, confirm your identity and check your saved address."),
            ("", "Which plan sets up a trial the clinic can evaluate?")], True)], 5, "Plan the trial"),
        question("Plan Tuesday’s trial", "Which plan would you approve for Tuesday morning at both desks?", [
            option("Compare time and errors on Monday and Tuesday. Let the team decide who will organise it.", -1,
                   ending("Who’s leading on Tuesday?", "Bird thought Rabbit Nurse was organising the trial. Rabbit Nurse thought Bird was. Name one person to lead it before the first patient arrives.", 5)),
            option("Bird leads. Rabbit Nurse records time per patient and address errors on Tuesday only.", -1,
                   ending("Was Tuesday better?", "Rabbit Nurse has Tuesday’s figures. Dino asks how they compare with the paper process. Without Monday’s figures, the team can’t tell whether the change helped.", 6)),
            option("Bird leads. Rabbit Nurse compares time per patient and address errors on Monday and Tuesday.", 6)]),
        scene_node("Test it at both desks", [slide(5, "Monday and Tuesday", [
            ("Bird", "I’ll organise Tuesday morning’s trial."),
            ("Rabbit Nurse", "I’ll compare time per patient and address errors with Monday’s paper process.")], True)],
            -1, "Finish the trial plan", ending("Ready to compare", "You kept the identity check and removed the second transcription. Bird owns the trial. Rabbit Nurse will compare the same two measures across both days. The results will tell the team what to do next.", 6)),
    ]
    content = {"branchingScenario": {
        "title": TITLE, "content": nodes,
        "startScreen": {"startScreenTitle": TITLE, "startScreenImage": image_file(1), "startScreenAltText": ALT[1],
                        "startScreenSubtitle": "<p>You’re Woodland Clinic’s improvement lead. Follow Dino through two desks, choose one change, and plan a small test.</p>"},
        "endScreens": [{"contentId": -1, "endScreenTitle": "Woodland Clinic", "endScreenSubtitle": "", "endScreenImage": image_file(6), "endScreenScore": 0}],
        "behaviour": {"enableBackwardsNavigation": False, "forceContentFinished": False, "randomizeBranchingQuestions": False},
        "scoringOptionGroup": {"scoringOption": "no-score", "includeInteractionsScores": False},
        "l10n": {"startScreenButtonText": "Follow Dino", "endScreenButtonText": "Try another path",
                 "disableProceedButtonText": "Visit the second desk first", "fullscreenAria": "Fullscreen"}}}
    deps = [{"machineName": lib, "majorVersion": version.split(".")[0], "minorVersion": version.split(".")[1]}
            for lib, version in LIBRARIES.items()]
    meta = {"title": TITLE, "language": "en", "defaultLanguage": "en", "mainLibrary": "H5P.BranchingScenario",
            "license": "U", "embedTypes": ["iframe"], "preloadedDependencies": deps}
    files = {"content/" + path: data for path, data in FILES.items()}
    for path, data in [("content/content.json", content), ("h5p.json", meta)]:
        files[path] = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
    with zipfile.ZipFile(HERE / "Woodland_Clinic.h5p", "w") as output:
        for path, data in sorted(files.items()):
            entry = zipfile.ZipInfo(path, (2026, 12, 11, 0, 0, 0))
            output.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)


if __name__ == "__main__":
    package()
