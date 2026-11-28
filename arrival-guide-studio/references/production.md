# Production and visual QA

## Map evidence and project structure

Use a clean overhead/oblique reference and mark the actual entry point. Include a recognizable nearby landmark without making it appear to be the destination. Show two approaches if relevant. Ask only for missing information that changes the route or deliverable. Preserve the original sources and note their provenance.

Keep separate source, editable-project, overlay-frames, delivery and inspection directories. Save each approved revision under a new version. Suggested starting dimensions are 1080×1350, 30 fps, approximately 10–16 seconds; these are design starting points, not universal constraints. A reduced email crop changes the aspect ratio: report the new dimensions.

For Google Earth Studio, verify access, attribution and applicable current export/use terms before production. Do not accept new legal agreements or bypass security prompts on the user's behalf without the required authority. Account access, camera export and rendering are separate states. Other legitimate mapping/3D sources can replace Earth Studio. Never claim that an internal-use intention automatically removes licensing obligations.

## Camera and lane-tracked paths

A reference can guide pace, restrained glow and labels; it is not a license to copy another producer's footage. An axonometric/oblique view should show the road context and parking entry. Avoid a dramatic fly-through that hides the last turn.

In After Effects, import the camera data and tracking points that belong to the exact source render. Keep frame rate, dimensions, duration and time origin consistent. Work in a duplicated composition. Use ES3-compatible JSX where required and group edits for undo. Existing bridge/MCP availability must be inspected, not assumed from a previous session.

Use several ground-plane samples along each approach, including subtle S-bends. Prefer lane-center references between the curb and lane divider; do not mistake the curb/sidewalk or dashed divider for the lane center. A 3-point start/bend/goal polyline is often insufficient. Project world samples through the animated camera and use restrained Bezier tangents. Prevent tangent overshoot at bends and the entrance. Use consistent physical/world positioning rather than a screen-space line that drifts during the camera move.

Optional AE ground-plane technique: on a verified horizontal 3D reference layer, test `L.toWorld(L.fromCompToSurface([x,y], referenceTime), referenceTime)` to convert a chosen reference-frame pixel to a world sample. Round-trip project it and verify alignment before applying all points. Camera and ground plane must match the footage. Turn paths can use separate control points rather than smoothing indiscriminately through every vertex.

Preview the start, 25%, 50%, 75%, end, all turn-in moments and any region reported by the user. Check full-size crops for lane alignment. Use final displayed mobile scale for text/glow checks. Preserve existing approved content when revising a path.

## Rendering failure diagnosis

Compare the source and export at identical timestamps. If corruption exists in the source, obtain a fresh source render. If FFmpeg decodes the source cleanly but the compositor produces mosaic blocks, isolate the compositor, decoder/cache or GPU path; do not assert a specific cause without evidence.

A tested fallback pattern is to render only transparent route/label graphics from AE as RGBA PNGs and composite them over the clean source using FFmpeg software decode and libx264. Disable the footage layer only in the duplicated overlay composition. Preserve provider credits. This fallback is conditional, not required for every project.

Some AE `saveFrameToPng` workflows return before all files are fully written. Verify the expected frame count, contiguous numbering, nonzero readable files and last-frame completion before encoding. A method return is not disk completion. Avoid blindly rerunning a timed-out mutation; inspect job status first. An undo-group mismatch dialog can block later scripts; diagnose UI state before another render.

Example composition (adjust filenames, fps and duration to the actual render):
```sh
ffmpeg -i source.mp4 -framerate 30 -i overlay-%04d.png -filter_complex "[0:v][1:v]overlay=0:0:format=auto:shortest=1,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 21 -preset medium -movflags +faststart -an composed.mp4
```

## Motion, cuts and measurements

Keep a full-length approved master. A slower playback rate alone duplicates frames and can make judder more noticeable. Optical-flow interpolation can smooth a slow-down but can also warp route lines and text; inspect it around turns and crossfades. Do not equate a 30 fps metadata value with genuinely smooth motion.

Compute crops from the source height. Removing the bottom quarter means retaining 75% of the original height, not trimming a small band. Round to even dimensions for yuv420p. Trimming two seconds means source duration minus two; do not accidentally shorten the already trimmed version again. Recheck framing/credits and preserve previous versions. Size savings depend on content and codec and are not proportional guarantees.

Check frame count, actual duration, dimensions, codec and bytes with FFprobe. Sample every frame in a reported defect interval, not only integer seconds. Temporal difference spikes can help find corruption but are not proof of visual correctness. A clean contact sheet cannot establish smooth playback on a phone.
