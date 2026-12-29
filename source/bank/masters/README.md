# Masters Series

Recorded lectures by leading experts. Each lecture has a video, the full transcript, the slides, and 5 quick MCQs for every subtopic. The section appears on the Home screen (🎓 Masters Series) and under More.

Every `.txt` file in this folder is read by `source/tools/build.py`, so a push to `main` rebuilds the site as usual. One file per topic or per lecture works well. `00_sample.txt` is a placeholder lecture that shows the layout; delete it once real lectures are in.

## File format

```
# Lines starting with # are comments.

@M topic-id | Topic title | One-line description of the topic

@X expert-id | Full name | Role and institution
B: Short biography (optional)
P: Photo URL or a file in this site, e.g. img/experts/name.jpg (optional)

@L lecture-id | Lecture title | expert-id (several: id1, id2) | 45 min | 2026
D: What the lecture covers
V: video (see "Video" below; leave empty until the video is ready)
S: slides (see "Slides" below; leave empty until ready)
TR: [00:00] First transcript paragraph. A time in square brackets lets the reader tap it to jump the video there.
TR: [03:15] Next paragraph. Times are mm:ss or h:mm:ss, and are optional.

@U subtopic-id | Subtopic title | 12:30   (time where the subtopic starts in the video, optional)
R: Quick review shown after a wrong answer and in Study mode
N: Optional key note (as many as you like)
Q: Question stem
* Correct option
- Distractor
- Distractor
- Distractor
- Distractor
E: Why the correct option is right
W: Why distractor 1 is wrong   (optional; give all 4 or none, in distractor order)
```

- Ids use letters, digits, `-` and `_` only, and must be unique across the whole bank.
- Experts (`@X`) can be defined in any file in this folder and used by any lecture.
- Each `@U` subtopic should have 5 MCQs; the build prints a note if it doesn't. The questions use the normal PassOnc quiz, with "Why it's wrong" lines, quick review and progress.
- Add a line with just `SAMPLE` under a `@L` line to show the "sample lecture" banner.

## Video (`V:`)

The player takes any of these, so the host can change later by editing one line:

| `V:` value | Plays as |
|---|---|
| `https://www.youtube.com/watch?v=ID`, `https://youtu.be/ID` or `youtube:ID` | YouTube embed (privacy-enhanced). Unlisted videos work. |
| `https://vimeo.com/123456789`, or `vimeo:123456789/hash` for an unlisted video | Vimeo embed |
| `https://…/playlist.m3u8` | HLS stream in the built-in player (Bunny Stream, Cloudflare Stream, Mux, etc.) |
| `https://…/video.mp4` or a file in this site | Built-in player |
| Any other `https://` embed URL, e.g. `https://iframe.mediadelivery.net/embed/…` | That host's own player |

Transcript and subtopic times jump the video for YouTube, Vimeo, HLS and MP4. A generic embed URL plays but can't jump, so its times show without a link.

Don't put large video files in this repository: GitHub warns above 50 MB and refuses files over 100 MB.

## Slides (`S:`)

| `S:` value | Shows as |
|---|---|
| A Google Slides link | Slides inside the page |
| A public `.pptx` URL (or a `.pptx` in this site) | Slides inside the page through Microsoft's free Office viewer, plus a download button |
| A `.pdf` URL or a PDF in this site, e.g. `masters/slides/nb.pdf` | Inline on wide screens; an "Open slides (PDF)" button everywhere (phones open PDFs in their own viewer) |
| Any other `https://` embed URL | Inside the page |

A PDF export of the PowerPoint is the lightest and most reliable choice on phones. To keep slides in this repository, put them in a top-level `masters/slides/` folder and use `S: masters/slides/file.pdf`.
