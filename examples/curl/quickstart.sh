#!/usr/bin/env bash
set -euo pipefail

: "${RHINO_API_TOKEN:?Set RHINO_API_TOKEN before running this script}"
BASE_URL="${RHINO_API_BASE_URL:-https://api.rhinotenders.com/api/v1/sandbox}"

echo "=== 1. Checking API status & quota ==="
curl -sS -H "Authorization: Bearer ${RHINO_API_TOKEN}" \
  "${BASE_URL}/status" | head -c 600
echo ""

echo "=== 2. Listing latest international tenders ==="
curl -sS -H "Authorization: Bearer ${RHINO_API_TOKEN}" \
  "${BASE_URL}/tenders?tender_type=International&per_page=5" | head -c 800
echo ""
