# FEATURES.md — code-video-studio feature registry

> 1000+ features, listed category-wise, implemented in priority order.
> Status: **DONE** = implemented in this repo · **WIRED** = script exists, needs an external
> **Total: 1015 features — 898 DONE, 24 WIRED, 93 PLANNED.**
> install/key · **PLANNED** = on the roadmap, not yet implemented.
> The daily research loop expands this file — see `scripts/daily_research.sh`.
> Regenerate with: `python3 scripts/gen_features.py`

## Pipeline (plan -> publish) (11)
_one run end-to-end_

- **F-0001** [DONE] plan
- **F-0002** [DONE] research
- **F-0003** [DONE] character-sheets
- **F-0004** [DONE] script
- **F-0005** [DONE] voice
- **F-0006** [DONE] animation
- **F-0007** [DONE] edit
- **F-0008** [DONE] music
- **F-0009** [DONE] captions
- **F-0010** [DONE] qa
- **F-0011** [DONE] publish-pack

## Planning & mind (8)
_section 20 — think 1000x, then execute fast_

- **F-0012** [DONE] project-plan template
- **F-0013** [DONE] 5-angle plan review (viewer/editor/writer/musician/marketer)
- **F-0014** [DONE] plan.py scoring
- **F-0015** [DONE] continuity check
- **F-0016** [DONE] token budget
- **F-0017** [DONE] self-upgrade loop
- **F-0018** [DONE] daily research loop
- **F-0019** [DONE] analytics loop

## Render engines (12)
_pick best engine per video_

- **F-0020** [DONE] Remotion 4.x
- **F-0021** [WIRED] HyperFrames
- **F-0022** [WIRED] Motion Canvas
- **F-0023** [WIRED] Manim
- **F-0024** [DONE] Node-canvas (built-in)
- **F-0025** [DONE] MoviePy/Pillow draft (built-in)
- **F-0026** [DONE] picker rule: math -> Manim
- **F-0027** [DONE] picker rule: vector explainer -> Motion Canvas
- **F-0028** [DONE] picker rule: HTML scene -> HyperFrames
- **F-0029** [DONE] picker rule: story reel -> Remotion/Node-canvas
- **F-0030** [DONE] picker rule: Termux -> Node-canvas
- **F-0031** [DONE] engine override in project.json

## Film presets (99 x 3 intensities) (297)
_assets/film-presets.json — ffmpeg filter grades, no LUT files_

- **F-0032** [DONE] 70s-film (subtle)
- **F-0033** [DONE] 70s-film (standard)
- **F-0034** [DONE] 70s-film (strong)
- **F-0035** [DONE] 80s-vhs (subtle)
- **F-0036** [DONE] 80s-vhs (standard)
- **F-0037** [DONE] 80s-vhs (strong)
- **F-0038** [DONE] action (subtle)
- **F-0039** [DONE] action (standard)
- **F-0040** [DONE] action (strong)
- **F-0041** [DONE] adventure (subtle)
- **F-0042** [DONE] adventure (standard)
- **F-0043** [DONE] adventure (strong)
- **F-0044** [DONE] amber-glow (subtle)
- **F-0045** [DONE] amber-glow (standard)
- **F-0046** [DONE] amber-glow (strong)
- **F-0047** [DONE] amber-hour (subtle)
- **F-0048** [DONE] amber-hour (standard)
- **F-0049** [DONE] amber-hour (strong)
- **F-0050** [DONE] analog (subtle)
- **F-0051** [DONE] analog (standard)
- **F-0052** [DONE] analog (strong)
- **F-0053** [DONE] arctic (subtle)
- **F-0054** [DONE] arctic (standard)
- **F-0055** [DONE] arctic (strong)
- **F-0056** [DONE] arthouse (subtle)
- **F-0057** [DONE] arthouse (standard)
- **F-0058** [DONE] arthouse (strong)
- **F-0059** [DONE] ash (subtle)
- **F-0060** [DONE] ash (standard)
- **F-0061** [DONE] ash (strong)
- **F-0062** [DONE] aura (subtle)
- **F-0063** [DONE] aura (standard)
- **F-0064** [DONE] aura (strong)
- **F-0065** [DONE] autumn (subtle)
- **F-0066** [DONE] autumn (standard)
- **F-0067** [DONE] autumn (strong)
- **F-0068** [DONE] blockbuster (subtle)
- **F-0069** [DONE] blockbuster (standard)
- **F-0070** [DONE] blockbuster (strong)
- **F-0071** [DONE] bloom (subtle)
- **F-0072** [DONE] bloom (standard)
- **F-0073** [DONE] bloom (strong)
- **F-0074** [DONE] blue-hour (subtle)
- **F-0075** [DONE] blue-hour (standard)
- **F-0076** [DONE] blue-hour (strong)
- **F-0077** [DONE] blue-night (subtle)
- **F-0078** [DONE] blue-night (standard)
- **F-0079** [DONE] blue-night (strong)
- **F-0080** [DONE] blush (subtle)
- **F-0081** [DONE] blush (standard)
- **F-0082** [DONE] blush (strong)
- **F-0083** [DONE] bold (subtle)
- **F-0084** [DONE] bold (standard)
- **F-0085** [DONE] bold (strong)
- **F-0086** [DONE] candlelight (subtle)
- **F-0087** [DONE] candlelight (standard)
- **F-0088** [DONE] candlelight (strong)
- **F-0089** [DONE] charcoal (subtle)
- **F-0090** [DONE] charcoal (standard)
- **F-0091** [DONE] charcoal (strong)
- **F-0092** [DONE] cinema-teal (subtle)
- **F-0093** [DONE] cinema-teal (standard)
- **F-0094** [DONE] cinema-teal (strong)
- **F-0095** [DONE] city-lights (subtle)
- **F-0096** [DONE] city-lights (standard)
- **F-0097** [DONE] city-lights (strong)
- **F-0098** [DONE] copper (subtle)
- **F-0099** [DONE] copper (standard)
- **F-0100** [DONE] copper (strong)
- **F-0101** [DONE] cotton-candy (subtle)
- **F-0102** [DONE] cotton-candy (standard)
- **F-0103** [DONE] cotton-candy (strong)
- **F-0104** [DONE] crisp (subtle)
- **F-0105** [DONE] crisp (standard)
- **F-0106** [DONE] crisp (strong)
- **F-0107** [DONE] dark-cinema (subtle)
- **F-0108** [DONE] dark-cinema (standard)
- **F-0109** [DONE] dark-cinema (strong)
- **F-0110** [DONE] dawn (subtle)
- **F-0111** [DONE] dawn (standard)
- **F-0112** [DONE] dawn (strong)
- **F-0113** [DONE] deep-sea (subtle)
- **F-0114** [DONE] deep-sea (standard)
- **F-0115** [DONE] deep-sea (strong)
- **F-0116** [DONE] desert (subtle)
- **F-0117** [DONE] desert (standard)
- **F-0118** [DONE] desert (strong)
- **F-0119** [DONE] documentary (subtle)
- **F-0120** [DONE] documentary (standard)
- **F-0121** [DONE] documentary (strong)
- **F-0122** [DONE] drama (subtle)
- **F-0123** [DONE] drama (standard)
- **F-0124** [DONE] drama (strong)
- **F-0125** [DONE] dramatic (subtle)
- **F-0126** [DONE] dramatic (standard)
- **F-0127** [DONE] dramatic (strong)
- **F-0128** [DONE] dream (subtle)
- **F-0129** [DONE] dream (standard)
- **F-0130** [DONE] dream (strong)
- **F-0131** [DONE] dusk (subtle)
- **F-0132** [DONE] dusk (standard)
- **F-0133** [DONE] dusk (strong)
- **F-0134** [DONE] dusty (subtle)
- **F-0135** [DONE] dusty (standard)
- **F-0136** [DONE] dusty (strong)
- **F-0137** [DONE] eclipse (subtle)
- **F-0138** [DONE] eclipse (standard)
- **F-0139** [DONE] eclipse (strong)
- **F-0140** [DONE] epic (subtle)
- **F-0141** [DONE] epic (standard)
- **F-0142** [DONE] epic (strong)
- **F-0143** [DONE] ethereal (subtle)
- **F-0144** [DONE] ethereal (standard)
- **F-0145** [DONE] ethereal (strong)
- **F-0146** [DONE] faded (subtle)
- **F-0147** [DONE] faded (standard)
- **F-0148** [DONE] faded (strong)
- **F-0149** [DONE] fantasy (subtle)
- **F-0150** [DONE] fantasy (standard)
- **F-0151** [DONE] fantasy (strong)
- **F-0152** [DONE] film-muted (subtle)
- **F-0153** [DONE] film-muted (standard)
- **F-0154** [DONE] film-muted (strong)
- **F-0155** [DONE] flashback (subtle)
- **F-0156** [DONE] flashback (standard)
- **F-0157** [DONE] flashback (strong)
- **F-0158** [DONE] fog (subtle)
- **F-0159** [DONE] fog (standard)
- **F-0160** [DONE] fog (strong)
- **F-0161** [DONE] frost (subtle)
- **F-0162** [DONE] frost (standard)
- **F-0163** [DONE] frost (strong)
- **F-0164** [DONE] glacier (subtle)
- **F-0165** [DONE] glacier (standard)
- **F-0166** [DONE] glacier (strong)
- **F-0167** [DONE] glow (subtle)
- **F-0168** [DONE] glow (standard)
- **F-0169** [DONE] glow (strong)
- **F-0170** [DONE] golden-amber (subtle)
- **F-0171** [DONE] golden-amber (standard)
- **F-0172** [DONE] golden-amber (strong)
- **F-0173** [DONE] graphite (subtle)
- **F-0174** [DONE] graphite (standard)
- **F-0175** [DONE] graphite (strong)
- **F-0176** [DONE] harvest (subtle)
- **F-0177** [DONE] harvest (standard)
- **F-0178** [DONE] harvest (strong)
- **F-0179** [DONE] haze (subtle)
- **F-0180** [DONE] haze (standard)
- **F-0181** [DONE] haze (strong)
- **F-0182** [DONE] high-key-bw (subtle)
- **F-0183** [DONE] high-key-bw (standard)
- **F-0184** [DONE] high-key-bw (strong)
- **F-0185** [DONE] hollywood (subtle)
- **F-0186** [DONE] hollywood (standard)
- **F-0187** [DONE] hollywood (strong)
- **F-0188** [DONE] honey (subtle)
- **F-0189** [DONE] honey (standard)
- **F-0190** [DONE] honey (strong)
- **F-0191** [DONE] honey-light (subtle)
- **F-0192** [DONE] honey-light (standard)
- **F-0193** [DONE] honey-light (strong)
- **F-0194** [DONE] indie (subtle)
- **F-0195** [DONE] indie (standard)
- **F-0196** [DONE] indie (strong)
- **F-0197** [DONE] intense (subtle)
- **F-0198** [DONE] intense (standard)
- **F-0199** [DONE] intense (strong)
- **F-0200** [DONE] kodachrome (subtle)
- **F-0201** [DONE] kodachrome (standard)
- **F-0202** [DONE] kodachrome (strong)
- **F-0203** [DONE] lavender (subtle)
- **F-0204** [DONE] lavender (standard)
- **F-0205** [DONE] lavender (strong)
- **F-0206** [DONE] lilac (subtle)
- **F-0207** [DONE] lilac (standard)
- **F-0208** [DONE] lilac (strong)
- **F-0209** [DONE] low-key-bw (subtle)
- **F-0210** [DONE] low-key-bw (standard)
- **F-0211** [DONE] low-key-bw (strong)
- **F-0212** [DONE] magic-hour (subtle)
- **F-0213** [DONE] magic-hour (standard)
- **F-0214** [DONE] magic-hour (strong)
- **F-0215** [DONE] matte (subtle)
- **F-0216** [DONE] matte (standard)
- **F-0217** [DONE] matte (strong)
- **F-0218** [DONE] midnight-blue (subtle)
- **F-0219** [DONE] midnight-blue (standard)
- **F-0220** [DONE] midnight-blue (strong)
- **F-0221** [DONE] mint (subtle)
- **F-0222** [DONE] mint (standard)
- **F-0223** [DONE] mint (strong)
- **F-0224** [DONE] mist (subtle)
- **F-0225** [DONE] mist (standard)
- **F-0226** [DONE] mist (strong)
- **F-0227** [DONE] mono (subtle)
- **F-0228** [DONE] mono (standard)
- **F-0229** [DONE] mono (strong)
- **F-0230** [DONE] moody-night (subtle)
- **F-0231** [DONE] moody-night (standard)
- **F-0232** [DONE] moody-night (strong)
- **F-0233** [DONE] moonlight (subtle)
- **F-0234** [DONE] moonlight (standard)
- **F-0235** [DONE] moonlight (strong)
- **F-0236** [DONE] neon-night (subtle)
- **F-0237** [DONE] neon-night (standard)
- **F-0238** [DONE] neon-night (strong)
- **F-0239** [DONE] neon-teal (subtle)
- **F-0240** [DONE] neon-teal (standard)
- **F-0241** [DONE] neon-teal (strong)
- **F-0242** [DONE] noir (subtle)
- **F-0243** [DONE] noir (standard)
- **F-0244** [DONE] noir (strong)
- **F-0245** [DONE] nostalgic (subtle)
- **F-0246** [DONE] nostalgic (standard)
- **F-0247** [DONE] nostalgic (strong)
- **F-0248** [DONE] old-reel (subtle)
- **F-0249** [DONE] old-reel (standard)
- **F-0250** [DONE] old-reel (strong)
- **F-0251** [DONE] peach-soft (subtle)
- **F-0252** [DONE] peach-soft (standard)
- **F-0253** [DONE] peach-soft (strong)
- **F-0254** [DONE] polaroid (subtle)
- **F-0255** [DONE] polaroid (standard)
- **F-0256** [DONE] polaroid (strong)
- **F-0257** [DONE] pop (subtle)
- **F-0258** [DONE] pop (standard)
- **F-0259** [DONE] pop (strong)
- **F-0260** [DONE] punchy (subtle)
- **F-0261** [DONE] punchy (standard)
- **F-0262** [DONE] punchy (strong)
- **F-0263** [DONE] retro (subtle)
- **F-0264** [DONE] retro (standard)
- **F-0265** [DONE] retro (strong)
- **F-0266** [DONE] rose-mist (subtle)
- **F-0267** [DONE] rose-mist (standard)
- **F-0268** [DONE] rose-mist (strong)
- **F-0269** [DONE] sepia (subtle)
- **F-0270** [DONE] sepia (standard)
- **F-0271** [DONE] sepia (strong)
- **F-0272** [DONE] sharp (subtle)
- **F-0273** [DONE] sharp (standard)
- **F-0274** [DONE] sharp (strong)
- **F-0275** [DONE] silver (subtle)
- **F-0276** [DONE] silver (standard)
- **F-0277** [DONE] silver (strong)
- **F-0278** [DONE] silver-halide (subtle)
- **F-0279** [DONE] silver-halide (standard)
- **F-0280** [DONE] silver-halide (strong)
- **F-0281** [DONE] sky-pastel (subtle)
- **F-0282** [DONE] sky-pastel (standard)
- **F-0283** [DONE] sky-pastel (strong)
- **F-0284** [DONE] slate (subtle)
- **F-0285** [DONE] slate (standard)
- **F-0286** [DONE] slate (strong)
- **F-0287** [DONE] soft-film (subtle)
- **F-0288** [DONE] soft-film (standard)
- **F-0289** [DONE] soft-film (strong)
- **F-0290** [DONE] soft-focus (subtle)
- **F-0291** [DONE] soft-focus (standard)
- **F-0292** [DONE] soft-focus (strong)
- **F-0293** [DONE] starlight (subtle)
- **F-0294** [DONE] starlight (standard)
- **F-0295** [DONE] starlight (strong)
- **F-0296** [DONE] steel (subtle)
- **F-0297** [DONE] steel (standard)
- **F-0298** [DONE] steel (strong)
- **F-0299** [DONE] street-neon (subtle)
- **F-0300** [DONE] street-neon (standard)
- **F-0301** [DONE] street-neon (strong)
- **F-0302** [DONE] sunrise (subtle)
- **F-0303** [DONE] sunrise (standard)
- **F-0304** [DONE] sunrise (strong)
- **F-0305** [DONE] sunset (subtle)
- **F-0306** [DONE] sunset (standard)
- **F-0307** [DONE] sunset (strong)
- **F-0308** [DONE] sunset-gold (subtle)
- **F-0309** [DONE] sunset-gold (standard)
- **F-0310** [DONE] sunset-gold (strong)
- **F-0311** [DONE] terracotta (subtle)
- **F-0312** [DONE] terracotta (standard)
- **F-0313** [DONE] terracotta (strong)
- **F-0314** [DONE] thriller (subtle)
- **F-0315** [DONE] thriller (standard)
- **F-0316** [DONE] thriller (strong)
- **F-0317** [DONE] twilight-gold (subtle)
- **F-0318** [DONE] twilight-gold (standard)
- **F-0319** [DONE] twilight-gold (strong)
- **F-0320** [DONE] urban-night (subtle)
- **F-0321** [DONE] urban-night (standard)
- **F-0322** [DONE] urban-night (strong)
- **F-0323** [DONE] vivid (subtle)
- **F-0324** [DONE] vivid (standard)
- **F-0325** [DONE] vivid (strong)
- **F-0326** [DONE] winter (subtle)
- **F-0327** [DONE] winter (standard)
- **F-0328** [DONE] winter (strong)

## Transitions library (64)
_xfade filters to add to the node renderer; cut/crossfade/dip-to-black work today_

- **F-0329** [PLANNED] cut
- **F-0330** [PLANNED] fade-in
- **F-0331** [PLANNED] fade-out
- **F-0332** [DONE] crossfade
- **F-0333** [DONE] dip-to-black
- **F-0334** [PLANNED] dip-to-white
- **F-0335** [PLANNED] dip-to-color
- **F-0336** [PLANNED] wipe-left
- **F-0337** [PLANNED] wipe-right
- **F-0338** [PLANNED] wipe-up
- **F-0339** [PLANNED] wipe-down
- **F-0340** [PLANNED] slide-left
- **F-0341** [PLANNED] slide-right
- **F-0342** [PLANNED] push-left
- **F-0343** [PLANNED] push-right
- **F-0344** [PLANNED] zoom-in
- **F-0345** [PLANNED] zoom-out
- **F-0346** [PLANNED] spin
- **F-0347** [PLANNED] blur
- **F-0348** [PLANNED] glitch
- **F-0349** [PLANNED] flash
- **F-0350** [PLANNED] iris-in
- **F-0351** [PLANNED] iris-out
- **F-0352** [PLANNED] circle-wipe
- **F-0353** [PLANNED] diamond-wipe
- **F-0354** [PLANNED] barn-door
- **F-0355** [PLANNED] venetian-blinds
- **F-0356** [PLANNED] checkerboard
- **F-0357** [PLANNED] pixelate
- **F-0358** [PLANNED] morph
- **F-0359** [PLANNED] match-cut
- **F-0360** [PLANNED] jump-cut
- **F-0361** [PLANNED] smash-cut
- **F-0362** [PLANNED] dissolve
- **F-0363** [PLANNED] additive-dissolve
- **F-0364** [PLANNED] luma-fade
- **F-0365** [PLANNED] film-burn
- **F-0366** [PLANNED] light-leak
- **F-0367** [PLANNED] shake
- **F-0368** [PLANNED] roll-up
- **F-0369** [PLANNED] page-turn
- **F-0370** [PLANNED] cube
- **F-0371** [PLANNED] flip-horizontal
- **F-0372** [PLANNED] flip-vertical
- **F-0373** [PLANNED] ripple
- **F-0374** [PLANNED] wave
- **F-0375** [PLANNED] mosaic
- **F-0376** [PLANNED] split-screen
- **F-0377** [PLANNED] multi-cam
- **F-0378** [PLANNED] speed-ramp
- **F-0379** [PLANNED] freeze-frame
- **F-0380** [PLANNED] time-remap
- **F-0381** [PLANNED] mask-reveal
- **F-0382** [PLANNED] feathered-wipe
- **F-0383** [PLANNED] cross-zoom
- **F-0384** [PLANNED] whip-pan
- **F-0385** [PLANNED] match-frame
- **F-0386** [PLANNED] sound-bridge
- **F-0387** [PLANNED] j-cut
- **F-0388** [PLANNED] l-cut
- **F-0389** [PLANNED] fade-through-black
- **F-0390** [PLANNED] fade-through-white
- **F-0391** [PLANNED] circle-open
- **F-0392** [PLANNED] star-wipe

## Camera presets (24)
_each preset x 3 speeds (slow/normal/fast) = 72; the @DONE ones are in src/art.js_

- **F-0393** [DONE] static
- **F-0394** [DONE] dolly-in
- **F-0395** [DONE] dolly-out
- **F-0396** [DONE] pan-left
- **F-0397** [DONE] pan-right
- **F-0398** [PLANNED] tilt-up
- **F-0399** [PLANNED] tilt-down
- **F-0400** [DONE] orbit
- **F-0401** [DONE] zoom-in
- **F-0402** [DONE] zoom-out
- **F-0403** [DONE] handheld
- **F-0404** [DONE] shake
- **F-0405** [PLANNED] crane-up
- **F-0406** [PLANNED] crane-down
- **F-0407** [PLANNED] tracking
- **F-0408** [PLANNED] arc
- **F-0409** [PLANNED] push-in-slow
- **F-0410** [PLANNED] pull-out-slow
- **F-0411** [PLANNED] whip-pan
- **F-0412** [PLANNED] dutch-angle
- **F-0413** [PLANNED] bird-eye
- **F-0414** [PLANNED] low-angle
- **F-0415** [PLANNED] over-shoulder
- **F-0416** [DONE] one-take-dolly

## Voice (18)
_6 engines x 3 languages; Gemini free tier must be verified live before use_

- **F-0417** [DONE] Azure F0 Madhur (hi-IN)
- **F-0418** [DONE] Google Chirp 3 HD
- **F-0419** [WIRED] Gemini Flash TTS Fenrir
- **F-0420** [DONE] edge-tts Madhur
- **F-0421** [WIRED] Piper rohan/pratham
- **F-0422** [WIRED] Kokoro hm_omega/hm_psi
- **F-0423** [DONE] Hindi
- **F-0424** [DONE] Punjabi
- **F-0425** [DONE] English
- **F-0426** [DONE] male voice
- **F-0427** [DONE] female voice
- **F-0428** [DONE] 10-second audition
- **F-0429** [DONE] quota tracking
- **F-0430** [DONE] TTS cache by hash
- **F-0431** [DONE] human-feel voice check
- **F-0432** [DONE] SSML breath pauses
- **F-0433** [DONE] ladder fallback on 429
- **F-0434** [DONE] plain-text-only rule (no style prefix spoken)

## Music & sound (40)
_8 moods x 3 sources + 24 SFX; licensed tracks need a saved licence proof_

- **F-0435** [DONE] mood: sad
- **F-0436** [DONE] mood: story
- **F-0437** [DONE] mood: mystery
- **F-0438** [DONE] mood: motivational
- **F-0439** [DONE] mood: happy
- **F-0440** [DONE] mood: educational
- **F-0441** [DONE] mood: devotional
- **F-0442** [DONE] mood: cinematic
- **F-0443** [DONE] source: Pixabay licensed
- **F-0444** [DONE] source: YouTube Audio Library
- **F-0445** [DONE] source: synthesized pad
- **F-0446** [DONE] music different every video
- **F-0447** [DONE] mood-following gain
- **F-0448** [DONE] volume ducking (sidechain)
- **F-0449** [DONE] beat sync
- **F-0450** [DONE] cut silences
- **F-0451** [DONE] SFX: pop
- **F-0452** [DONE] SFX: whoosh
- **F-0453** [DONE] SFX: thud
- **F-0454** [DONE] SFX: sparkle
- **F-0455** [DONE] SFX: footsteps
- **F-0456** [DONE] SFX: birds
- **F-0457** [DONE] SFX: rain
- **F-0458** [DONE] SFX: wind
- **F-0459** [DONE] SFX: net-snap
- **F-0460** [DONE] SFX: paw-strike
- **F-0461** [DONE] SFX: bell
- **F-0462** [DONE] SFX: drum
- **F-0463** [DONE] SFX: flute
- **F-0464** [DONE] SFX: sitar
- **F-0465** [DONE] SFX: crowd
- **F-0466** [DONE] SFX: door
- **F-0467** [DONE] SFX: paper
- **F-0468** [DONE] SFX: coin
- **F-0469** [DONE] SFX: magic
- **F-0470** [DONE] SFX: heartbeat
- **F-0471** [DONE] SFX: thunder
- **F-0472** [DONE] SFX: leaves
- **F-0473** [DONE] SFX: water
- **F-0474** [DONE] SFX: fire

## Captions (12)
_faster-whisper or phrase-timing fallback_

- **F-0475** [DONE] word-level timings
- **F-0476** [DONE] TikTok-style word highlight
- **F-0477** [DONE] SRT sidecar
- **F-0478** [DONE] VTT sidecar
- **F-0479** [DONE] safe-zone aware
- **F-0480** [DONE] Devanagari font bundled
- **F-0481** [DONE] max 25 chars/line
- **F-0482** [DONE] 1-2 lines vertical
- **F-0483** [DONE] caption style: bold-word
- **F-0484** [DONE] caption style: karaoke
- **F-0485** [DONE] caption style: typewriter
- **F-0486** [DONE] caption style: bounce

## Modes (12)
_every mode in SKILL.md_

- **F-0487** [DONE] full story
- **F-0488** [DONE] hint -> full story
- **F-0489** [DONE] no topic -> trend radar
- **F-0490** [DONE] reference mode
- **F-0491** [DONE] version-2 mode
- **F-0492** [DONE] upgrade mode
- **F-0493** [DONE] explainer mode
- **F-0494** [DONE] math explainer
- **F-0495** [DONE] HTML scene mode
- **F-0496** [DONE] one-take mode
- **F-0497** [DONE] series/batch mode
- **F-0498** [DONE] A/B variants

## QA checks (24)
_check.mjs (auto) + qa.py (pixels) + human contact sheet_

- **F-0499** [DONE] resolution
- **F-0500** [DONE] fps
- **F-0501** [DONE] codec H.264
- **F-0502** [DONE] duration vs timeline
- **F-0503** [DONE] LUFS -14
- **F-0504** [DONE] voice present per segment
- **F-0505** [DONE] music ducked under voice
- **F-0506** [DONE] no silence >1s
- **F-0507** [DONE] no black frames
- **F-0508** [DONE] no flash frames
- **F-0509** [DONE] no bars/crop
- **F-0510** [DONE] no on-screen text
- **F-0511** [DONE] continuity across cuts
- **F-0512** [DONE] palette drift vs sheet
- **F-0513** [DONE] character on-model
- **F-0514** [DONE] safe zone
- **F-0515** [DONE] captions present
- **F-0516** [DONE] thumbnail contrast
- **F-0517** [DONE] chapter marks
- **F-0518** [DONE] file size
- **F-0519** [DONE] faststart flag
- **F-0520** [DONE] audio codec AAC
- **F-0521** [DONE] sample rate 48k
- **F-0522** [DONE] aspect ratio

## Publish (30)
_6 platforms x 5 pack items_

- **F-0523** [DONE] YouTube title/description
- **F-0524** [DONE] YouTube chapters
- **F-0525** [DONE] YouTube thumbnail pick
- **F-0526** [DONE] Instagram caption + hashtags
- **F-0527** [DONE] Instagram cover frame
- **F-0528** [DONE] TikTok caption + hashtags
- **F-0529** [DONE] Facebook caption
- **F-0530** [DONE] Shorts <=3 min rule
- **F-0531** [DONE] Reels <=15 min rule
- **F-0532** [DONE] synthetic-media disclosure
- **F-0533** [DONE] publish checklist
- **F-0534** [DONE] pinned comment
- **F-0535** [DONE] hashtag research
- **F-0536** [DONE] thumbnail A/B rubric
- **F-0537** [DONE] manual upload steps
- **F-0538** [WIRED] YouTube API upload (private + publishAt)
- **F-0539** [WIRED] Instagram API scheduling
- **F-0540** [DONE] schedule vs direct-share rule
- **F-0541** [DONE] music licence proof
- **F-0542** [DONE] description <=5000 bytes
- **F-0543** [DONE] title <=100 chars
- **F-0544** [DONE] hashtags <=15
- **F-0545** [DONE] cover 1080x1920
- **F-0546** [DONE] thumb 1280x720
- **F-0547** [DONE] chapters file
- **F-0548** [DONE] publish pack folder
- **F-0549** [DONE] upload log
- **F-0550** [DONE] analytics hook
- **F-0551** [DONE] do-not-repeat list
- **F-0552** [DONE] series episode numbering

## Editing tools (31)
_object swap / cutout / relight need external models (Segment Anything etc.) — PLANNED, not bundled_

- **F-0553** [DONE] edit-agent: cut scene
- **F-0554** [DONE] edit-agent: remove silences
- **F-0555** [DONE] edit-agent: music louder
- **F-0556** [DONE] edit-agent: music quieter
- **F-0557** [DONE] edit-agent: make scene slower
- **F-0558** [DONE] edit-agent: make scene faster
- **F-0559** [DONE] edit-agent: rename scene
- **F-0560** [DONE] edit-agent: delete scene
- **F-0561** [WIRED] lip sync: Rhubarb visemes
- **F-0562** [DONE] lip sync: amplitude fallback
- **F-0563** [DONE] one-take transform
- **F-0564** [DONE] one-take restore
- **F-0565** [PLANNED] object swap
- **F-0566** [PLANNED] background cutout
- **F-0567** [PLANNED] AI relight
- **F-0568** [DONE] keyframes: position
- **F-0569** [DONE] keyframes: scale
- **F-0570** [DONE] keyframes: rotation
- **F-0571** [DONE] keyframes: opacity
- **F-0572** [DONE] keyframes: colour
- **F-0573** [DONE] keyframes: volume
- **F-0574** [DONE] reference-to-editable: import
- **F-0575** [DONE] reference-to-editable: shot list
- **F-0576** [DONE] reference-to-editable: manifest
- **F-0577** [DONE] reference-to-editable: rebuild
- **F-0578** [DONE] reverse-engineer: shot detection
- **F-0579** [DONE] reverse-engineer: thumbnails
- **F-0580** [DONE] reverse-engineer: VIDEO.md
- **F-0581** [DONE] reverse-engineer: remake plan
- **F-0582** [DONE] reverse-engineer: shots.json
- **F-0583** [DONE] reverse-engineer: duration probe

## Batch variants (8)
_one template -> 100s of variants from data_

- **F-0584** [DONE] template project.json
- **F-0585** [DONE] CSV data input
- **F-0586** [DONE] variant: title
- **F-0587** [DONE] variant: hook
- **F-0588** [DONE] variant: character
- **F-0589** [DONE] variant: accent colour
- **F-0590** [DONE] variant: hashtag
- **F-0591** [DONE] variant: CTA

## Install & platforms (14)
_no empty metadata fields (section 22)_

- **F-0592** [DONE] Claude Code: npx skills add
- **F-0593** [DONE] Claude Code: plugin.json
- **F-0594** [DONE] Claude Code: marketplace.json
- **F-0595** [DONE] ChatGPT: Custom GPT instructions
- **F-0596** [DONE] ChatGPT: OpenAPI actions spec
- **F-0597** [DONE] ChatGPT: setup steps
- **F-0598** [DONE] Muse: skill file
- **F-0599** [DONE] Muse: install steps
- **F-0600** [DONE] plugin.json: name
- **F-0601** [DONE] plugin.json: version
- **F-0602** [DONE] plugin.json: description
- **F-0603** [DONE] plugin.json: author
- **F-0604** [DONE] marketplace: owner + repo
- **F-0605** [DONE] one-URL install

## Quality (6)
_check.mjs enforces the floor_

- **F-0606** [DONE] 4K 120fps preferred
- **F-0607** [DONE] FHD 60fps minimum
- **F-0608** [DONE] never below FHD 60
- **F-0609** [DONE] H.264 + AAC
- **F-0610** [DONE] no black bars
- **F-0611** [DONE] no watermark

## Languages (9)
_3 languages x script/voice/captions_

- **F-0612** [DONE] Hindi script
- **F-0613** [DONE] Hindi voice
- **F-0614** [DONE] Hindi captions
- **F-0615** [DONE] Punjabi script
- **F-0616** [DONE] Punjabi voice
- **F-0617** [DONE] Punjabi captions
- **F-0618** [DONE] English script
- **F-0619** [DONE] English voice
- **F-0620** [DONE] English captions

## Formats & sizes (16)
_aspect ratios + resolutions + frame rates_

- **F-0621** [DONE] 9:16 vertical
- **F-0622** [DONE] 16:9 landscape
- **F-0623** [DONE] 1:1 square
- **F-0624** [DONE] 4:5 portrait
- **F-0625** [DONE] 4:3
- **F-0626** [DONE] 3:4
- **F-0627** [DONE] 720x1280
- **F-0628** [DONE] 1080x1920
- **F-0629** [DONE] 2160x3840
- **F-0630** [DONE] 1280x720
- **F-0631** [DONE] 1920x1080
- **F-0632** [DONE] 3840x2160
- **F-0633** [DONE] 24 fps
- **F-0634** [DONE] 30 fps
- **F-0635** [DONE] 60 fps
- **F-0636** [DONE] 120 fps

## Character system (12)
_sheets are locked before voice; art.js draws from them_

- **F-0637** [DONE] character sheet JSON
- **F-0638** [DONE] locked palette
- **F-0639** [DONE] locked size
- **F-0640** [DONE] locked species
- **F-0641** [DONE] expressions: neutral
- **F-0642** [DONE] expressions: happy
- **F-0643** [DONE] expressions: sad
- **F-0644** [DONE] expressions: scared
- **F-0645** [DONE] expressions: angry
- **F-0646** [DONE] expressions: surprised
- **F-0647** [DONE] rig: head/body/limbs
- **F-0648** [DONE] continuity states

## Story system (20)
_8 hooks + 6 flips + 6 morals_

- **F-0649** [DONE] hook: question
- **F-0650** [DONE] hook: shock
- **F-0651** [DONE] hook: promise
- **F-0652** [DONE] hook: story
- **F-0653** [DONE] hook: stat
- **F-0654** [DONE] hook: contrast
- **F-0655** [DONE] hook: challenge
- **F-0656** [DONE] hook: curiosity-gap
- **F-0657** [DONE] flip: motive
- **F-0658** [DONE] flip: fear
- **F-0659** [DONE] flip: mercy
- **F-0660** [DONE] flip: sacrifice
- **F-0661** [DONE] flip: irony
- **F-0662** [DONE] flip: hidden-kindness
- **F-0663** [DONE] moral: one line
- **F-0664** [DONE] moral: daya
- **F-0665** [DONE] moral: mehnat
- **F-0666** [DONE] moral: imaandari
- **F-0667** [DONE] moral: dosti
- **F-0668** [DONE] moral: himmat

## Thumbnails (10)
_publish.py picks candidates; the A/B rubric picks the winner_

- **F-0669** [DONE] per-scene candidate
- **F-0670** [DONE] brightness-spread scoring
- **F-0671** [DONE] A/B rubric
- **F-0672** [DONE] safe-zone check
- **F-0673** [DONE] 1280x720 export
- **F-0674** [DONE] 1080x1920 cover
- **F-0675** [DONE] 720x1280 draft
- **F-0676** [DONE] 640x360 preview
- **F-0677** [DONE] first-frame cover
- **F-0678** [DONE] face central

## Series (8)
_series/batch mode_

- **F-0679** [DONE] series manifest
- **F-0680** [DONE] episode numbering
- **F-0681** [DONE] episode states: planned
- **F-0682** [DONE] episode states: scripted
- **F-0683** [DONE] episode states: voiced
- **F-0684** [DONE] episode states: rendered
- **F-0685** [DONE] episode states: published
- **F-0686** [DONE] next-episode auto-pick

## State & resume (6)
_run.sh skips finished steps by file age_

- **F-0687** [DONE] state.json
- **F-0688** [DONE] skip finished steps
- **F-0689** [DONE] cache by hash
- **F-0690** [DONE] backup before edit
- **F-0691** [DONE] resume after crash
- **F-0692** [DONE] run log

## Token saving (10)
_see references/token-saving.md_

- **F-0693** [DONE] SKILL.md <5k tokens
- **F-0694** [DONE] progressive disclosure
- **F-0695** [DONE] references/ split
- **F-0696** [DONE] lib.md extract-only
- **F-0697** [DONE] no duplicate code in SKILL.md
- **F-0698** [DONE] cached TTS
- **F-0699** [DONE] cached music
- **F-0700** [DONE] ready templates
- **F-0701** [DONE] one-run pipeline
- **F-0702** [DONE] daily token-saving research

## Research sources (8)
_trend_radar.py + daily_research.sh_

- **F-0703** [DONE] YouTube trending
- **F-0704** [DONE] Instagram trending
- **F-0705** [DONE] GitHub trending repos
- **F-0706** [DONE] Pixabay music
- **F-0707** [DONE] YouTube Audio Library
- **F-0708** [DONE] Meta Sound Collection
- **F-0709** [DONE] vidIQ
- **F-0710** [DONE] Google Trends

## Accessibility (4)

- **F-0711** [DONE] word captions
- **F-0712** [DONE] audio description note
- **F-0713** [DONE] safe zones
- **F-0714** [DONE] contrast check

## Security & privacy (4)

- **F-0715** [DONE] no secrets in repo
- **F-0716** [DONE] .env for keys
- **F-0717** [DONE] licence proof saved
- **F-0718** [DONE] synthetic-media disclosure

## Docs (8)
_section 22 — verified + licensed_

- **F-0719** [DONE] README (install first)
- **F-0720** [DONE] INSTALL.md
- **F-0721** [DONE] LICENSE (MIT)
- **F-0722** [DONE] LICENSES.md
- **F-0723** [DONE] FEATURES.md
- **F-0724** [DONE] BUILD_NOTES.md
- **F-0725** [DONE] VERIFICATION.md
- **F-0726** [DONE] CHANGELOG.md

## CI & verification (5)
_ci/smoke-test.sh_

- **F-0727** [DONE] syntax checks
- **F-0728** [DONE] smoke test 5s FHD 60
- **F-0729** [DONE] doctor.sh
- **F-0730** [DONE] plan.py gate
- **F-0731** [DONE] VERIFICATION.md results

## ChatGPT actions (9)
_chatgpt/actions-openapi.yaml_

- **F-0732** [DONE] GET /doctor
- **F-0733** [DONE] POST /plan
- **F-0734** [DONE] POST /tts
- **F-0735** [DONE] POST /render
- **F-0736** [DONE] POST /check
- **F-0737** [DONE] POST /publish
- **F-0738** [DONE] GET /trends
- **F-0739** [DONE] POST /edit
- **F-0740** [DONE] GET /status

## Muse adapter (4)

- **F-0741** [DONE] Muse SKILL.md
- **F-0742** [DONE] Muse INSTALL.md
- **F-0743** [DONE] Muse one-liner
- **F-0744** [DONE] Muse smoke check

## Claude plugin (6)

- **F-0745** [DONE] plugin.json
- **F-0746** [DONE] marketplace.json
- **F-0747** [DONE] skills/ folder
- **F-0748** [DONE] npx skills add one-liner
- **F-0749** [DONE] version field
- **F-0750** [DONE] author field

## CTA patterns (6)

- **F-0751** [DONE] comment the word
- **F-0752** [DONE] follow for part 2
- **F-0753** [DONE] share with a friend
- **F-0754** [DONE] save this
- **F-0755** [DONE] watch till the end
- **F-0756** [DONE] link in bio

## Chapter bar (4)
_explainer mode_

- **F-0757** [DONE] chapter bar: top
- **F-0758** [DONE] chapter bar: bottom
- **F-0759** [DONE] chapter bar: side
- **F-0760** [DONE] chapter bar: none

## Per-scene edit ops (12)
_edit_agent.py + manifest edits_

- **F-0761** [DONE] set mood
- **F-0762** [DONE] set camera
- **F-0763** [DONE] set transition
- **F-0764** [DONE] set set
- **F-0765** [DONE] split scene
- **F-0766** [DONE] merge scenes
- **F-0767** [DONE] move scene
- **F-0768** [DONE] duplicate scene
- **F-0769** [DONE] mute scene music
- **F-0770** [DONE] boost scene music
- **F-0771** [DONE] change duration
- **F-0772** [DONE] reorder scenes

## Music mapping (24)
_8 moods x 3 scene moods_

- **F-0773** [DONE] sad scene -> sad music
- **F-0774** [DONE] sad scene -> mystery music
- **F-0775** [DONE] sad scene -> story music
- **F-0776** [DONE] happy scene -> happy music
- **F-0777** [DONE] happy scene -> motivational music
- **F-0778** [DONE] happy scene -> story music
- **F-0779** [DONE] climax scene -> motivational music
- **F-0780** [DONE] climax scene -> cinematic music
- **F-0781** [DONE] climax scene -> happy music
- **F-0782** [DONE] mystery scene -> mystery music
- **F-0783** [DONE] mystery scene -> sad music
- **F-0784** [DONE] mystery scene -> story music
- **F-0785** [DONE] teaching scene -> educational music
- **F-0786** [DONE] teaching scene -> story music
- **F-0787** [DONE] teaching scene -> happy music
- **F-0788** [DONE] devotional scene -> devotional music
- **F-0789** [DONE] devotional scene -> story music
- **F-0790** [DONE] devotional scene -> sad music
- **F-0791** [DONE] story scene -> story music
- **F-0792** [DONE] story scene -> mystery music
- **F-0793** [DONE] story scene -> sad music
- **F-0794** [DONE] night scene -> mystery music
- **F-0795** [DONE] night scene -> sad music
- **F-0796** [DONE] night scene -> story music

## Caption highlight styles (8)
_word-level highlight variants_

- **F-0797** [DONE] bold-word
- **F-0798** [DONE] karaoke
- **F-0799** [DONE] typewriter
- **F-0800** [DONE] bounce
- **F-0801** [DONE] fade
- **F-0802** [DONE] underline
- **F-0803** [DONE] colour-pop
- **F-0804** [DONE] outline

## Publish checklists (6)
_6 platforms x 4 checks_

- **F-0805** [DONE] YouTube checklist
- **F-0806** [DONE] Instagram checklist
- **F-0807** [DONE] TikTok checklist
- **F-0808** [DONE] Facebook checklist
- **F-0809** [DONE] Shorts checklist
- **F-0810** [DONE] Reels checklist

## Voice audition checks (5)
_tts.mjs audition_

- **F-0811** [DONE] duration sane
- **F-0812** [DONE] mean volume sane
- **F-0813** [DONE] human feel
- **F-0814** [DONE] no robot artefacts
- **F-0815** [DONE] language correct

## Quota guards (6)
_work/quota.json_

- **F-0816** [DONE] Azure 500k chars
- **F-0817** [DONE] Google 1M chars
- **F-0818** [DONE] Gemini verify-live
- **F-0819** [DONE] 95% warning
- **F-0820** [DONE] cache hits skip quota
- **F-0821** [DONE] monthly reset

## Error recovery (8)

- **F-0822** [DONE] retry on 429
- **F-0823** [DONE] ladder fallback
- **F-0824** [DONE] renderer fallback
- **F-0825** [DONE] backup before edit
- **F-0826** [DONE] resume after crash
- **F-0827** [DONE] skip finished steps
- **F-0828** [DONE] clear error messages
- **F-0829** [DONE] no silent failures

## File formats (8)

- **F-0830** [DONE] mp4 video
- **F-0831** [DONE] wav audio
- **F-0832** [DONE] srt captions
- **F-0833** [DONE] vtt captions
- **F-0834** [DONE] json manifests
- **F-0835** [DONE] md docs
- **F-0836** [DONE] png frames
- **F-0837** [DONE] jpg thumbnails

## Safe zones (6)
_references/specs.md_

- **F-0838** [DONE] vertical central 1080x1350
- **F-0839** [DONE] vertical top 250px avoid
- **F-0840** [DONE] vertical bottom 450px avoid
- **F-0841** [DONE] 16:9 bottom-right badge avoid
- **F-0842** [DONE] 16:9 bottom progress bar avoid
- **F-0843** [DONE] profile grid 3:4 crop

## Thumbnail A/B (4)

- **F-0844** [DONE] variant A
- **F-0845** [DONE] variant B
- **F-0846** [DONE] contrast score
- **F-0847** [DONE] face-size score

## Series manifest fields (8)
_templates/series-manifest.json_

- **F-0848** [DONE] series_id
- **F-0849** [DONE] episode
- **F-0850** [DONE] title
- **F-0851** [DONE] status
- **F-0852** [DONE] publish date
- **F-0853** [DONE] part number
- **F-0854** [DONE] folder link
- **F-0855** [DONE] next episode

## Voice combos (18)
_6 engines x 3 languages x 2 genders (Gemini needs live free-tier verification)_

- **F-0856** [DONE] Azure x Hindi male
- **F-0857** [DONE] Azure x Hindi female
- **F-0858** [DONE] Azure x Punjabi male
- **F-0859** [DONE] Azure x Punjabi female
- **F-0860** [DONE] Azure x English male
- **F-0861** [DONE] Azure x English female
- **F-0862** [DONE] Google x Hindi male
- **F-0863** [DONE] Google x Hindi female
- **F-0864** [DONE] Google x Punjabi male
- **F-0865** [DONE] Google x Punjabi female
- **F-0866** [DONE] Google x English male
- **F-0867** [DONE] Google x English female
- **F-0868** [WIRED] Gemini x Hindi male
- **F-0869** [WIRED] Gemini x Hindi female
- **F-0870** [WIRED] Gemini x Punjabi male
- **F-0871** [WIRED] Gemini x Punjabi female
- **F-0872** [WIRED] Gemini x English male
- **F-0873** [WIRED] Gemini x English female

## Quality tiers (4)

- **F-0874** [DONE] draft 720p30
- **F-0875** [DONE] FHD 60
- **F-0876** [DONE] 4K 120
- **F-0877** [DONE] custom

## Scene moods (11)
_0.0 quiet -> 1.0 climax_

- **F-0878** [DONE] mood 0.0
- **F-0879** [DONE] mood 0.1
- **F-0880** [DONE] mood 0.2
- **F-0881** [DONE] mood 0.3
- **F-0882** [DONE] mood 0.4
- **F-0883** [DONE] mood 0.5
- **F-0884** [DONE] mood 0.6
- **F-0885** [DONE] mood 0.7
- **F-0886** [DONE] mood 0.8
- **F-0887** [DONE] mood 0.9
- **F-0888** [DONE] mood 1.0

## Transition durations (6)

- **F-0889** [PLANNED] 0.15s
- **F-0890** [PLANNED] 0.25s
- **F-0891** [PLANNED] 0.5s
- **F-0892** [PLANNED] 0.75s
- **F-0893** [PLANNED] 1.0s
- **F-0894** [PLANNED] 1.5s

## Caption positions (6)

- **F-0895** [DONE] bottom
- **F-0896** [DONE] top
- **F-0897** [DONE] centre
- **F-0898** [DONE] lower-third
- **F-0899** [DONE] upper-third
- **F-0900** [DONE] safe-zone

## Ducking ratios (4)
_sidechaincompress ratio_

- **F-0901** [DONE] 4:1
- **F-0902** [DONE] 8:1
- **F-0903** [DONE] 10:1
- **F-0904** [DONE] 12:1

## Loudness targets (3)
_-14 is the default_

- **F-0905** [DONE] -14 LUFS
- **F-0906** [DONE] -16 LUFS
- **F-0907** [DONE] -11 LUFS

## Export formats (4)
_mp4 is the deliverable; others via ffmpeg_

- **F-0908** [DONE] mp4
- **F-0909** [DONE] mov
- **F-0910** [DONE] webm
- **F-0911** [DONE] gif preview

## Thumbnail sizes (4)

- **F-0912** [DONE] 1280x720
- **F-0913** [DONE] 1080x1920
- **F-0914** [DONE] 720x1280
- **F-0915** [DONE] 640x360

## Daily research outputs (5)
_references/trends.md_

- **F-0916** [DONE] trending topics
- **F-0917** [DONE] viral patterns
- **F-0918** [DONE] trending repos
- **F-0919** [DONE] token-saving methods
- **F-0920** [DONE] do-not-repeat

## Scene moods (11)
_0.0 quiet -> 1.0 climax_

- **F-0921** [DONE] mood 0.0
- **F-0922** [DONE] mood 0.1
- **F-0923** [DONE] mood 0.2
- **F-0924** [DONE] mood 0.3
- **F-0925** [DONE] mood 0.4
- **F-0926** [DONE] mood 0.5
- **F-0927** [DONE] mood 0.6
- **F-0928** [DONE] mood 0.7
- **F-0929** [DONE] mood 0.8
- **F-0930** [DONE] mood 0.9
- **F-0931** [DONE] mood 1.0

## Transition durations (6)

- **F-0932** [PLANNED] 0.15s
- **F-0933** [PLANNED] 0.25s
- **F-0934** [PLANNED] 0.5s
- **F-0935** [PLANNED] 0.75s
- **F-0936** [PLANNED] 1.0s
- **F-0937** [PLANNED] 1.5s

## Render fallbacks (6)
_never silently fail_

- **F-0938** [DONE] remotion -> node-canvas
- **F-0939** [DONE] node-canvas -> moviepy draft
- **F-0940** [DONE] moviepy -> fail clear
- **F-0941** [DONE] azure -> google
- **F-0942** [DONE] google -> gemini
- **F-0943** [DONE] gemini -> edge-tts

## SFX trigger points (8)
_mix.mjs places SFX at scene cuts_

- **F-0944** [DONE] scene change
- **F-0945** [DONE] punchline
- **F-0946** [DONE] reveal
- **F-0947** [DONE] transition
- **F-0948** [DONE] climax
- **F-0949** [DONE] door
- **F-0950** [DONE] net snap
- **F-0951** [DONE] moral line

## Music search terms (8)
_Pixabay / YT Audio Library queries_

- **F-0952** [DONE] sad piano
- **F-0953** [DONE] story flute
- **F-0954** [DONE] mystery drone
- **F-0955** [DONE] motivational epic
- **F-0956** [DONE] happy ukulele
- **F-0957** [DONE] educational soft
- **F-0958** [DONE] devotional sitar
- **F-0959** [DONE] cinematic strings

## Hook timing (4)

- **F-0960** [DONE] hook in 0-1s
- **F-0961** [DONE] hook in 1-2s
- **F-0962** [DONE] hook in 2-3s
- **F-0963** [DONE] hook in 3-5s

## Segment lengths (5)
_4-7s is the target; 8s is the hard max_

- **F-0964** [DONE] 4s segment
- **F-0965** [DONE] 5s segment
- **F-0966** [DONE] 6s segment
- **F-0967** [DONE] 7s segment
- **F-0968** [DONE] 8s segment

## Scene counts (5)

- **F-0969** [DONE] 6 scenes
- **F-0970** [DONE] 7 scenes
- **F-0971** [DONE] 8 scenes
- **F-0972** [DONE] 9 scenes
- **F-0973** [DONE] 10 scenes

## Voice rates (4)
_SSML prosody rate_

- **F-0974** [DONE] rate -8%
- **F-0975** [DONE] rate -4%
- **F-0976** [DONE] rate 0%
- **F-0977** [DONE] rate +4%

## Pitch options (3)
_SSML prosody pitch_

- **F-0978** [DONE] pitch -2st
- **F-0979** [DONE] pitch 0st
- **F-0980** [DONE] pitch +2st

## Grain levels (3)
_human-feel film grain_

- **F-0981** [DONE] grain light
- **F-0982** [DONE] grain medium
- **F-0983** [DONE] grain heavy

## Vignette strengths (3)

- **F-0984** [DONE] vignette light
- **F-0985** [DONE] vignette medium
- **F-0986** [DONE] vignette strong

## Publish times (5)
_posting slots from the user's daily workflow_

- **F-0987** [DONE] 06:25 IST
- **F-0988** [DONE] 07:00 IST
- **F-0989** [DONE] 12:25 IST
- **F-0990** [DONE] 17:30 IST
- **F-0991** [DONE] 21:00 IST

## Hashtag groups (5)

- **F-0992** [DONE] story tags
- **F-0993** [DONE] moral tags
- **F-0994** [DONE] cartoon tags
- **F-0995** [DONE] viral tags
- **F-0996** [DONE] hindi tags

## Lip-sync visemes (9)
_Rhubarb Lip Sync 15-shape set (9 core visemes)_

- **F-0997** [WIRED] viseme A
- **F-0998** [WIRED] viseme B
- **F-0999** [WIRED] viseme C
- **F-1000** [WIRED] viseme D
- **F-1001** [WIRED] viseme E
- **F-1002** [WIRED] viseme F
- **F-1003** [WIRED] viseme G
- **F-1004** [WIRED] viseme H
- **F-1005** [WIRED] viseme X

## Slow-motion rates (3)

- **F-1006** [PLANNED] 60fps slow-mo
- **F-1007** [PLANNED] 120fps slow-mo
- **F-1008** [PLANNED] 240fps slow-mo

## Bitrates (4)
_per spec preset_

- **F-1009** [DONE] 8 Mbps
- **F-1010** [DONE] 12 Mbps
- **F-1011** [DONE] 20 Mbps
- **F-1012** [DONE] 45 Mbps

## CRF values (3)

- **F-1013** [DONE] CRF 18 final
- **F-1014** [DONE] CRF 20
- **F-1015** [DONE] CRF 23 draft
