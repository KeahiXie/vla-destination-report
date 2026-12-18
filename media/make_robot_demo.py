"""Robot demo: real LIBERO rollouts of Exp H (videos_clean) with title/section cards. Usage: make_robot_demo.py <clips_dir> <out.mp4>"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
CLIPS, OUT = Path(sys.argv[1]), sys.argv[2]
B = Path("/tmp/rv/build"); B.mkdir(parents=True, exist_ok=True)
W, H = 1920, 1080
I = "/usr/share/fonts/opentype/inter/"
FT = ImageFont.truetype(I + "InterDisplay-Bold.otf", 84); FH = ImageFont.truetype(I + "InterDisplay-Bold.otf", 64)
FS = ImageFont.truetype(I + "Inter-Medium.otf", 42); FB = ImageFont.truetype(I + "Inter-Regular.otf", 40)
FSm = ImageFont.truetype(I + "Inter-Regular.otf", 28)
INK, GREY, RED = (25, 28, 33), (95, 99, 105), (204, 0, 51)

def card(name, lines):
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 16], fill=RED)
    tot = sum(f.size + g for _, f, _, g in lines); y = (H - tot) / 2
    for t, f, c, g in lines:
        d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=c); y += f.size + g
    d.text((60, H - 60), "Keahi Xie · ECE, Rutgers University · LIBERO simulator, VLA-0-Smol (0.5B)", font=FSm, fill=GREY)
    p = B / f"{name}.png"; img.save(p); return p

segs = []  # (kind, path, seconds)
segs.append(("img", card("title", [("Where Is the Robot Going?", FT, INK, 30),
    ("The robot in the simulator: a normal run, a wrong run, and a fix from inside the model", FS, GREY, 0)]), 5))
segs.append(("img", card("s1", [("1 · A normal run", FH, RED, 30), ("“open the middle drawer of the cabinet”", FB, INK, 0)]), 3))
segs.append(("vid", CLIPS / "libero_goal_t0_L15_normal.mp4", None))
segs.append(("img", card("s2", [("2 · A run that goes wrong", FH, RED, 30),
    ("Asked for the butter, the robot reaches for the alphabet soup", FB, INK, 0)]), 3.5))
segs.append(("vid", CLIPS / "libero_object_t0_L0_other_object_butter.mp4", None))
segs.append(("img", card("s3", [("3 · Fixing a wrong destination from inside", FH, RED, 30),
    ("Told an unknown word, “disc”, the robot leaves the bowl on the cabinet.", FB, INK, 14),
    ("Copying the model's own state for the word “plate” sends it to the plate.", FB, INK, 14),
    ("No retraining; only the word “plate” is supplied.", FB, GREY, 0)]), 5.5))
segs.append(("vid", CLIPS / "libero_goal_t8_L31_fix_disc_no_edit_and_activation_swap.mp4", None))
segs.append(("vid", CLIPS / "libero_goal_t8_L31_fix_disc_kv_swap.mp4", None))
segs.append(("img", card("end", [("Bowl on the plate, 9 new layouts", FH, INK, 40),
    ("no edit: 1 of 9      random edit: 2 of 9", FB, GREY, 18),
    ("activation patch, layer 16: 9 of 9      KV-cache patch, layers 16–23: 9 of 9", FB, RED, 50),
    ("Catching the failure before the arm moves is still open.", FS, INK, 0)]), 6))

args, filt = ["ffmpeg", "-y", "-loglevel", "error"], []
for i, (k, p, s) in enumerate(segs):
    if k == "img": args += ["-loop", "1", "-t", str(s), "-framerate", "30", "-i", str(p)]
    else: args += ["-i", str(p)]
    filt.append(f"[{i}:v]scale={W}:{H}:flags=lanczos,fps=30,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.3[v{i}]")
filt.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[out]")
args += ["-filter_complex", ";".join(filt), "-map", "[out]", "-c:v", "libx264", "-preset", "fast", "-crf", "19",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT]
subprocess.run(args, check=True)
