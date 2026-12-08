"use strict";

const scenes = [
  {
    stage: "Before · Paper records",
    title: "Dino checks in",
    art: "Dino talks with Bird at the reception desk, where Bird has opened the paper record.",
  },
  {
    stage: "Before · The next desk",
    title: "Why Am I Giving My Details Again?",
    art: "At the second desk, Dino faces Nurse, who has a separate paper form.",
  },
  {
    stage: "Your decision",
    title: "What would you change?",
    art: "Two separate paper forms both show the same address, 12 Fern Lane.",
    decision: {
      options: [
        ["lookup", "Using the MR number to find Dino’s record."],
        ["duplicate", "Writing the same address on a second form."],
        ["verification", "Checking Dino’s identity at the second desk."],
      ],
      answer: "duplicate",
      feedback: {
        lookup: "The MR number helps staff find the right record. Writing the address on a second form repeats work. Keep the record lookup and identity check.",
        duplicate: "The second transcription repeats work and creates another chance for a copying error. A shared record can remove that step while Nurse still confirms Dino’s identity.",
        verification: "Nurse’s identity check still serves a purpose. Writing the same address on a second form duplicates work. Keep the identity check and use the saved address.",
      },
    },
  },
  {
    stage: "Proposed change · EHR trial",
    title: "One shared record",
    art: "Dino listens at the second desk while Nurse checks the computer record.",
    decision: {
      options: [
        ["baseline", "Test both desks on Tuesday and compare them with Monday. Let staff organise it among themselves."],
        ["after", "Ask Bird to lead Tuesday’s trial at both desks. Record time per patient and address errors on Tuesday only."],
        ["trial", "Ask Bird to lead Tuesday’s trial at both desks. Have Nurse compare time per patient and address errors with Monday’s paper process."],
      ],
      answer: "trial",
      feedback: {
        baseline: "The two-desk comparison is a good start. Give Bird ownership and have Nurse compare the same measures, time per patient and address errors, on both days.",
        after: "Bird gives the trial a clear owner. Measure time per patient and address errors during Monday’s paper process too, so Nurse has a baseline to compare with Tuesday.",
        trial: "Bird owns the Tuesday trial at both desks. Nurse compares the same two measures with Monday’s paper process to see what changed.",
      },
    },
  },
  {
    stage: "Your trial",
    title: "Test it at both desks",
    art: "Bird and Nurse discuss the trial plan together.",
  },
  {
    stage: "What you applied",
    title: "Three parts of the change",
    art: "Dino, Bird and Nurse are together at the clinic. Dino has a small smile.",
  },
];

const scene = document.querySelector(".scene");
const artwork = document.querySelector("#scene-art");
const stage = document.querySelector("#stage");
const heading = document.querySelector("#scene-title");
const story = document.querySelector("#story");
const listen = document.querySelector("#listen");
const track = document.querySelector("#voice-track");
const audioError = document.querySelector("#audio-error");
const imageSpeaker = document.querySelector("#image-speaker");
const progress = document.querySelector("#progress");
const progressLabel = document.querySelector("#progress-label");
const form = document.querySelector("#decision");
const fieldset = document.querySelector("#choices");
const prompt = document.querySelector("#prompt");
const options = document.querySelector("#options");
const commit = document.querySelector("#commit");
const feedback = document.querySelector("#feedback");
const back = document.querySelector("#back");
const next = document.querySelector("#next");
const restart = document.querySelector("#restart");

let index = 0;
const answers = new Map();
let cueTargets = [];
let activeLine = -1;
let frame = 0;
let playbackRequest = 0;

function clearSpeaker() {
  cueTargets[activeLine]?.removeAttribute("aria-current");
  activeLine = -1;
  imageSpeaker.hidden = true;
}

function resetAudio() {
  playbackRequest += 1;
  track.pause();
  cancelAnimationFrame(frame);
  clearSpeaker();
  audioError.hidden = true;
  listen.textContent = "Play scene audio";
  track.src = `audio/scene-${index + 1}.mp3`;
}

function renderScript() {
  story.replaceChildren();
  cueTargets = globalThis.clinicSpokenScenes[index].lines.map(([speaker, line, , place]) => {
    if (place === "prompt") return prompt;
    const row = document.createElement("p");
    row.className = "spoken-line";
    if (speaker !== "Narrator") {
      const label = document.createElement("strong");
      label.className = "line-speaker";
      label.textContent = speaker === "Nurse" ? "Rabbit Nurse" : speaker;
      row.append(label, document.createTextNode(` “${line}”`));
    } else {
      row.textContent = line;
    }
    story.append(row);
    return row;
  });
}

function updateSpeaker() {
  if (track.paused || track.ended) return;
  const time = track.currentTime;
  const cue = globalThis.clinicAudioCues[index].findIndex(([start, end]) => time >= start && time < end);
  if (cue !== activeLine) {
    clearSpeaker();
    if (cue !== -1) {
      activeLine = cue;
      cueTargets[cue].setAttribute("aria-current", "true");
      const script = globalThis.clinicSpokenScenes[index];
      const [speaker] = script.lines[cue];
      const anchor = script.anchors?.[speaker];
      imageSpeaker.dataset.speaker = speaker;
      imageSpeaker.textContent = speaker === "Nurse" ? "Rabbit Nurse" : speaker;
      if (anchor) {
        imageSpeaker.style.setProperty("--speaker-x", `${anchor[0]}%`);
        imageSpeaker.style.setProperty("--speaker-y", `${anchor[1]}%`);
      }
      imageSpeaker.hidden = false;
    }
  }
  frame = requestAnimationFrame(updateSpeaker);
}

listen.addEventListener("click", async () => {
  if (!track.paused) {
    track.pause();
    return;
  }
  const request = ++playbackRequest;
  if (track.error) track.load();
  if (track.ended) track.currentTime = 0;
  audioError.hidden = true;
  try {
    await track.play();
  } catch {
    if (request === playbackRequest) audioError.hidden = false;
  }
});

track.addEventListener("playing", () => {
  if (track.paused) return;
  cancelAnimationFrame(frame);
  listen.textContent = "Pause audio";
  updateSpeaker();
});

function stopHighlight() {
  cancelAnimationFrame(frame);
  clearSpeaker();
}

track.addEventListener("waiting", stopHighlight);
track.addEventListener("pause", () => {
  if (!track.paused) return;
  stopHighlight();
  if (track.currentTime > 0 && !track.ended) listen.textContent = "Resume audio";
});
track.addEventListener("ended", () => {
  if (!track.ended) return;
  stopHighlight();
  listen.textContent = "Replay scene audio";
});

function addParagraph(parent, text, bold = false) {
  const paragraph = document.createElement("p");
  const content = bold ? paragraph.appendChild(document.createElement("strong")) : paragraph;
  content.textContent = text;
  parent.append(paragraph);
}

function showFeedback(decision, answer) {
  const correct = answer === decision.answer;
  feedback.replaceChildren();
  feedback.dataset.correct = String(correct);
  addParagraph(feedback, correct ? "Correct · 1 point" : "Review this choice · 0 points", true);
  addParagraph(feedback, decision.feedback[answer]);
  feedback.hidden = false;
}

function render(moveFocus = true) {
  const current = scenes[index];
  const last = index === scenes.length - 1;
  const decision = current.decision;
  const answer = answers.get(index);
  scene.hidden = false;
  resetAudio();
  artwork.src = `../v1/panels/scene-${index + 1}.webp`;
  artwork.alt = current.art;
  stage.textContent = current.stage;
  heading.textContent = current.title;
  renderScript();
  progress.value = index + 1;
  progressLabel.textContent = `Scene ${index + 1} of ${scenes.length}`;
  back.hidden = index === 0;
  next.hidden = last || Boolean(decision && !answer);
  restart.hidden = !last;
  feedback.hidden = true;
  feedback.replaceChildren();
  delete feedback.dataset.correct;
  form.hidden = !decision;
  options.replaceChildren();

  if (decision) {
    prompt.textContent = globalThis.clinicSpokenScenes[index].lines.find(line => line[3] === "prompt")[1];
    fieldset.disabled = Boolean(answer);
    commit.hidden = Boolean(answer);
    commit.disabled = true;
    for (const [value, label] of decision.options) {
      const option = document.createElement("label");
      option.className = "option";
      const radio = document.createElement("input");
      radio.type = "radio";
      radio.name = "answer";
      radio.value = value;
      radio.checked = value === answer;
      option.append(radio, document.createTextNode(label));
      options.append(option);
    }
    if (answer) showFeedback(decision, answer);
  }

  if (last) {
    const assessed = scenes.flatMap(({ decision }, position) => decision ? [[position, decision]] : []);
    const score = assessed.filter(([position, question]) => answers.get(position) === question.answer).length;
    addParagraph(feedback, `Your score · ${score} of ${assessed.length}`, true);
    feedback.hidden = false;
  }

  if (moveFocus) {
    heading.focus({ preventScroll: true });
    window.scrollTo(0, 0);
  }
}

form.addEventListener("change", () => {
  commit.disabled = !form.querySelector("input:checked");
});

form.addEventListener("submit", event => {
  event.preventDefault();
  const decision = scenes[index].decision;
  const selected = form.querySelector("input:checked");
  if (!decision || !selected || answers.has(index)) return;

  track.pause();
  answers.set(index, selected.value);
  fieldset.disabled = true;
  commit.hidden = true;
  showFeedback(decision, selected.value);
  next.hidden = false;
  feedback.focus();
});

back.addEventListener("click", () => {
  if (index > 0) {
    index -= 1;
    render();
  }
});

next.addEventListener("click", () => {
  if (next.hidden) return;
  index += 1;
  render();
});

restart.addEventListener("click", () => {
  answers.clear();
  index = 0;
  render();
});

render(false);
