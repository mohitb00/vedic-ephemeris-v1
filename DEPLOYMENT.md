# Deployment checklist

## GitHub
1. Keep the repository root structure intact (`apps/web`, `apps/api`, root package files).
2. Do not commit `.next`, `node_modules`, `.venv`, `__pycache__`, `.pyc`, or `.pytest_cache`.
3. Commit and push the full source tree to `main`.

## Vercel — frontend
- Repository: `mohitb00/vedic-ephemeris`
- Root Directory: `apps/web`
- Framework: Next.js
- Build Command: `npm run build` (or framework default)
- Output Directory: Automatic; do not override with `public` or `.next`
- Environment variable: `NEXT_PUBLIC_API_URL=https://YOUR-API-SERVICE-DOMAIN`

## Render — backend
- New Web Service, connected to the same GitHub repository
- Root Directory: `apps/api`
- Runtime: Docker
- Dockerfile Path: `./Dockerfile`
- Health Check Path: `/health`
- Environment variable: `CORS_ORIGINS=https://YOUR-VERCEL-DOMAIN`

After changing `NEXT_PUBLIC_API_URL`, redeploy the frontend. Check `https://YOUR-API-SERVICE-DOMAIN/health` before testing live calculations.

## Test sequence
1. Load the Vercel URL. The dashboard must render even if the API is offline and show a Preview Data indicator.
2. Check the backend `/health` endpoint.
3. Set the Vercel API environment variable and redeploy.
4. Refresh the sky; status should change to Live API only when both positions and Panchanga requests succeed.
5. Compare selected dates and locations against independent ephemeris/Panchanga references before trusting results.
