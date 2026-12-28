"""launch.py test: the names in the script, in the engine and in the documents must agree, and a small film must come out right"""
import argparse, ast, functools, http.server, io, json, re, subprocess, sys, tempfile, threading, types
from pathlib import Path


def fill(v):
    """a format with its open places filled, as a person would do it"""
    if isinstance(v, str): return re.sub(r"<<(.*?)>>", lambda m: re.sub(r"[*^]|<[\d.]+>", "", m[1]) or "word", v)
    return [fill(x) for x in v] if isinstance(v, list) else {fill(k): fill(x) for k, x in v.items()} if isinstance(v, dict) else v


def objects(text):
    """the scenes that a document shows as `{...}`"""
    for m in re.finditer(r"`(\{\"\w+\": .*?\})`", text):
        try: yield json.loads(m[1].replace("\\|", "|"))
        except json.JSONDecodeError as e: raise AssertionError(f"not valid JSON in the documents: {m[1]} ({e})")


def run(L):
    import rig
    ok = lambda what: print("ok ", what, flush=True); no_url = argparse.Namespace(seed=1, size=None, draft=True, out=None, jobs=4, secs=90)
    # 1 mistakes are named
    for bad, word in (({"say": "x", "colour": "red"}, "unknown field"), ({"screen": "home", "style": "flatt"}, "flat"), ({"say": "x", "via": "blurr"}, "blur"), ({"sya": "x"}, "no known kind"), ({"picture": "search: moon", "live": True}, "drawn"), ({"picture": "a", "spot": [3]}, "spot"), ({"cards": [{"title": "Good", "accent": "green"}, "x"]}, "every card is"), ({"say": "<<the hook>>"}, "write <<the hook>>")):
        got = L.faults({"scenes": [bad]}); assert got and any(word in x for x in got), (bad, got)
    q = " ".join(L.faults({"scenes": [{"race": [1, 2]}, {"count": 3, "label": ["a"]}, {"list": [["a"]]}, {"screen": "home", "frame": "tv"}, {"say": "x", "vo": True}]})); assert all(x in q for x in ("names with plain numbers", '"label" must be text', "every item", 'unknown frame "tv"', '"vo" must be text')), q; assert not L.faults({"scenes": [{"say": "Good *day*."}]}); assert L.chosen("4-6,9,30", 12) == [3, 4, 5, 8]; import draft; assert (draft.number("80k+"), draft.number("$4"), draft.number("99.9%"), draft.number("v2")) == ("more than 80 thousand", "4 dollars", "99.9 percent", "v2")
    assert draft.mark("There is nothing to fill in.") == "There is nothing to *fill* in." and draft.mark("Ship faster.") == "Ship *faster*." and draft.mark("All of it") == "All of *it*"; t = set(); assert draft.spoken({"cards": ["zap:Fast", {"title": "Safe & sound"}]}, "Acme", "", t) == "^Fast, ^and Safe and sound." and draft.spoken({"say": "It *works*."}, "Acme", "", t) == "It works." and draft.spoken({"say": "It works."}, "Acme", "", t) is None; assert all(draft.NOISE.search(x) for x in ("Continue with Claude", "Open in ChatGPT", "Wed 21, 11:00", "Sign up with email.")) and draft.shorter("Zed is a high-performance, multiplayer code editor from the creators of Atom and of Tree-sitter.") == "Zed is a high-performance, multiplayer code editor" and draft.clean("People \u2764\ufe0f Acme") == "People love Acme" and not any(draft.NOISE.search(x) for x in ("Open source", "Share your work", "Monitoring", "Get started in 5 minutes", "Sunrise mode")); q = " ".join(L.faults({"scenes": [{"chart": [1, 2], "axis": 1}, {"chart": [1, 2], "x": ["a", "b"], "notes": {"c": "9"}}, {"chart": [5, 6, 7], "type": "line", "axis": 6}, {"chart": ["1.2k", 3]}]})); assert all(x in q for x in ("bars begin at 0", 'note "c"', "above the smallest", "plain numbers")) and not L.faults({"scenes": [{"chart": [5, 6, 7], "x": [2019, 2021], "type": "line", "axis": 5, "notes": {"2020": "6"}}]}), q; ok("mistakes in a brief are named")
    import broll; assert [x[1] for x in broll.mixed([(1, 9, {"title": "Wreath 1"}), (1, 8, {"title": "Wreath 2"}), (1, 7, {"title": "Wreath 3"}), (1, 6, {"title": "Moon"}), (1, -1, {"title": "Sun"})])] == [9, 8, 6]; assert [broll.exact(q) for q in ("PIA23645", "commons: 12", "city night")] == [("", "PIA23645"), ("commons", "12"), ("", "")]; assert [broll.rest(argparse.Namespace(headers={"Retry-After": v}), 5) for v in ("7", "Wed, 21 Oct 2026 07:28:00 GMT", None)] == [7, 5, 5], "a busy source can answer with a date"; assert broll.NEVER.search("an explosion") and not broll.NEVER.search("space exploration, executive"); assert broll.short("NASA Goddard Space Flight Center, Dr. J. Jeff Hester (Arizona)") == "NASA Goddard Space Flight Center, Dr. J. Jeff Hester"; from PIL import Image, ImageDraw; im = Image.new("RGB", (1600, 1200), "white"); g = ImageDraw.Draw(im); [g.rectangle(q, "black") for q in ((500, 40, 1100, 90), (40, 330, 790, 1080), (810, 330, 1560, 1080))]; assert abs(broll.unframe(im).width - 1512) < 9 and abs(broll.unframe(im).height - 744) < 9; im = Image.new("RGB", (1600, 1200), "white"); ImageDraw.Draw(im).ellipse((300, 100, 1300, 1100), "brown"); assert broll.unframe(im) is im      # a print loses its paper, a thing on white stays
    def bare(**k): raise L.BrowserError("Host system is missing dependencies to run browsers. Please install them:  sudo playwright install-deps")
    for name, pw, word in (("darwin", None, "SSH name of a Linux computer"), ("linux", types.SimpleNamespace(chromium=types.SimpleNamespace(launch=bare)), "uvx playwright install-deps")):   # a computer that cannot start the browser says what to do
        real, sys.platform = sys.platform, name
        try: L.launch(pw, L.FAST); raise AssertionError(f"no message on {name}")
        except SystemExit as e: assert word in str(e), e
        finally: sys.platform = real
    cards = [{"cards": ["search:Find any file", "zap:Fast"]}]; L.art(Path("."), {"scenes": cards}, 1920, 1080); assert cards[0]["cards"][0] == "search:Find any file", cards
    assert all("initializer=leave" in x for f in L.HERE.glob("*.py") for x in f.read_text(encoding="utf-8").splitlines() if "ProcessPoolExecutor(" in x), "a worker stays when the script is stopped"
    ok("searches are read right"); import clip; A, B = ({"size": 1, "moves": {k: 4 if (k < 60) == first else .5 for k in range(120)}} for first in (True, False)); xs, new = clip.speaker([[(A, .3), (B, .7)]] * 40, [False] * 40); assert (xs[0], xs[-1], sum(new)) == (.3, .7, 2), xs; import voice; W = "Three hundred sixteen parts in nineteen fifty-nine, up two point four percent since the sixties.".split(); T, share = voice.align(W, [(0, 1, "316"), (1, 1.4, "parts"), (1.4, 1.6, "in"), (1.6, 2.6, "1959,"), (2.6, 3, "up"), (3, 4, "2.4%"), (4, 4.4, "since"), (4.4, 4.6, "the"), (4.6, 5, "60s.")], 5); assert share == 1 and T[5][0] == 1.6 and voice.align(["In", "316"], [(0, 1, "In"), (1, 2, "316")], 2)[1] == 1 and [x[2] for x in voice.spoken([(0, 1, "motion"), (1, 2, "studio,"), (2, 3, "reels"), (3, 4, "3D.")], ["motionstudio", "reels3d"])] == ["motionstudio", "reels3d"], (share, T); said = {"$49 a month": "49 dollars a month", "a $49 plan": "a 49 dollar plan", "$2.4M raised": "2.4 million dollars raised", "$1,250.50": "1,250 dollars and 50 cents", "$5-10": "5 to 10 dollars", "$49/mo": "49 dollars a month", "24/7": "24 7", "3-5 days": "3 to 5 days", "50/50": "50 50", "#1 app": "number 1 app", "Try acme.dev/docs.": "Try acme dot dev slash docs.", "In 1990": "In 19 90", "the 1990s": "the 19 nineties", "1905": "19 oh 5", "1,250 teams": "1,250 teams", "9:00 AM": "9 AM", "16:9": "16 9", "50k users": "50 thousand users", "4K video": "4K video", "50 km/h": "50 kilometers an hour", "in the U.S.": "in the U S.", "CI/CD": "C I CD", "FAQs": "F eh Q's", "World War II": "World War 2", "GPT-5": "GPT-5", "2026-12-28": "2026-12-28", "I said no. 5 people left.": "I said no. 5 people left.", "Weespy is live": "wee spy is live"}; wrong = {k: q for k, v in said.items() if (q := voice.aloud(k, {"weespy": "wee spy"})) != v}; assert not wrong, wrong; ok("a clip follows the person who speaks, figures are read as they are spoken and spoken as people say them")
    if not rig.WIN: subprocess.run([sys.executable, "-c", "import multiprocessing as mp, os, sys, time; sys.path.insert(0, sys.argv[1]); import far; mp.get_context('fork').Process(target=lambda: (far.leave(), time.sleep(60))).start(); time.sleep(.5); os._exit(1)", str(L.HERE / "engine")], stdout=subprocess.PIPE, timeout=10); # a worker that stays keeps the pipe open: timeout
    with tempfile.TemporaryDirectory() as t:  # two lines of subtitles are never on the screen together
        L.subtitles({"voice": {0: {"words": [(0, 1, "One."), (1.05, 2, "Two.")]}}}, {"scenes": [{"voice": {"t": 3}}]}, Path(t) / "a.mp4"); assert "00:00:03,000 --> 00:00:04,050\nOne.\n\n2\n00:00:04,050 --> 00:00:05,150\nTwo." in (Path(t) / "a.srt").read_text()
    from unittest.mock import patch                                          # new NAME ADDRESS: the name is the folder, here and on a second computer
    for host in ("", "box"):
        with patch.object(sys, "argv", ["launch.py", "new", "films/acme", "https://a.dev"]), patch.object(L, "far_host", lambda: host), patch.object(L, "new") as here, patch.object(L, "far", return_value=0) as there:
            try: L.main()
            except SystemExit: pass
        assert there.call_args[0][2] == ["new", "acme", "https://a.dev"] and there.call_args[0][3].name == "acme" if host else here.call_args[0][0].name == "acme" and here.call_args[0][1] == "https://a.dev", host
    # files that people really have: a browser recording without a length, a turned phone photo, names with ' and ,
    assert (rig.seconds("1:12"), rig.seconds(4), rig.seconds("1:00:02.5")) == (72, 4, 3602.5)
    with tempfile.TemporaryDirectory(prefix="it's a, test [1]") as t:
        t = Path(t); w = t / "rec.webm"; ff = lambda *a, **k: subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *map(str, a)], check=True, **k); w.write_bytes(ff("-f", "lavfi", "-i", "testsrc=d=1:r=25:s=320x180", "-c:v", "libvpx", "-f", "webm", "pipe:1", stdout=subprocess.PIPE).stdout); m = rig.probe(w); assert .9 < m["dur"] < 1.1 and round(m["fps"]) == 25 and not m["audio"], m
        (t / "film-old.mp4").touch(); (t / "my.mp4").touch(); (t / "brief.json").write_text(json.dumps({"scenes": [{"clip": "film-old.mp4"}, {"clip": "my.mp4"}]})); assert [p.name for p, _ in L.outside(t)] == ["film-old.mp4"], "an own clip that is called like a result is sent too"
        ff("-f", "lavfi", "-i", "testsrc=d=0.2:s=144x108", "-vf", "setsar=4/3", t / "dv.mp4"); assert (rig.probe(t / "dv.mp4")["w"], rig.probe(t / "dv.mp4")["h"]) == (192, 108), "pixels that are not square"
        im = Image.new("RGB", (80, 60)); e = im.getexif(); e[0x112] = 6; im.save(t / "phone.jpg", exif=e); assert rig.picture_size(t / "phone.jpg") == (60, 80)
        (t / "a.ass").write_text("[Script Info]\n[V4+ Styles]\n[Events]\n"); (t / "list").write_text(rig.in_list(w) * 2); ff("-f", "concat", "-safe", "0", "-i", t / "list", "-vf", f"subtitles={rig.in_filter(t / 'a.ass')}", t / "two.mp4"); assert rig.probe(t / "two.mp4")["dur"] > 1.8
    q = " ".join(L.faults({"fps": "60", "cast": ["Mira"], "scenes": [{"say": "x"}]}) + L.faults({"scenes": [{"clip": "a.mp4", "from": "two"}, {"versus": ["a"]}, {"list": ["a", None]}]})); assert all(x in q for x in ('"fps" must be', '"cast" must be', "is not a time", "two sides", "empty item")), q
    q = " ".join(L.faults({"scenes": [{"vo": ["Hello", "there"]}, {"desk": [{"title": "Slack"}]}, {"picture": ["a.jpg", "b.jpg"], "behind": "Two"}, {"split": [{"picture": "x"}, {"say": "y"}]}, {"split": [{"say": "x", "vo": "x"}, {"say": "y"}]}]})); assert all(x in q for x in ('scene 1: "vo" must be text', "scene 2 (desk): every item", '"behind" needs one', '"picture" cannot be inside', 'beside "split"')), q
    import feel; air = lambda x: [n for n, r in feel.AIR if re.search(r, x, re.I)]; assert not air("search: a seal by the window, in a raincoat") and air("two ships") == ["sea"] and air("a windy field") == ["wind", "night"]
    flash = lambda *a: L.flashes(L.np.tile(L.np.repeat([20., 220.], a[0]), a[1])); assert flash(3, 5) is not None and flash(1, 5) is not None and flash(20, 5) is None and flash(3, 3) is None      # 5 in a second, also long ones; not 5 in 6 seconds, not 3
    ok("odd files, odd names and wrong types are handled")
    # a web page becomes a brief that the script accepts, in every script; the page of an error does not
    import draft
    with tempfile.TemporaryDirectory() as t:
        H, d = ["Поиск по всем заметкам", "Работает без сети", "Общие папки для команды"], Path(t) / "film"; d.mkdir(); (Path(t) / "index.html").write_text('<meta charset="utf-8"><title>Acme - notes</title><meta name="description" content="Acme keeps the notes of your team in one place."><h1>Notes that write themselves</h1><svg><a href="/x"><text>x</text></a></svg><a href="http://">x</a><h2>Install it</h2><pre>curl -o- https://raw.githubusercontent.com/acme/acme/v1.2.3/install.sh | bash -s -- --yes</pre>' + "".join(f'<section style="min-height:700px"><h2>{h}</h2><p>Найдите любое слово меньше чем за секунду.</p></section>' for h in H), encoding="utf-8")
        class Quiet(http.server.SimpleHTTPRequestHandler): log_message = lambda *a: None
        web = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=t)); threading.Thread(target=web.serve_forever, daemon=True).start(); url = f"http://127.0.0.1:{web.server_port}/"
        with L.sync_playwright() as pw:
            B, _ = draft.draft(draft.capture(L.launch, pw, d, url), url, "studio", 90, "clear"); assert not L.faults(B), (L.faults(B), B); assert all(h in json.dumps(B, ensure_ascii=False) for h in H) and "voice" not in B and not any("vo" in s for s in B["scenes"]), ("each heading is shown, and an English voice does not read Russian", B)
            said = lambda about, *t: draft.english({"about": about, "sections": [{"h": x, "p": [], "items": []} for x in t]}); assert said("Acme keeps the notes of your team in one place.", "Ship faster") and not said("Acme speichert die Notizen im Team an einem Ort.", "Schneller zum Ziel") and not said("", "富士山は日本の山である。", "The Free Encyclopedia"), "which pages an English voice can read"
            try: draft.capture(L.launch, pw, d, url + "missing"); raise AssertionError("the page of an error was used")
            except SystemExit as e: assert "404" in str(e), e
        web.shutdown()
    ok("a web page becomes a valid brief")
    # the names of the realism kit, colours that stand out, pictures with a full range, characters in words
    kit = {t.id: [k.value for k in n.value.keys] for n in ast.parse((L.HERE / "engine/real.py").read_text(encoding="utf-8")).body if isinstance(n, ast.Assign) and isinstance(n.value, ast.Dict) for t in n.targets if isinstance(t, ast.Name)}; import grade, draw
    ns = {}; exec(compile(ast.Module([n for n in ast.parse((L.HERE / "blend.py").read_text(encoding="utf-8")).body if getattr(n, "name", "") == "pace"], []), "blend.py", "exec"), ns); feet = lambda x, y: L.np.array([[x, 0, 0], [y, 0, .3], [0, 0, 2.]])      # one foot stands, one is in the air, and the head
    assert list(ns["pace"]([feet(.5, 0), feet(.4, 0)], [feet(.45, .2), feet(.35, .2)], 30).round(3)) == [1.5, 0] and not ns["pace"]([feet(.5, 0)], [feet(.5, .2)], 30).any()      # a figure that walks goes on, one that waves stays
    for k, v in (("set", kit["SETS"]), ("sky", kit["SKIES"]), ("grade", grade.GRADES)): assert L.REAL[k].split() == list(v), (k, v)
    assert set(kit["FLOORS"]) <= set(L.REAL["floor"].split()) & set(L.REAL["material"].split()); assert "realistic" in L.faults({"scenes": [{"blender": "Now *live*"}]})[0] and not L.faults({"real": {}, "scenes": [{"blender": "Now *live*"}]})
    for ground, a in (((.985, .985, .99), (.31, .36, .91)), ((.07, .07, .1), (.12, .1, .3)), ((.98, .97, .94), (.95, .9, .8))): c = grade.palette(ground, (.1, .1, .12), a); assert min(grade.distance(c[k], c["ground"]) for k in ("a", "a2", "main")) >= .33, c
    hue = lambda ground: grade.lch(grade.palette(ground, (.1, .1, .12), (.15, .39, .92), None, True)["a"])[2]; assert abs(hue((.36, .36, .34)) - 260) < 15 and abs(hue((.25, .36, .46)) - 260) > 90, "a blue brand stays blue on a grey wall, and takes the opposite colour on blue water"
    lum = lambda im: im.convert("L").getextrema(); assert lum(grade.level(Image.linear_gradient("L").point(lambda v: 90 + v // 3)))[0] < 80 and lum(grade.level(Image.linear_gradient("L").point(lambda v: v // 4)))[1] < 100
    assert draw.told("Mira waves, and Mira smiles", {"Mira": "a small fox with a red scarf"}) == "a small fox with a red scarf waves, and the small fox smiles"; ok("realistic films, contrast and characters")
    solid = lambda t, **k: any("3D letter" in x for x in L.faults({"real": {}, "scenes": [{"blender": t}], **k})); assert [solid(t) for t in ("Zażółć Привет 24/7", "नमस्ते", "你好", "سلام", "你好.glb")] == [False, True, True, True, False] and not solid("你好", font="own.ttf"); ok("3D letters only where Blender can write them")
    icons = json.loads((L.HERE / "engine/icons.json").read_text()); t = L.icon_table({"scenes": [{"list": ["home:A", "music:B", "bar-chart-2:C"]}]}, L.HERE); assert t["home"] == icons["house"] and t["bar-chart-2"] in icons.values(), "names that Lucide had before"; import score; assert set(score.FOR) == {*L.LOOKS, *L.ASKED}, "each look needs its music"; ok("old icon names work, and each look has its music")
    s = {"quote": 42, "by": 7, "hold": 1}; L.numbers_as_words(s); assert s == {"quote": "42", "by": "7", "hold": 1}
    # 2 the documents show only what works
    n = 0
    for f in (L.HERE / "SKILL.md", *(L.HERE / "references").glob("*.md")):
        for s in objects(f.read_text()):
            if "scenes" in s or not any(k in L.KINDS or k == "vo" for k in s): continue
            bad = [x for x in L.faults({"cast": {"Mira": "x"}, "logo": "x.svg", **({"real": {}} if "blender" in s else {}), "scenes": [s]}) if "write <<" not in x]; assert not bad, (f.name, s, bad); n += 1
    names = re.findall(r"^## (\S+)$", (L.HERE / "references/formats.md").read_text(), re.M)
    for k in names: B = fill(L.plan(k)[1]); assert not L.faults(B), (k, L.faults(B))
    e = L.HERE / "references/example.json"; assert not e.exists() or not L.faults(json.loads(e.read_text())); films = {f.parent.name: L.faults(json.loads(f.read_text())) for f in (L.HERE.parents[1] / "films").glob("*/brief.json")}; assert not any(films.values()), {k: v for k, v in films.items() if v}
    ok(f"{n} example scenes, {len(names)} formats and {len(films)} films of the repository are valid")
    # 3 the script and the engine know the same names
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "small"; d.mkdir(); (d / "brief.json").write_text(json.dumps({"name": "Small", "accent": "#5B4BFF", "scenes": [{"say": "It *works*."}, {"cards": ["zap:One", "bell:Two", "box:Three"]}, {"count": "42", "label": "good reasons"}, {"desk": ["Mail: One more", "Slack: Hello"], "say": "Now it is *calm*."}, {"clip": "beep.mp4", "secs": 3, "sound": True}, {"logo": "The end.", "cta": "Go"}]}))
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=black:s=320x180:r=30:d=3", "-f", "lavfi", "-i", "sine=5000:d=3:r=48000", "-vf", "drawbox=c=red:t=fill:enable='between(t,1.5,1.8)'", "-af", "volume=0:enable='not(between(t,1.5,1.8))'", str(d / "beep.mp4")], check=True)
        film, _ = L.load(d, no_url)
        with L.sync_playwright() as pw:
            s = L.Stage(pw, film, d, .25); q = s.page.evaluate("({K: Object.keys(K), WORLDS: Object.keys(WORLD), VIAS: Object.keys(VIA), LOOKS: Object.keys(LOOKS), MOVES: Object.keys(MOVES), AIRS: Object.keys(AIR), FXS: Object.keys(IN)})"); tongues = s.page.evaluate("[parse('你好，*世界*！').map(t => t.s + (t.acc ? 1 : 0)), text('مرحبا بالعالم').el.dir, glyphs('नमस्ते').length < [...'नमस्ते'].length, glyphs('سلام').length, plain('a *b* snake_case_name 2*3*4')]")
            pairs = s.page.evaluate("'film five live line first film short shows film films run running company companies make making number numbers'.split(' ').map((w, i, a) => i % 2 ? alike(a[i - 1], w) : null).filter(v => v !== null)"); assert pairs == [False] * 4 + [True] * 5, ("a word on the screen waits for the wrong spoken word", pairs)
            assert s.page.evaluate("[0, 9.5, 41 / 6].every(a => [...Array(90).keys()].every(n => picNo(+(a + n / 30).toFixed(6) - a, 30) === n))"), "a clip repeats pictures, and a sheet asks for a Blender picture that was not drawn"
            seen = s.page.evaluate("['rgb(1, 2, 3)', 'rgba(1, 2, 3, 0.5)', 'oklch(0.995 0.00005 none)', 'color(srgb 1 none 1e-05 / 0.5)'].map(c => rgb(c).map(v => Math.round(v * 2) / 2))"); assert seen == [[1, 2, 3], [1, 2, 3, .5], [253, 253, 253], [255, 0, 0, .5]], f"the checker reads the colours of the page wrong: {seen}"
            olive = s.page.evaluate("[0, 15, 30, 45, 60, 240, 300, 345].filter(H => { const b = h('div'); WORLD.aurora(b, tones([.66, .19, H]).accent, 'x'); return [...b.children].some(e => { const q = rgb2lch(e.style.background.match(/[\\d.]+/g).slice(0, 3).map(v => v / 255))[2]; return q > 101 && q < 135; }); })"); assert not olive, ("a brand colour gets an olive light", olive); s.b.close()
            assert tongues == [["你好，0", "世界1", "！0"], "rtl", True, 1, "a b snake_case_name 2*3*4"], tongues
        assert {f.stem for f in (L.HERE / "engine/grounds").glob("*.webp")} == set(L.LANDS)
        pairs = {"K": L.KINDS, "WORLDS": set(L.WORLDS) - set(L.LANDS), "VIAS": L.VIAS, "LOOKS": L.LOOKS + L.ASKED, "MOVES": L.MOVES, "AIRS": L.AIRS}
        for k, v in pairs.items(): assert set(q[k]) == set(v), (k, "only in the engine", set(q[k]) - set(v), "only in the script", set(v) - set(q[k]))
        assert set(L.FXS) <= set(q["FXS"]), set(L.FXS) - set(q["FXS"]); ok("script and engine know the same " + ", ".join(k.lower() for k in pairs))
        g = Path(t) / "long"; g.mkdir(); (g / "brief.json").write_text(json.dumps({"name": "Long", "accent": "#5B4BFF", "look": "night", "scenes": [{"list": [f"Line {i}", "Two"]} for i in range(24)]})); long, _ = L.load(g, no_url)
        with L.sync_playwright() as pw: s = L.Stage(pw, long, g, .25); q = "".join(x["tone"][0] for x in s.info["scenes"]); s.b.close()
        assert not re.search(r"(.)\1{3}", q), q; ok("no ground stays for more than three scenes: " + q)
        g = Path(t) / "cuts"; g.mkdir(); (g / "brief.json").write_text(json.dumps({"name": "Cuts", "accent": "#5B4BFF", "scenes": [{"compare": ["a.png|Old", "b.png|New"]}, *({"say": v, "via": v} for v in L.VIAS)]})); [L.Image.new("RGB", (64, 36), c).save(g / f) for f, c in (("a.png", "red"), ("b.png", "blue"))]; cuts, _ = L.load(g, no_url); runs = lambda: {q[2].name for q in L.segments(cuts, g, s.info, .1, [20] * 99)}; px = lambda t: L.np.asarray(L.Image.open(io.BytesIO(s.shot(t))).convert("L"), L.np.int16)
        with L.sync_playwright() as pw: s = L.Stage(pw, cuts, g, .1); V = s.page.evaluate("film.vias.map(v => [v.kind, v.to])"); jump = [k for k, end in V if abs(px(end + .01) - px(end - .01)).mean() > 3]; L.blender(s, cuts, g); old = runs(); L.Image.new("RGB", (64, 36), "green").save(g / "b.png"); new = runs(); s.b.close()
        assert len(V) > 12 and not jump, (len(V), "the picture jumps when these cuts end", jump); ok(f"{len(V)} cuts end without a jump"); assert 0 < len(old - new) < len(old) / 2, "a picture that is replaced is drawn again, and only its scene"
        g = Path(t) / "pin"; g.mkdir(); (g / "brief.json").write_text(json.dumps({"name": "The Keeling Curve", "icon": "waves", "accent": "#0B8FA3", "scenes": [{"pin": ["zap:Swell", "lock:Wind", "globe:Rain", "Free"], "say": "Go out"}, {"logo": "Go"}]})); pin, _ = L.load(g, no_url)
        with L.sync_playwright() as pw: s = L.Stage(pw, pin, g, .25); M = s.info["scenes"][0]["moments"]; C = [px(x)[480:600, 900:1020] for x in [*M, s.info["scenes"][1]["from"] + .05]]; high = s.page.evaluate("(e => e.getBoundingClientRect().height / parseFloat(getComputedStyle(e).fontSize))([...document.querySelectorAll('.t')].findLast(e => /Keeling/.test(e.textContent)))"); s.b.close()
        assert len(M) > 12 and max(abs(x - C[0]).max() for x in C) < 12, "the logo of pin must stand still, also when the last scene begins"; assert high < 1.7, ("the name stands on one line", high); ok(f"the logo stands still in {len(M)} quick scenes")
        g = Path(t) / "story"; g.mkdir(); (g / "brief.json").write_text(json.dumps({"name": "Story", "accent": "#5B4BFF", "scenes": [{"say": "x"}, {"say": "x"}, {"logo": "The end."}]})); story, _ = L.load(g, no_url); end = []
        for c in ("white", "black", "spot"):                                  # spot: black, with one small bright place
            q = L.Image.new("RGB", (64, 36), "white" if c == "white" else "black"); c == "spot" and q.paste("white", (15, 9, 24, 16)); q.save(g / f"{c}.png"); q = {"src": f"/p/{c}.png", "depth": f"/p/{c}.png", "w": 64, "h": 36}; story["brief"]["scenes"][:2] = [{"picture": "x"}, {"picture": "y"}]; story["pictures"] = {0: [q], 1: [q]}; story["images"] = [q["src"]]
            with L.sync_playwright() as pw: s = L.Stage(pw, story, g, .1); end += [s.info["scenes"][-1]["tone"], (last := px(s.info["scenes"][-1]["end"] - .1)).std() > 5]; s.b.close()
        assert end == ["light", True, "dark", True, "dark", True] and last[340:440, 520:680].max() < 130, (end, last[340:440, 520:680].max()); ok("a story ends on its last picture, with words that can be read")
        for c in ("white", "#8fdcea", "#f2c14e", "#101820"):                   # also a marked word in the colour of the picture
            L.Image.new("RGB", (64, 36), c).save(g / "black.png"); story["brief"]["scenes"][0] = {"picture": "x", "say": "Know before you *swim*", "place": "center"}
            with L.sync_playwright() as pw: s = L.Stage(pw, story, g, .1); bad = [x for x in L.audit(s, 3) if "scene 1" in x]; s.b.close()
            assert not bad, (c, bad)
        ok("words on a picture can be read on every colour")
        # 4 feelings follow the words
        import feel
        S = [{"start": i * 6.0, "end": i * 6.0 + 6} for i in range(5)]; got = feel.feelings([{"say": "Once there was a lighthouse"}, {"say": "Then a storm came and it was dark", "feel": "dark"}, {"say": "more"}, {"say": "And hope", "feel": "hope"}, {"logo": "end"}], S); assert "dark" in str(got) and "hope" in str(got), got; ok("music follows the feelings")
        # 5 a film comes out
        L.render(d, no_url); f = d / "draft.mp4"; m = L.probe(f); assert f.stat().st_size > 50_000 and m["audio"] and (d / "credits.txt").exists(), m; ok(f"a film of {m['dur']:.1f} s was drawn, scored and checked")
        raw = lambda *a: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(f), *a, "-"], capture_output=True, check=True).stdout; np = L.np; x = np.frombuffer(raw("-vf", "fps=30,scale=16:9", "-pix_fmt", "rgb24", "-f", "rawvideo"), "u1").reshape(-1, 144, 3).mean(1); a = np.frombuffer(raw("-ac", "1", "-ar", "16000", "-f", "f32le"), "f4")
        tone = np.abs(np.convolve(a * np.exp(-2j * np.pi * 5000 * np.arange(len(a)) / 16000), np.ones(160) / 160, "same")); red, beep = np.argmax(x[:, 0] - x[:, 1] > 120) / 30, np.argmax(tone > tone.max() / 2) / 16000; assert red and abs(red - beep) < .07, ("picture and sound of a clip", red, beep); ok(f"a clip and its sound stay together: {abs(red - beep) * 1000:.0f} ms")
    print("all good")
