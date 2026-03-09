/**
 * API service for communicating with the AI Crop Doctor backend.
 * Only used when device has internet connectivity.
 * All core functionality works offline via mlInference service.
 */

const API_BASE_URL = 'https://api.aicropdoctor.ng/api/v1'; // TODO: Configure per environment

interface SyncRecord {
  localId: string;
  deviceId: string;
  cropType: string;
  diseaseName: string;
  confidenceScore: number;
  latitude?: number;
  longitude?: number;
  diagnosedAt: string;
}

/**
 * Check if device has internet connectivity.
 */
export async function isOnline(): Promise<boolean> {
  try {
    const response = await fetch(`${API_BASE_URL}/../health`, { method: 'GET' });
    return response.ok;
  } catch {
    return false;
  }
}

/**
 * Sync offline diagnosis records to the server.
 * Called automatically when connectivity is restored.
 */
export async function syncOfflineRecords(records: SyncRecord[], deviceId: string) {
  const response = await fetch(`${API_BASE_URL}/sync/upload`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ device_id: deviceId, records }),
  });

  if (!response.ok) {
    throw new Error(`Sync failed: ${response.status}`);
  }

  return response.json();
}

/**
 * Get treatment recommendations from the server.
 * Falls back to local treatment database if offline.
 */
export async function fetchTreatment(cropType: string, diseaseName: string, language: string = 'en') {
  const response = await fetch(
    `${API_BASE_URL}/treatment/${cropType}/${encodeURIComponent(diseaseName)}?language=${language}`,
  );

  if (!response.ok) {
    throw new Error(`Treatment fetch failed: ${response.status}`);
  }

  return response.json();
}

/**
 * Get outbreak map data for a region.
 */
export async function fetchOutbreakMap(state?: string, days: number = 30) {
  const params = new URLSearchParams({ days: String(days) });
  if (state) params.append('state', state);

  const response = await fetch(`${API_BASE_URL}/outbreak/map?${params}`);
  return response.json();
}

/**
 * Check if a model update is available.
 */
export async function checkModelUpdate(deviceId: string) {
  const response = await fetch(`${API_BASE_URL}/sync/status/${deviceId}`);
  return response.json();
}
