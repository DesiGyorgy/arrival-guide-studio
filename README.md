# Arrival Guide Studio

**Turn a confusing entrance into a clear, premium arrival experience.**

A portable AI skill for geographically checked arrival animations, branded email integration, and Google Maps / Waze navigation.

![Arrival Guide Studio animated demonstration](media/arrival-guide-demo.gif)

[Watch or download the 10-second MP4 demo](media/arrival-guide-demo.mp4)

*The demo above uses a fictional illustrated location. It demonstrates presentation and route animation, not a verified real-world navigation route. Production guides use your own verified location and approved brand template. The displayed navigation labels are illustrative.*

## 3D imagery reference: Google Earth Studio

[![Official Google Earth Studio showcase preview](https://www.google.com/earth/studio/assets/static/images/standalone-video-poster.png)](https://www.google.com/earth/studio/)

*Official showcase preview from [Google Earth Studio](https://www.google.com/earth/studio/), linked from Google's website. This is a third-party visual reference, not an output of this skill, and is excluded from this repository's MIT license. Google and applicable imagery-provider rights remain with their respective owners. No endorsement or affiliation is implied.*

## What the workflow covers

- Verify the actual entrance, pickup or parking coordinate and nearby landmarks.
- Plan both approaches and track route graphics along the intended lanes.
- Produce editable animation and diagnose source/compositor rendering errors.
- Measure MP4/GIF exports, preserve full motion, and test quality at mobile size.
- Fit the guide and navigation buttons into an existing approved email design.
- Save a reviewable draft and separate rendering, sending and recipient-device testing.

## Install in Codex

Download the skill ZIP from [Releases](https://github.com/DesiGyorgy/arrival-guide-studio/releases/latest) and extract its `arrival-guide-studio` folder into `~/.codex/skills/`. Refresh skill discovery or restart the host if necessary.

Alternatively, install the `arrival-guide-studio` folder from this repository using your host's GitHub skill installer.

Example request:

> Use $arrival-guide-studio to create an animated arrival guide for my business, using these coordinates and our existing email template. Prepare a test draft for review before sending.

## Requirements and compatibility

The skill is a workflow package, not a video-generation service. Your AI host needs suitable file/media tools and, for email work, an authorized email integration or browser. The optional export helper needs Python 3, FFmpeg and FFprobe. After Effects and Earth Studio are optional production routes and are not bundled. Other hosts may require manual SKILL.md import; universal one-click compatibility is not claimed.

Automatic inline animation and a clickable video preview are different options. The skill preserves the user's choice, measures file sizes and explains client limitations. Large photographic GIFs can exceed practical email budgets; it does not guarantee animation in every email client. Map/media attribution and licensing must be checked for each production project.

## Package

See [SKILL.md](arrival-guide-studio/SKILL.md) for the entrypoint. Supporting production/email references, a neutral email block, a blank case brief and a non-overwriting export helper are included. No real customer data, private location, brand signature, credential or original map footage is included.

The fictional demo can be regenerated with Pillow and FFmpeg using `python tools/render_demo.py`. Its illustration and animation are deterministic; it does not demonstrate Earth Studio photorealism.

## License

MIT for the original skill instructions, helper code, templates and fictional demo in this repository. This does not license third-party mapping imagery, fonts, software, trademarks or customer material.
