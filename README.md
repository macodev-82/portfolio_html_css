# Maahcodev Portfolio

Personal page of **Marcos Alvarez (Maahcodev)**, for two visitors: service businesses in Miami that need a website or a simple system, and teams hiring a web developer.

**Live website:** https://maahcodev.dev/

## What is inside

- The home page (`src/`): FlowPilot, services, how the work goes, about, contact form and a printable résumé
- The page for businesses (`src/Websites.tsx`, opens at `/websites/`) and the example websites: cleaning (`public/demos/limpieza-marea/`), gardening (`public/demos/jardineria-savia/`) and air conditioning (`public/demos/aire-sereno/`)
- Spanish and English, light and dark colors, phone to desktop
- Movement with a pause button; it also respects the device's "reduce motion" setting

All texts live in `src/content.ts`; to show a new project on the home page and on the websites page, add it to `EXAMPLES` there. Colors live at the top of `src/index.css`.

## Technologies

React, TypeScript, Vite, Tailwind CSS, Motion, and Formspree for the contact form.

## Run locally

```bash
npm install
npm run dev
```

To check before publishing:

```bash
npx tsc --noEmit
npm run build
```

## Pictures of the examples

The living room, the kitchen, the barbershop, the yard, the bedroom and the air unit are 3D scenes made for this site (`renders/`), so no stock photos are used. To make them again, from that folder: `pip install bpy numpy`, `python cloth.py` once, then for example `python sala.py clean 1760 990 34 sala.png main`.
