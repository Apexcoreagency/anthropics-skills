# Open-source tools (researched Dec 2026)

Check each licence on GitHub before commercial use. Star counts and claims below come from the projects or vendor blogs.

## Making the video in code (what this skill uses, and alternatives)
| Tool | Licence | Use it for |
|---|---|---|
| **Lemo-Opuscar** (lemomo-ai/lemo-opuscar, Peter's fork) | See its LICENSE / REUSE.toml | **Current engine.** 99 film styles, Kokoro voice, sampler music, SFX and render tools |
| **HyperFrames** (heygen-com/hyperframes) | Apache 2.0, commercial at any scale | HTML/CSS/JS video, close to how the sting and banner pages work |
| **Revideo** (redotvideo/revideo) | MIT | TypeScript video with a render API, for making many variants automatically |
| **Motion Canvas** | MIT | Code-driven 2D motion graphics |
| **Remotion** (remotion-dev/remotion) | Source-available; companies above a size need a paid licence (check its current terms) | React video. Popular, but mind the licence |
| **Manim** | MIT | Maths- and diagram-style animation |

## Voice
| Tool | Notes |
|---|---|
| **Kokoro** | The current voice (af_heart). Free and fast, and runs on CPU |
| **Chatterbox** (Resemble AI) | Voice cloning. Only clone with the person's written permission |

## AI UGC (a "person talking" hook)
These all need a **GPU**. The cloud workspace has none, so run them on a rented GPU or use a paid service.
| Tool | Notes |
|---|---|
| **LatentSync** (ByteDance) | Lip-syncs a video of a person to new audio. Sync.so calls it the quality pick |
| **MuseTalk** (Tencent) | Real-time lip-sync, the faster option |
| **SadTalker** | A talking head from one photo plus audio. Looks dated |
| **Wav2Lip** | The classic. Its original licence is for research / non-commercial use, so don't use it for client work |
| **Showrunner** (doziben/showrunner) | Script → storyboard → lip-synced avatar clips. Needs paid APIs (ElevenLabs, Replicate, fal) |

A real person (Peter, or a hired creator with a signed release) filmed on a phone is still the most trusted "UGC" look. Use AI faces only with a clear AI label, and never make one look like a real person who didn't agree.
