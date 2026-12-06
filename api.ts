const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
export type Settings = { date_time: string; latitude: number; longitude: number; altitude?: number; timezone?: string; ayanamsa: string; zodiac: 'sidereal'|'tropical'; node_type: 'mean'|'true'; house_system: string };
export async function getPositions(settings: Settings) {
  const response = await fetch(`${API_URL}/api/v1/astronomy/positions`, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(settings), cache:'no-store' });
  if (!response.ok) throw new Error(`Calculation API returned ${response.status}`);
  return response.json();
}
export async function getPanchanga(settings: Settings) {
  const response = await fetch(`${API_URL}/api/v1/panchanga/daily`, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(settings), cache:'no-store' });
  if (!response.ok) throw new Error(`Panchanga API returned ${response.status}`);
  return response.json();
}

export async function getChart(settings: Settings) {
  const response = await fetch(`${API_URL}/api/v1/astronomy/chart`, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(settings), cache:'no-store' });
  if (!response.ok) throw new Error(`Chart API returned ${response.status}`);
  return response.json();
}
