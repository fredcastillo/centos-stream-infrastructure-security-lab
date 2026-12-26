#Requires -RunAsAdministrator
param(
  [Parameter(Mandatory = $true)][string]$DnsName,
  [Parameter(Mandatory = $true)][System.Net.IPAddress]$ControllerIP
)
$ErrorActionPreference = 'Stop'
if ($ControllerIP.Equals([System.Net.IPAddress]::Any) -or $ControllerIP.Equals([System.Net.IPAddress]::IPv6Any)) {
  throw 'Especifica la IP concreta del controlador.'
}
Set-Service WinRM -StartupType Automatic
Start-Service WinRM
$existing = Get-ChildItem WSMan:\localhost\Listener | Where-Object { $_.Keys -contains 'Transport=HTTPS' }
if ($existing) { throw 'Ya existe un listener HTTPS. Revisa su configuración antes de modificarla.' }
$cert = New-SelfSignedCertificate -DnsName $DnsName -CertStoreLocation 'Cert:\LocalMachine\My' -Type SSLServerAuthentication
New-Item -Path WSMan:\localhost\Listener -Address '*' -Transport HTTPS -CertificateThumbprint $cert.Thumbprint -Force
New-NetFirewallRule -DisplayName 'OS3 Lab WinRM HTTPS' -Direction Inbound -Protocol TCP -LocalPort 5986 -RemoteAddress $ControllerIP.IPAddressToString -Action Allow -Profile Any
$out = Join-Path (Get-Location).Path 'winrm-public.cer'
Export-Certificate -Cert $cert -FilePath $out | Out-Null
Write-Host "Certificado público: $out"
Write-Host "Huella: $($cert.Thumbprint)"
winrm enumerate winrm/config/listener
