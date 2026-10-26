# Krishi Sarthi — Smart Farming Dashboard

A bilingual Hindi/English farming-interface prototype built with React, TypeScript, Vite, and Tailwind CSS.

[Developer profile](https://github.com/Vishwaranjan0001)

## Interface areas

- Farm dashboard, weather summaries, and crop health.
- Task lists and progress tracking.
- Market-price views and government-scheme information.
- Agricultural contacts and advisory screens.
- Hindi/English content and demo account flows.

## Stack

React 18 · TypeScript · Vite · Tailwind CSS · Lucide icons.

## Repository status

The current snapshot stores component files at the repository root. Imports in `App.tsx` expect `hooks`, `components`, and `types` module paths, so the source layout needs consolidation before a clean build can be claimed.

Weather, price, and advisory interfaces should be treated as prototype/demo content unless backed by an explicitly configured service. No live AI or market-data service is established by the package manifest.

## Intended local workflow

After restoring the expected source layout:

```bash
npm install
npm run dev
npm run build
```

The available package scripts also include `npm run lint` and `npm run preview`.

## Source guide

`App.tsx` selects pages; `Dashboard.tsx`, `Weather.tsx`, `Crops.tsx`, `Tasks.tsx`, `Market.tsx`, `Schemes.tsx`, `Contacts.tsx`, and `AIAdvice.tsx` contain the corresponding interfaces. The `index*.ts` files contain types, data, and helper modules that need organization into their intended paths.
