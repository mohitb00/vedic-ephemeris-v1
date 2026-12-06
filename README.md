# Vedic Ephemeris — Version 1 Test Build

A responsive astronomy and Jyotish research workspace built with Next.js and a FastAPI calculation service.

## Included visual workspaces

- Observatory overview and planetary detail panel
- Interactive schematic Rashi Chakra / Cosmos Explorer
- Searchable planetary ephemeris table and CSV export
- Birth-chart input and North/South Indian chart layout previews
- Sixteen Shodashavarga research workspaces (D1–D60)
- Panchanga dashboard
- Vimshottari sequence explorer
- Transit snapshot
- Strengths, dignity and Yoga research workspace
- Muhurta planner interface
- Learning Lab course catalogue
- Observer and calculation settings
- Responsive desktop, tablet and mobile navigation

## Data status — read before testing

The frontend starts in **Preview Data** mode with illustrative sample positions if the API cannot be reached. It changes to **Live API** only after the astronomy positions and Panchanga endpoints both return successfully. Do not use preview values for astrological interpretation or professional decisions.

The current backend uses Swiss Ephemeris for planetary positions, lunar nodes, basic chart/house calculation, basic Panchanga limb values and a Vimshottari API. Some UI workspaces are deliberately marked as research/preview scaffolds. Full validated Shodashavarga mapping, Shadbala, yoga/dosha rules, sunrise-based regional Panchanga, event Muhurta scoring, transit event search, saved user charts and lesson content are not yet implemented as calculation/content engines.

## Repository layout

```text
vedic-ephemeris/
  apps/
    web/       Next.js frontend
    api/       FastAPI + Swiss Ephemeris backend
  package.json
  render.yaml
  vercel.json
```

## Local development

Requirements: Node.js 20+, Python 3.11+.

Frontend:

```bash
cd apps/web
npm install
npm run dev
```

Backend:

```bash
cd apps/api
python -m venv .venv
# activate the virtual environment
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Create `apps/web/.env.local` from `.env.example` and set:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Vercel deployment

Import the GitHub repository in Vercel. Set **Root Directory** to `apps/web`, Framework Preset to Next.js, and leave Output Directory on Automatic (no override). Add `NEXT_PUBLIC_API_URL` with the deployed API base URL, then deploy.

## API deployment

Deploy `apps/api` as a Docker web service. Use `apps/api` as the service root and `./Dockerfile` as the Dockerfile path. Configure `CORS_ORIGINS` to the exact Vercel production domain. Health check: `/health`.

## Calculation caution

This is a software test build, not a certified Panchanga or Jyotish authority. Validate timezone conversion, birth-place coordinates, ayanamsa conventions, house systems, divisional chart formulas, dasha balance, sunrise-based day assignment and all interpretation rules against trusted references before production use.
