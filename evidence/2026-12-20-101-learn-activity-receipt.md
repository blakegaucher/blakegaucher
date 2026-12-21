# 101 Learn — public activity receipt

**Author:** Blake Gaucher / Ancient Immortal Art  
**Record date:** December 20, 2026 (Toronto)  
**Scope:** Public method description and an independently reproducible timing example. AI assisted with drafting and checking this record.

## Claim and scope

Blake Gaucher is developing **101 Learn**, a workflow for sampling a source, recording what was inspected and what was missed, and revisiting the evidence before drawing a conclusion. This description is free to read. It does not release private research materials.

**Time Dilation Code Sequencing Analysis** is the name of a proposed 101 Learn study. The study keeps the source fixed and varies playback speed, the displayed time label, or the language used to describe a cue, one at a time. Here, “time dilation” refers to playback or perceived timing, not a change in physical time. Whether viewers recognize or interpret a cue differently remains an open question.

## What was checked for this record

The five assertions below were run on a synthetic arithmetic example. No video, people, or external data were involved. Under constant uninterrupted playback from the same zero, an event 61 seconds into the source reaches the playback position at 48.8 seconds of elapsed wall time at 1.25×. That does not change its source timestamp. The example does not measure actual device or player latency.

```javascript
function sourceTimeLabel(text) {
  if (!/^[0-9]+:[0-5][0-9]$/.test(text)) return null;
  const [m, s] = text.split(":").map(Number);
  return 60 * m + s;
}
const source = sourceTimeLabel("1:01");
const checks = [
  source === 61,
  Math.abs(source / 1.25 - 48.8) < 1e-9,
  Math.abs(source / 0.75 - 244 / 3) < 1e-9,
  sourceTimeLabel("4:04") === 244,
  sourceTimeLabel("404") === null
];
if (!checks.every(Boolean)) throw new Error("Timing check failed");
console.log(`${checks.filter(Boolean).length}/${checks.length} checks passed`);
```

## What remains open

Cue recognition, cross-language agreement, and the frequency of any association at a selected time have not been established by this check. A future comparison should fix the source and event definition, use matched control windows, conceal which window is the target, and report misses as well as hits.

This document is a dated attribution and activity record. Its public revision identifies the text available at that revision. It is not proof of scientific priority, patent status, a validated perceptual effect, or an independent attestation of unpublished work. See [AI Activity Receipt](https://github.com/blakegaucher/ai-activity-receipt) for the separate provenance project.
