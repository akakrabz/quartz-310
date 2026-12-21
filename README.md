# ECE 310 · Digital Signal Processing — course notes (archived)

Study notes for ECE 310 (Digital Signal Processing, UIUC, Fall 2026), published as a [Quartz 5](https://quartz.jzhao.xyz/) site.
The semester is over: the site is **archived** and covers Lectures 1–32 in full. It is no longer updated.

## What is in it

Organised by topic: 71 concept pages (definitions, key equations, worked examples with folded answers, figures, traps),
thin lecture pages that point to them, 18 problem families, homework walkthroughs, interactive demos and drills,
and past exams with folded solutions, a practice midterm and a practice final.

## Layout

| path | contents |
|---|---|
| `content/` | the notes (Markdown with Obsidian wikilinks and callouts; also opens as an Obsidian vault) |
| `content/concepts/` | one page per idea, hub `index.md`, concept map `concept-map.canvas` |
| `content/0-toolkit/`, `content/1-…/` – `content/7-multirate/` | toolkit pages and the seven units, one page per lecture |
| `content/problems/` | problem families (`exam-problem-families.base` is their table) |
| `content/homework/`, `content/exams/`, `content/demos/`, `content/supplements/` | homework walkthroughs, past exams and practice, demo pages, reference supplements |
| `quartz/static/demos/` | the self-contained HTML demos and drills embedded in the demo pages |
| `quartz/styles/custom.scss` | the site's callout types and figure styles |
| `quartz.config.yaml`, `quartz.ts` | site configuration and Explorer ordering |
| `Dockerfile`, `docker-compose.yml` | self-hosting |

## Build

Node ≥ 22, npm ≥ 10.9:

```bash
npm ci
npx quartz build --serve   # http://localhost:8080
```

`npx quartz build` alone writes the static site to `public/`. If the build fails with `Could not resolve "./.quartz/plugins"`, run `npm run install-plugins` first.

## Hosting

See [`HOWTO-ece310.md`](HOWTO-ece310.md) for the web-server rule Quartz needs and the Docker / Portainer stack in `docker-compose.yml`.

## License

Quartz is MIT-licensed (`LICENSE.txt`).
