$body = @{
    email = 'ameeshsharma28@gmail.com'
    password = '123456'
} | ConvertTo-Json

Write-Host "Testing login endpoint..."
Write-Host "Body: $body"

try {
    $response = Invoke-RestMethod -Uri 'http://localhost:8001/api/auth/login' -Method POST -ContentType 'application/json' -Body $body
    Write-Host "✓ SUCCESS!"
    Write-Host "Response:"
    $response | ConvertTo-Json -Depth 10
} catch {
    Write-Host "✗ FAILED!"
    Write-Host "Status: $($_.Exception.Response.StatusCode.value__)"
    $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
    $errorBody = $reader.ReadToEnd()
    Write-Host "Error: $errorBody"
}
