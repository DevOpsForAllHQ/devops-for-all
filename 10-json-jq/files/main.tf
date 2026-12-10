locals {
  web_ips = ["192.0.2.11", "192.0.2.12"]
}

output "web_ips" {
  value = local.web_ips
}

output "region" {
  value = "eu-west"
}
