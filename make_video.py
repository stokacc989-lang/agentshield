import subprocess, os, json, textwrap
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/slay-hacks/agentshield")
TMP = os.path.join(BASE, "video_tmp"); os.makedirs(TMP, exist_ok=True)
PIPER = os.path.expanduser("~/workspace/.venvs/tts/bin/piper")
MODEL = os.path.join(TMP, "en_US-lessac-medium.onnx")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def card(path, title, subtitle, footer):
    img = Image.new("RGB", (1920,1080), (11,16,32))
    d = ImageDraw.Draw(img)
    for i in range(1080):
        d.line([(0,i),(1920,i)], fill=(int(11+10*i/1080), int(16+8*i/1080), int(32+30*i/1080)))
    ft = ImageFont.truetype(FB, 110); fs = ImageFont.truetype(FR, 50); ff = ImageFont.truetype(FR, 38)
    d.rounded_rectangle([790,150,1130,490], radius=40, fill=(108,140,255))
    d.text((960,320), "AS", font=ft, fill=(255,255,255), anchor="mm")
    d.text((960,620), title, font=ft, fill=(238,241,255), anchor="mm")
    d.text((960,725), subtitle, font=fs, fill=(166,176,216), anchor="mm")
    d.text((960,960), footer, font=ff, fill=(120,132,180), anchor="mm")
    img.save(path)

def captioned(src_img, caption, out_path):
    canvas = Image.new("RGB", (1920,1080), (11,16,32))
    im = Image.open(src_img).convert("RGB")
    im.thumbnail((1920, 900))
    canvas.paste(im, ((1920-im.width)//2, 0))
    d = ImageDraw.Draw(canvas)
    d.rectangle([0,900,1920,1080], fill=(8,11,24))
    d.line([(0,900),(1920,900)], fill=(108,140,255), width=3)
    font = ImageFont.truetype(FR, 36)
    lines = textwrap.wrap(caption, width=88)[:3]
    y = 925
    for ln in lines:
        d.text((960,y), ln, font=font, fill=(238,241,255), anchor="ma")
        y += 46
    canvas.save(out_path)

card(f"{TMP}/title.png", "AgentShield", "AI Agent Safety Auditor", "SLAY HACKS 2026  ·  Treza Junianto")
card(f"{TMP}/end.png", "Audit before you ship", "MIT License  ·  single HTML file", "100% local  ·  no API keys  ·  works offline")

SEGMENTS = [
 ("title.png", "AgentShield. An AI agent safety auditor, built for Slay Hacks 2026."),
 ("screenshots/01-shopping-audit.png", "AI agents are shipping with shell access, payment tools, and email senders, guarded by prompts written in an afternoon. A shopping agent told to follow instructions on product pages hands control to whoever wrote the page. These are configuration bugs, visible before deployment, if someone looks."),
 ("screenshots/04-findings-detail.png", "AgentShield looks. Paste an agent's system prompt and its tools, with permissions and approval gates. A deterministic rule engine scores the setup from zero to one hundred. This shopping agent scores zero: its payment tool can move money with no human approval, and its prompt invites prompt injection. Every finding comes with evidence, and a concrete fix."),
 ("screenshots/01-shopping-audit.png", "The blast radius panel shows the worst case if the agent is hijacked: five tools, two of them irreversible, payment level access, and nothing that stops to ask a human first."),
 ("screenshots/02-coding-hardened.png", "Then, one click hardens the prompt. AgentShield removes the unsafe sentences, and adds approval gates naming your real tools, payment caps, anti-injection rules, scope limits, and audit logging."),
 ("screenshots/05-after-hardening-97.png", "Apply it, and re-audit: the same agent jumps from zero to ninety-seven. For the coding agent, hardening reaches seventy-five, and the exfiltration chain finding honestly remains, because no prompt text can fix a dangerous tool architecture."),
 ("screenshots/03-well-guarded-light.png", "AgentShield runs one hundred percent locally, in a single HTML file. No API keys, no uploads, nothing leaves your browser."),
 ("end.png", "Audit your agents before they ship. Thank you."),
]

def dur(path):
    out = subprocess.check_output(["ffprobe","-v","quiet","-print_format","json","-show_format",path])
    return float(json.loads(out)["format"]["duration"])

segs = []
for i,(img,text) in enumerate(SEGMENTS):
    if os.path.exists(f"{TMP}/seg{i}.mp4"):
        segs.append(f"{TMP}/seg{i}.mp4"); print(f"seg{i} exists, skip", flush=True); continue
    wav = f"{TMP}/seg{i}.wav"
    subprocess.run([PIPER,"-m",MODEL,"-f",wav], input=text.encode(), check=True, capture_output=True)
    d = dur(wav) + 0.6
    src = os.path.join(BASE, img) if img.startswith("screenshots") else f"{TMP}/{img}"
    frame = f"{TMP}/frame{i}.png"
    captioned(src, text, frame)
    out = f"{TMP}/seg{i}.mp4"
    vf = f"fps=30,fade=t=in:st=0:d=0.4,fade=t=out:st={max(d-0.4,0.1):.2f}:d=0.4"
    subprocess.run(["ffmpeg","-y","-loop","1","-i",frame,"-i",wav,
      "-vf",vf,"-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p",
      "-c:a","aac","-b:a","160k","-af","apad=pad_dur=0.6","-t",f"{d:.2f}",out],
      check=True, capture_output=True)
    segs.append(out); print(f"seg{i} {d:.1f}s {img}", flush=True)

with open(f"{TMP}/list.txt","w") as f:
    for s in segs: f.write(f"file '{s}'\n")
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",f"{TMP}/list.txt","-c","copy",os.path.join(BASE,"demo.mp4")], check=True, capture_output=True)
print("TOTAL_SECONDS", round(dur(os.path.join(BASE,"demo.mp4")),1))
