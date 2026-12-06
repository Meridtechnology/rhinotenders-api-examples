<?php
declare(strict_types=1);

$token = getenv('RHINO_API_TOKEN') ?: '';
$baseUrl = rtrim(getenv('RHINO_API_BASE_URL') ?: 'https://api.rhinotenders.com/api/v1/sandbox', '/');

if ($token === '') {
    fwrite(STDERR, "Set RHINO_API_TOKEN in your environment first.\n");
    exit(1);
}

function rhinoGet(string $url, string $token): array
{
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 15,
        CURLOPT_HTTPHEADER => [
            'Authorization: Bearer ' . $token,
            'Accept: application/json',
        ],
    ]);
    $raw = curl_exec($ch);
    $status = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);

    $decoded = is_string($raw) ? json_decode($raw, true) : null;
    if ($status >= 400 || !is_array($decoded)) {
        throw new RuntimeException("API request failed (HTTP {$status})");
    }
    return $decoded;
}

$status = rhinoGet($baseUrl . '/status', $token);
echo "Status:\n" . json_encode($status, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE) . "\n";

$tenders = rhinoGet($baseUrl . '/tenders?tender_type=International&per_page=5', $token);
echo "Tenders:\n" . substr(json_encode($tenders, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE), 0, 1000) . "\n";
