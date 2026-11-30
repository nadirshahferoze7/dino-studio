from pathlib import Path
import wave
root=Path(__file__).resolve().parent
with wave.open(str(root.parent/'v0.9.7-depth/media/kindness.wav')) as src:
    rate=src.getframerate()
    assert (rate,src.getnchannels(),src.getsampwidth())==(24000,1,2)
    src.setpos(11*rate)
    dialogue=src.readframes(src.getnframes()-src.tell())
with wave.open(str(root/'Voice.wav'),'wb') as out:
    out.setparams((1,2,rate,0,'NONE',''))
    out.writeframes(bytes(rate*2)+dialogue+bytes(round(2.25*rate)*2))
