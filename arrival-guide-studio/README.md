# Arrival Guide Studio

A reusable AI skill for accurate, premium business arrival guides: map evidence, lane-tracked animation, media QA, branded inline email and Google Maps/Waze navigation.

## Install

Download the release ZIP and extract `arrival-guide-studio` into your agent's skills directory. For Codex, use `~/.codex/skills/arrival-guide-studio`. Restart or refresh the host's skill discovery if needed. Repository: https://github.com/DesiGyorgy/arrival-guide-studio ; install the arrival-guide-studio subfolder using your host's skill installer.

Invoke: `$arrival-guide-studio Create an animated arrival guide for my business using these coordinates and this email template.`

Other AI hosts may support SKILL.md folders or require manual import. This is an instruction package, not a universal executable; accounts, browser access, render tools and email integration must be supplied by the host. Python 3 + FFmpeg/FFprobe are needed only for the export helper. After Effects and Earth Studio are optional production routes, not bundled dependencies.

## Contents

- SKILL.md: workflow and scope
- references/: precise production and email delivery procedures
- assets/: neutral email block and blank project brief
- scripts/export_media.py: measured, non-overwriting media exports

The package contains no customer records, private coordinates, company signatures, secrets or map/video assets. It does not authorize messages, account changes or publishing. Large auto-playing photographic GIFs still require real size/quality testing; this skill does not promise universal email support.

## GitHub publication

Repository name suggestion: `arrival-guide-studio`. This distribution uses the repository MIT license. Publish only sanitized workflow files and authorized demonstration media. Check third-party map/media terms separately. Do not upload real case outputs or credentials.
