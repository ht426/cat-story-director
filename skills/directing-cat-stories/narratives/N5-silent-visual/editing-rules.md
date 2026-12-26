# N5 Silent Visual Story — Editing & Pacing Rules

- **Musical & Visual Rhythm**: Without speech dictating cut timing, pace cuts cleanly on physical action completions (sketch dropped, final scissor snip, starlight coat lifted, blackout click, brass lightbox switch illuminated, curtain/sign settled).
- **Scene Transitions (`soft_dip` Recommended)**: Use `editing.cut_style = "soft_dip"` (`0.35s` gentle fade-to-black dip across scene/time-skip boundaries—Atelier Rejection -> Midnight Attic Craft -> Twilight Fashion Showcase) so the film breathes like a theatrical festival short while keeping intra-scene beats crisp with hard cuts.
- **Audio Continuity**: Let the single full-length instrumental score bridge every cut seamlessly while `compose_video.py` normalizes per-shot tactile Foley levels cleanly via EBU R128 loudness normalization (`loudnorm`).
- **Zero-Credit Iteration**: Swapping the instrumental score (`--bgm <file> --bgm-volume 0.36`), tuning cut style (`hard_cut` vs `soft_dip`), or adjusting Foley cue balance reuses all existing Flow video clips at 0 Flow credits.
