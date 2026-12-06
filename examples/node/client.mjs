/**
 * Minimal Node.js (v18+) client for the RhinoTenders Read-Only Data API.
 */

const token = process.env.RHINO_API_TOKEN
const baseUrl = (
  process.env.RHINO_API_BASE_URL || 'https://api.rhinotenders.com/api/v1/sandbox'
).replace(/\/$/, '')

if (!token) {
  console.error('Set RHINO_API_TOKEN in your environment first.')
  process.exit(1)
}

async function rhinoGet(path, params = {}) {
  const qs = new URLSearchParams(params).toString()
  const url = `${baseUrl}${path}${qs ? `?${qs}` : ''}`
  const res = await fetch(url, {
    headers: {
      Authorization: `Bearer ${token}`,
      Accept: 'application/json',
    },
  })
  const payload = await res.json()
  if (!res.ok) {
    throw new Error(`HTTP ${res.status}: ${JSON.stringify(payload)}`)
  }
  return payload
}

const status = await rhinoGet('/status')
console.log('Status:', JSON.stringify(status, null, 2))

const tenders = await rhinoGet('/tenders', {
  tender_type: 'International',
  per_page: '5',
})
console.log('Tenders sample:', JSON.stringify(tenders, null, 2).slice(0, 1000))
