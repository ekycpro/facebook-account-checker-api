<?php
$key = getenv('EKYCPRO_API_KEY');
if (!$key) {
    throw new Exception('Set EKYCPRO_API_KEY');
}
$body = json_encode(['service_type' => 'facebook', 'identifier' => '+14155550100'], JSON_THROW_ON_ERROR);
$curl = curl_init('https://api.ekycpro.com/v1/check');
curl_setopt_array($curl, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_HTTPHEADER => ['X-API-Key: '.$key, 'Content-Type: application/json'],
    CURLOPT_POSTFIELDS => $body,
]);
$response = curl_exec($curl);
$status = curl_getinfo($curl, CURLINFO_HTTP_CODE);
if ($response === false || $status >= 300) {
    throw new Exception($response ?: curl_error($curl));
}
echo $response, PHP_EOL;
