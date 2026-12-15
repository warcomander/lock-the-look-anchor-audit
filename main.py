"""Lock the Character, Lock the Look (final rebuild): 7/7 anchor-audit formula.

Every shot is scored against seven identity anchors (face, hair,
outfit, palette, proportions, prop, silhouette) and regenerated
unless it passes 7/7, so drift is caught in stills before motion,
one locked voice is recorded before faces, and the finish is fixed.
Writes the 995-character formula to /output/entry.txt.
"""

import os

ENTRY = 'SCORE EVERY SHOT 7/7 OR REDO: anchor audit\nANCHORS: face/hair/outfit/palette/proportions/prop/silhouette. Identity verbatim: "Paz, 9, heart face, black bob, star pin, lemon jumper, denim skirt, 3 heads, #F2C14E/#335C81, flat 2D." Sheet front/side/back, 6 expr, 4 poses; hero=ref.\nSHOT: "[identity] [action+expression] [35mm eye-level] [soft daylight] [flat 2D], seed 42, ref 0.85, LoRA 0.8. Negative: new face/hair/outfit, extra fingers." Audit close/wide/action: 7/7 vs hero or ref up, retest. No pass, no motion. Wardrobe/props/bg locked; 6 beats want-obstacle-payoff; approved stills 4-6s, low motion, from last frame, cut on action.\nVOICE: one clone [bright child, lisp, 150wpm], take 1, before faces; lines <=8 words, 0.3s pauses, lip-sync to audio; room tone -24dB, motif -14dB, SFX on hits.\nFINISH: first/mid/last audit vs hero or redo; inpaint hands/eyes, deflicker, 2x upscale, 24fps interp; 1080x1920 CRF18, -14 LUFS.\nFIX: drift=ref up; flicker=lock seed; lips=cut words; voice=take 1.'


def main():
    # Gate: one UTF-8 text, 1-1000 characters, not whitespace-only.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
