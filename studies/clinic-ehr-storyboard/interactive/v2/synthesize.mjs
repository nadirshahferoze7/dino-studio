import { createHash } from "node:crypto";
import { spawnSync } from "node:child_process";
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, join, resolve } from "node:path";
import { Worker } from "node:worker_threads";
import { pathToFileURL } from "node:url";
import "./spoken.js";

const model = resolve(process.env.DINO_MODEL);
const runtime = resolve(process.env.DINO_TTS_RUNTIME);
const require = createRequire(join(runtime, "package.json"));
const pkg = dirname(require.resolve("@met4citizen/headtts/package.json"));
const dir = import.meta.dirname;
const lock = JSON.parse(readFileSync(join(dir, "voice-lock.json"), "utf8"));
for (const [file, sha] of Object.entries(lock.files)) {
  if (createHash("sha256").update(readFileSync(join(model, file))).digest("hex") !== sha) {
    throw new Error(`Model file checksum mismatch: ${file}`);
  }
}
if (require("@met4citizen/headtts/package.json").version !== lock.engineVersion) {
  throw new Error("Use the pinned HeadTTS version.");
}

const worker = new Worker(join(pkg, "modules/worker-tts.mjs"));
function request(message, expected) {
  return new Promise((resolve, reject) => {
    function receive(result) {
      if (result.type === expected || result.type === "error") {
        worker.off("message", receive);
        worker.off("error", fail);
        if (result.type === expected) resolve(result.data);
        else reject(new Error(JSON.stringify(result)));
      }
    }
    function fail(error) {
      worker.off("message", receive);
      reject(error);
    }
    worker.on("message", receive);
    worker.once("error", fail);
    worker.postMessage(message);
  });
}

const sampleRate = 24000;
const bytesPerSecond = sampleRate * 2;
const voices = Object.values(lock.cast).map(({ voice }) => voice);
const pause = Buffer.alloc(Math.round(bytesPerSecond * 0.25));
const lead = Buffer.alloc(Math.round(bytesPerSecond * 0.10));
const audioDir = join(dir, "audio");
mkdirSync(audioDir, { recursive: true });
const timings = [];

try {
  await request({ type: "connect", data: {
    transformersModule: pathToFileURL(require.resolve("@huggingface/transformers").replace(/\.cjs$/, ".mjs")).href, model, device: "cpu", dtype: "fp32",
    styleDim: 256, frameRate: 40, audioSampleRate: sampleRate, languages: ["en-us"],
    dictionaryPath: join(pkg, "dictionaries"), voicePath: join(model, "voices"),
    voices, deltaStart: -10, deltaEnd: 0, trace: 0,
  } }, "ready");

  for (const [sceneIndex, scene] of globalThis.clinicSpokenScenes.entries()) {
    const chunks = [lead];
    const cues = [];
    let offset = lead.length;
    for (const [lineIndex, [speaker, display, read]] of scene.lines.entries()) {
      const id = `${sceneIndex + 1}-${lineIndex + 1}`;
      const cast = lock.cast[speaker];
      console.log(`Reading ${id} · ${speaker}`);
      const result = await request({ type: "synthesize", id, data: {
        input: (read ?? display).replaceAll("’", "'"), voice: cast.voice,
        language: cast.language, speed: 1, audioEncoding: "pcm",
      } }, "audio");
      const pcm = Buffer.from(result.audio);
      if (pcm.length < 12000 || pcm.length % 2 || !pcm.some(byte => byte !== 0)) {
        throw new Error(`Invalid audio for scene-line ${id}`);
      }
      cues.push([offset / bytesPerSecond, (offset + pcm.length) / bytesPerSecond]);
      chunks.push(pcm, pause);
      offset += pcm.length + pause.length;
    }
    const mp3 = join(audioDir, `scene-${sceneIndex + 1}.mp3`);
    const encoded = spawnSync("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y",
      "-f", "s16le", "-ar", String(sampleRate), "-ac", "1", "-i", "pipe:0",
      "-codec:a", "libmp3lame", "-b:a", "32k", mp3], { input: Buffer.concat(chunks) });
    if (encoded.status !== 0) throw new Error(String(encoded.stderr ?? encoded.error));
    timings.push(cues);
  }
  writeFileSync(join(dir, "audio-cues.js"), `globalThis.clinicAudioCues = ${JSON.stringify(timings, null, 2)};\n`);
} finally {
  await worker.terminate();
}
