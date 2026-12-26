output "ip_address" {
  description = "IPv4 del recurso de laboratorio."
  value       = digitalocean_droplet.lab.ipv4_address
}
