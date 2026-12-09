# Built For You call video: cut, speed, scale, loudness, captions; round 2 adds cards (cap.html), sound clean-up and a colour fix (cut.json audio, colour). Run from the repo root:
#   python3 tools/film/videos/bfy-call/build.py base      -> out/base.mp4 (cut + 1.1x, no captions) and out/map.json
#   python3 tools/film/videos/bfy-call/build.py final     -> out/bfy-call-720.mp4 (captions from out/cap/ overlaid, -16 LUFS)
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, 'out'); os.makedirs(O, exist_ok=True)
c = json.load(open(os.path.join(H, 'cut.json'))); SP = c['speed']
keep = []; t = c['start']
for a, b in c['cuts']: keep.append([t, a]); t = b
keep.append([t, c['end']])
# raw time -> output time
def out_t(r):
    acc = 0
    for a, b in keep:
        if r < a: return acc / SP
        if r <= b: return (acc + r - a) / SP
        acc += b - a
    return acc / SP
json.dump({'keep': keep, 'speed': SP, 'dur': sum(b - a for a, b in keep) / SP}, open(os.path.join(O, 'map.json'), 'w'), indent=1)
def run(cmd): print(' '.join(cmd)[:300]); subprocess.run(cmd, check=True)
if sys.argv[1] == 'base':
    f = []; n = len(keep)
    for i, (a, b) in enumerate(keep):
        fi = c['fadeIn'] if i == 0 else 0.012
        fo = 0.012 if i < n - 1 else c['fadeOut']
        f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d={fi},afade=t=out:st={b-a-fo:.3f}:d={fo}[a{i}]")
    f.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vc][ac]')
    f.append(f"[vc]setpts=PTS/{SP},fps=30,scale=720:1280:flags=lanczos,unsharp=5:5:0.5:5:5:0,format=yuv420p[v];[ac]atempo={SP}[a]")
    run(['ffmpeg', '-v', 'error', '-y', '-i', c['recording'], '-filter_complex', ';'.join(f), '-map', '[v]', '-map', '[a]',
         '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-c:a', 'pcm_s16le', os.path.join(O, 'base.mov')])
elif sys.argv[1] == 'final':
    base = os.path.join(O, 'base.mov'); capv = os.path.join(O, 'cap.mov')
    au = c.get('audio'); pre = (au + ',') if au else ''
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', base, '-af', f"{pre}loudnorm=I={c['lufs']}:TP={c['tp']}:LRA=11:print_format=json", '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(m[m.rindex('{'):])
    ln = f"loudnorm=I={c['lufs']}:TP={c['tp']}:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000"
    # two-pass at about 1 Mbps video so the web file stays near 15 MB (Wistia re-encodes anyway)
    col = c.get('colour'); vpre = f'[0:v]{col}[bv];[bv]' if col else '[0:v]'
    fc = f'{vpre}[1:v]overlay=0:0:format=auto,format=yuv420p[v];[0:a]{pre}{ln}[a]'
    common = ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-b:v', '1000k', '-maxrate', '1600k', '-bufsize', '3000k',
              '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-passlogfile', os.path.join(O, 'x264')]
    run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-i', capv] + common + ['-pass', '1', '-an', '-f', 'mp4', os.devnull])
    run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-i', capv] + common + ['-pass', '2', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', os.path.join(O, 'bfy-call-720.mp4')])
