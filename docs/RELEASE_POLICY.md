# Release and review policy
Keep stable releases and rejected experiments separately; retain prior preview routes and source revisions. Use Git commits (and tags when supported) to record releases, branches for risky experiments, no destructive history rewrites. Each version manifest records character ID, source asset hashes, code commit, tool versions, clips, visual test evidence, known defects, approval status, next actions. Do not mark a version approved without owner approval. Review on a browser-accessible site, no download for routine review. The hosted dashboard should list version, date, status, changes, preview and recovery commit. Main hosts the historical Pages dashboard. For branch-only work, link the committed export and verify the destination before announcing availability. Use the [speaking-gesture checks](LESSONS_LEARNED.md) for dialogue clips.

## Milestone record

| Where to write | What the next producer needs |
| --- | --- |
| Study README | Version, intent, exact export names, source artwork and voice take, settings, timing, build command, and where to find the editable files. |
| Study README and test evidence | What was inspected, problem time or frame, correction and retest, playback environment, results, and any untested conditions. |
| Project state and changelog | Director’s decision, date, exact deliverables covered, and remaining work. State GitHub publication separately and link the verified commit when available. |
| Studio lessons | The observation that changed the method, what worked, the scope of approval, and the reference clip or evidence. |
| Start Here and roadmap | Move approved work out of the queue. Identify the next agreed step and any open decision. |

Use one detailed evidence record and link to it from the other files. If a field is pending, say what remains to be verified.
