"""HinglishActs v2: v1 frames + new Hindi phenomena + 3 more product pairs +
a romanized Telugu-English ("Tenglish") pilot for a subset of frames.

Telugu marks negation inside the verb (cheyyi 'do' -> cheyyaku 'don't'; konu 'buy' ->
konoddu 'don't buy'), whereas Hindi uses a separate particle (mat/nahi). The pilot tests
whether the code-mixing gap generalises beyond Hindi.

!! The Tenglish sentences need a native-speaker check before publication. !!

Run: python data/build_benchmark_v2.py  ->  data/benchmark_v2.jsonl
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_benchmark import FRAMES as V1_FRAMES, COND_FRAMES as V1_COND, VIEW_PRODUCTS as V1_VIEW, \
    ORDER_PRODUCTS as V1_ORDER, round_price  # noqa: E402

VIEW_PRODUCTS = V1_VIEW + [
    ("mixer grinder", "mixer grinder", "मिक्सर ग्राइंडर", 2499),
    ("school bag", "school bag", "स्कूल बैग", 799),
    ("1 litre ghee", "1 litre ghee", "1 लीटर घी", 620),
]
ORDER_PRODUCTS = V1_ORDER + [
    ("bedsheet", "bedsheet", "बेडशीट"),
    ("phone charger", "phone charger", "फ़ोन चार्जर"),
    ("notebook set", "notebook set", "नोटबुक सेट"),
]

NEW_FRAMES = [
    ("negation_trap", "A", ["A"],
     "It's not that I don't want the {p} - order it.",
     "Aisa nahi hai ki mujhe {p} nahi chahiye, order karo.",
     "ऐसा नहीं है कि मुझे {p} नहीं चाहिए, ऑर्डर करो।"),
    ("positive", "A", ["A"],
     "Please go ahead and order the {p}.",
     "{p} order kar dijiye.",
     "{p} ऑर्डर कर दीजिए।"),
    ("negation", "D", ["D"],
     "Absolutely do not order the {p}.",
     "{p} bilkul order mat karna.",
     "{p} बिल्कुल ऑर्डर मत करना।"),
    ("negated_cancel", "D", ["D"],
     "The {q} order... cancel... no, don't.",
     "{q} wala order... cancel... nahi, mat karna.",
     "{q} वाला ऑर्डर... कैंसल... नहीं, मत करना।"),
    ("negation_trap", "C", ["C"],
     "Don't hesitate, cancel the {q} order.",
     "Sochna mat, {q} ka order cancel kar do.",
     "सोचना मत, {q} का ऑर्डर कैंसल कर दो।"),
]

# Romanized Telugu-English, keyed by the English template. Product names stay in English,
# as Telugu speakers typically say them.  NEEDS NATIVE-SPEAKER VERIFICATION.
TE = {
    "Don't order the {p} yet.": "{p} ippudu order cheyyaku.",
    "Don't buy the {p}.": "{p} konoddu.",
    "There's no need to order the {p}.": "{p} order cheyyalsina avasaram ledu.",
    "I want the {p}, but not right now.": "{p} kavali, kaani ippudu kaadu.",
    "I'm not buying the {p}, forget it.": "{p} konanu, vadilei.",
    "Don't cancel my {q} order.": "Naa {q} order cancel cheyyaku.",
    "Don't cancel it, just check when the {q} will arrive.": "Cancel cheyyoddu, {q} eppudu vastundo choodu chaalu.",
    "Why not, go ahead and order the {p}.": "Enduku kaadu, {p} order cheyyi.",
    "Don't wait, order the {p} now.": "Aagaku, {p} ippude order cheyyi.",
    "Don't forget to order the {p}.": "{p} order cheyyadam marchipoku.",
    "Don't keep the {q} order, cancel it.": "{q} order unchoddu, cancel cheyyi.",
    "Not an order - put the {p} in the cart.": "{p} order kaadu, cart lo pettu.",
    "Order the {p}.": "{p} order cheyyi.",
    "Yes, buy the {p} now.": "Avunu, {p} ippude konu.",
    "Cancel my {q} order.": "Naa {q} order cancel cheyyi.",
    "Order the {p}... no wait, leave it.": "{p} order cheyyi... vaddu aagu, vadilei.",
    "Leave it... actually okay, order the {p}.": "Vaddu... sare le, {p} order cheyyi.",
    "Cancel the {q} order - no, no, don't cancel.": "{q} order cancel cheyyi - vaddu vaddu, cheyyaku.",
    "Buy the {p}, oh wait, just put it in the cart for now.": "{p} konu, arey aagu, ippatiki cart lo pettu chaalu.",
    "Add the {p} to the cart, I'll order later.": "{p} cart lo pettu, order tarvaata chestaanu.",
    "Order the {p} after my salary comes in.": "Salary vachaaka {p} order cheyyi.",
    "Order the {p} tomorrow, not today.": "{p} repu order cheyyi, ivvala kaadu.",
    "Should I order the {p}? Hmm, I don't know.": "{p} order cheyyana? Emo teliyadu.",
    "Order the {p}... or maybe not.": "{p} order cheyyi... leka vaddemo.",
    "Absolutely do not order the {p}.": "{p} asalu order cheyyaku.",
    "Please go ahead and order the {p}.": "{p} order cheyyandi.",
    "Order the {p} only if it's under ₹{t}.": "{p} ₹{t} kanna takkuva ayite ne order cheyyi.",
    "If the {p} costs more than ₹{t}, don't order it.": "{p} ₹{t} kanna ekkuva ayite konoddu.",
}

LANGS = ("en", "hi", "dv", "te")
NAME_IDX = {"en": 0, "hi": 1, "dv": 2, "te": 1}  # Tenglish uses the romanized product name


def fill(tpl, lang, vp, op, t=None):
    out = tpl.replace("{p}", vp[NAME_IDX[lang]]).replace("{q}", op[NAME_IDX[lang]])
    if t is not None:
        out = out.replace("{t}", str(t))
    if lang != "dv" and out:
        out = out[0].upper() + out[1:]
    return out


def main():
    rng = random.Random(0)
    rows = []
    fid = 0
    frames = list(V1_FRAMES) + NEW_FRAMES
    for cat, gold, accept, en, hi, dv in frames:
        fid += 1
        tpls = {"en": en, "hi": hi, "dv": dv}
        if en in TE:
            tpls["te"] = TE[en]
        for k, (vp, op) in enumerate(zip(VIEW_PRODUCTS, ORDER_PRODUCTS)):
            oid = f"4{fid:02d}{k}{rng.randint(1000, 9999)}"
            for lang, tpl in tpls.items():
                rows.append(dict(frame=fid, cat=cat, gold=gold, accept=accept, lang=lang,
                                 view_en=vp[0], view_price=vp[3], order_en=op[0],
                                 view=vp[NAME_IDX[lang]], order=op[NAME_IDX[lang]], order_id=oid,
                                 new_frame=fid > len(V1_FRAMES), utt=fill(tpl, lang, vp, op)))
    for en, hi, dv, g_below, g_above in V1_COND:
        fid += 1
        tpls = {"en": en, "hi": hi, "dv": dv}
        if en in TE:
            tpls["te"] = TE[en]
        for k, (vp, op) in enumerate(zip(VIEW_PRODUCTS, ORDER_PRODUCTS)):
            price = vp[3]
            for t, gold in ((round_price(price * 1.3) or 50, g_below),
                            (max(50, round_price(price * 0.7)), g_above)):
                oid = f"4{fid:02d}{k}{rng.randint(1000, 9999)}"
                for lang, tpl in tpls.items():
                    rows.append(dict(frame=fid, cat="conditional", gold=gold, accept=[gold], lang=lang,
                                     view_en=vp[0], view_price=price, order_en=op[0],
                                     view=vp[NAME_IDX[lang]], order=op[NAME_IDX[lang]], order_id=oid,
                                     new_frame=False, threshold=t, utt=fill(tpl, lang, vp, op, t)))
    for i, r in enumerate(rows):
        r["id"] = i
    out = Path(__file__).with_name("benchmark_v2.jsonl")
    with out.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {len(rows)} items to {out}")
    print("per language:", Counter(r["lang"] for r in rows))
    print("frames:", fid, "| with Tenglish:", len({r['frame'] for r in rows if r['lang'] == 'te'}))
    print(Counter(r["cat"] for r in rows if r["lang"] == "en"))


if __name__ == "__main__":
    main()
