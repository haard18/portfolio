"""Generate the desk portfolio index.html from one data list (output is plain HTML/CSS/JS).

Usage (from the repo root): python3 scripts/desk/build_desk.py   or   npm run desk
Edit the data below or desk_template.html, then rerun; never hand-edit index.html.
"""
import json, html, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent / "index.html"
TEMPLATE = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "desk_template.html"

# id, label, x, y, w, rot, img, group, card
ITEMS = [
    dict(id="replydash", keys="chrome extension llm saas product users writing replies", note="it has real users. and a billing page. terrifying.", label="ReplyDash", x=4, y=5, w=12, r=-9, desk=True, img="phone", group="built",
         tag="Elcara · LLM product", name="ReplyDash", metric="real users · billing",
         line="A Chrome extension that reads the post and writes a reply in your voice, in place. Real users, quotas and a billing model.",
         chips=["real users", "daily quotas", "freemium"], url="https://replydash.app", cta="Open replydash.app ↗"),
    dict(id="tracekit", keys="fine-tuning finetune qlora llm local model training ml open source coding agents logs", note="my favourite thing on this desk.", label="tracekit", x=6, y=33, w=19, r=5, desk=True, img="notebook", group="built",
         tag="Open source", name="tracekit", metric="69% → 87% token acc",
         line="Mines your coding-agent logs, keeps the edits that survived to a commit, and QLoRA-tunes a small model that runs offline.",
         chips=["69% → 87% token acc", "31% of edits local", "67 tok/s on a laptop"], url="https://github.com/haard18/tracekit", cta="Read the repo ↗"),
    dict(id="keemakr", keys="current job now agent runtime platform sdk infrastructure", stamp=dict(img="kee-mark.svg", x=76.5, y=36, w=10.5, r=30), logo="desk/kee-wordmark.svg", note="where I am now. come say hi.", label="Keemakr, now", x=55, y=4, w=10, r=-14, desk=True, img="keys", group="me",
         tag="Now · Core AI engineer", name="Keemakr", metric="where I work now",
         line="The platform other people’s agents run on: the agent runtime and SDK, scoped capability grants, and the operator that dispatches work.",
         chips=["agent runtime", "scoped grants", "operator"], url="https://keemakr.ai", cta="keemakr.ai ↗"),
    dict(id="juriqa", keys="legal law lawyers multi-agent orchestration streaming", note="lawyers, but agents. they argue less.", label="Juriqa", x=55, y=-1, w=14, r=-2, img="scales", group="built",
         tag="Elcara · multi-agent", name="Juriqa", metric="multi-agent legal AI",
         line="A bench of legal agents over one shared context, streaming to the UI. I built the orchestration layer end to end.",
         chips=["multi-agent", "shared context", "streaming"], url="https://juriqa.com", cta="juriqa.com ↗"),
    dict(id="sentio", keys="startup founder exit acquired web3 blockchain smart contracts monitoring sentinel", note="my first company. exited, kept the lessons.", label="Sentio", x=11, y=68, w=14, r=-16, desk=True, img="magnifier", group="built",
         tag="Founded & exited", name="Sentio", metric="founded & exited",
         line="Sentinel agents that watched live contracts and woke a human only when something was actually wrong.",
         chips=["exited", "$5K Arweave grant", "3rd · Weavers Raid III"], url="https://sentio.hardylabs.cloud", cta="See Sentio ↗"),
    dict(id="control", keys="trading infrastructure backend systems rust nats", note="money on the line, so: Rust.", label="Control Plane", x=13, y=36, w=13, r=3, img="panel", group="systems",
         tag="WhiteBeard · Rust", name="Control Plane", metric="Rust · NATS",
         line="One Rust layer over a whole trading ecosystem: terminal registration, order routing, log ingestion.",
         chips=["Rust", "NATS", "money on the line"], url="https://whitebeard.ai", cta="whitebeard.ai ↗"),
    dict(id="nova", keys="trading hft high frequency market making low latency c++", note="microseconds mattered. so did sleep, less so.", label="Nova", x=2, y=52, w=10, r=-12, img="stopwatch", group="systems",
         tag="WhiteBeard · C++", name="Nova", metric="C++ market maker",
         line="High-frequency market making with an MT5 plugin. C++ at the core, because microseconds were the product.",
         chips=["C++", "MT5", "low latency"], url="https://nova.hardylabs.cloud", cta="See Nova ↗"),
    dict(id="music", label="press play ♪", x=73, y=53, w=22, r=-4, desk=True, img="turntable", group=None, kind="music"),
    dict(id="resume", keys="cv experience pdf work history", note="the one-page version, for the busy.", label="résumé", x=0, y=78, w=13, r=-6, img="folder", group="me",
         tag="One page · PDF", name="Résumé", metric="one page, PDF",
         line="Keemakr, Elcara, WhiteBeard, Sentio, Vena. The short version of everything on this desk.",
         chips=["2026 edition", "PDF"], url="Haard-Solanki-Resume.pdf", cta="Download PDF ↓"),
    dict(id="dejavu", keys="hackathon winner won robotics robot safety world models", note="27 hours, very little sleep, one trophy.", label="Dejavu", x=70, y=5, w=11, r=16, desk=True, img="robot", group="built",
         tag="Winner · launchd", name="Dejavu", metric="won launchd in 27 h",
         line="Before the robot acts, it imagines possible futures, scores them for danger, and only proceeds when they clear the bar.",
         chips=["won in 27 hours", "world models", "robot safety"], url="https://dejavu.hardylabs.cloud", cta="See Dejavu ↗"),
    dict(id="wins", label="12 wins", x=83, y=27, w=14, r=-5, desk=True, img="medals", group="me", kind="wins",
         name="Trophy shelf", metric="12 wins & grants"),
    dict(id="weatherbot", keys="trading prediction markets autonomous agent kelly bot open source", note="knows when not to trade. rarer than you'd think.", label="Weatherbot", x=75, y=47, w=11, r=-4, img="vane", group="built",
         tag="Open source · autonomous", name="Weatherbot", metric="trades on its own",
         line="Trades weather markets on its own, and stands down when the expected value does not clear the bar.",
         chips=["Kelly sizing", "EV filter", "trades alone"], url="https://github.com/haard18/weatherbot", cta="Read the repo ↗"),
    dict(id="vena", keys="hardware wearable health sensor iot ble startup cofounder", note="hardware is hard. we did it anyway.", label="Vena", x=87, y=45, w=12, r=18, img="watch", group="systems",
         tag="Cofounder · hardware", name="Vena", metric="coin-sized health sensor",
         line="A coin-sized health sensor that hides behind the analog watch you already wear. Heart rate, SpO₂, HRV, sleep.",
         chips=["PPG sensing", "BLE", "3D site"], url="https://heyvena.com", cta="heyvena.com ↗"),
    dict(id="notebook", keys="blog writing notes essays", note="half-finished thoughts live here.", label="the notebook", x=75, y=68, w=9, r=0, img="plant", group="me",
         tag="Writing", name="The notebook", metric="haard.lol",
         line="Where things grow before they ship. Notes on agents, evals and whatever broke this week.",
         chips=["haard.lol"], url="https://haard.lol", cta="Read haard.lol ↗"),
    dict(id="github", keys="code repositories open source projects", note="141 repos. some of them are even finished.", label="141 repos", x=85, y=66, w=13, r=0, img="beagle", group="me",
         tag="GitHub", name="141 repos", metric="the dog fetches them",
         line="Everything else: a Twitter CLI, Claude Code workflow tooling, hackathon contracts, an npm-published CLI.",
         chips=["@haard18"], url="https://github.com/haard18", cta="github.com/haard18 ↗"),
]
ME = dict(id="me", keys="about bio who background experience", tag="About", name="Haard Solanki", img="me.jpg", note="yes, that's me at this desk.",
          line="Core AI engineer at Keemakr. Before that: founding engineer at Elcara, systems engineer at WhiteBeard (Rust, C++), and founder of Sentio, which I exited.",
          chips=["Vadodara, IN", "remote, global", "evals > vibes"], url="resume.html", cta="Full résumé →")
WINS = [("Winner, launchd hackathon (Dejavu)", "Aug 2026"), ("First place, ITM Hackathon", "Feb 2025"),
        ("$5,000 grant, Arweave India Launchpad", "Oct 2024"), ("Third place, Weavers Raid III", "Aug 2024"),
        ("Second place, Stellar Indiathon", "May 2024")]
# props: set dressing only, not clickable and not labelled
DECOR = [dict(img="mug", x=19, y=7, w=9, r=0), dict(img="plant", x=-1, y=82, w=10, r=0)]
GROUPS = [("built", "Agents I built"), ("systems", "Systems & hardware"), ("me", "Me, now")]

e = html.escape


def obj(it):
    href = it.get("url", "#" + it["id"])
    style = f"--x:{it['x']}%;--yn:{it['y']};--w:{it['w']}%;--r:{it['r']}deg"
    return (f'<a class="obj" href="{e(href)}" data-id="{it["id"]}" style="{style}" aria-label="{e(it["label"])}">'
            f'<img src="desk/{it["img"]}.webp" alt="" width="560" height="560" decoding="async">'
            + ('<span class="sheen" aria-hidden="true"></span><span class="needle" aria-hidden="true">♪ needle down…</span>' if it["id"] == "music" else "")
            + (f'<img class="stamp" src="desk/{it["stamp"]["img"]}" alt="" style="--sx:{it["stamp"]["x"]}%;--sy:{it["stamp"]["y"]}%;--sw:{it["stamp"]["w"]}%;--sr:{it["stamp"]["r"]}deg">' if it.get("stamp") else "")
            + f'<span class="tag">{e(it["label"])}</span></a>')


def drawer_card(it):
    href = it.get("url", "#" + it["id"])
    return (f'<a class="card" href="{e(href)}" data-id="{it["id"]}">'
            f'<img src="desk/{it["img"]}.webp" alt="" width="560" height="560" loading="lazy">'
            f'<span><b>{e(it["name"])}</b><small>{e(it["metric"])}</small></span></a>')


objects = "\n".join(
    f'<div class="decor" style="--x:{d["x"]}%;--yn:{d["y"]};--w:{d["w"]}%;--r:{d["r"]}deg" aria-hidden="true"><img src="desk/{d["img"]}.webp" alt="" width="560" height="560"></div>'
    for d in DECOR) + "\n" + "\n".join(obj(it) for it in ITEMS if it.get("desk"))
compartments = "\n".join(
    f'<section class="comp"><h3>{e(title)}</h3><div class="cards">'
    + "".join(drawer_card(it) for it in ITEMS if it.get("group") == g)
    + ("<a class=\"card\" href=\"#contact\" data-id=\"contact\"><span class=\"cdot\">→</span><span><b>Contact</b><small>what are you building?</small></span></a>" if g == "me" else "")
    + ("</div><h3 class=\"sub\">On the turntable</h3><div class=\"cards\"><a class=\"card\" href=\"https://opengameart.org/content/chill-lofi-inspired\" data-id=\"music\"><img src=\"desk/turntable.webp\" alt=\"\" width=\"560\" height=\"560\" loading=\"lazy\"><span><b>Chill lofi</b><small>on the record player</small></span></a>" if g == "systems" else "")
    + "</div></section>"
    for g, title in GROUPS)

data = {it["id"]: {k: it[k] for k in ("tag", "name", "line", "chips", "url", "cta", "kind", "note", "logo", "keys") if k in it} | {"img": f"desk/{it['img']}.webp"} for it in ITEMS}
data["me"] = {k: v for k, v in ME.items() if k != "id"} | {"img": "desk/me.jpg"}
data_json = json.dumps({"items": data, "wins": WINS}, ensure_ascii=False)

tpl = TEMPLATE.read_text()
out = tpl.replace("{{OBJECTS}}", objects).replace("{{DRAWER}}", compartments).replace("{{DATA}}", data_json)
# assets live in public/desk and are served from the site root, so make every desk path root-relative
out = out.replace('"desk/', '"/desk/').replace("url(desk/", "url(/desk/")
if "{{" in out:
    sys.exit("build_desk: an unfilled {{placeholder}} is left in the template")
OUT.write_text(out)
print("wrote", OUT, len(out))
