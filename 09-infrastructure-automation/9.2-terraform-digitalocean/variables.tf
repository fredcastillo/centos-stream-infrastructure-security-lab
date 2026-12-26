variable "droplet_name" {
  type    = string
  default = "os3vm"
}

variable "image" {
  type    = string
  default = "ubuntu-22-04-x64"
}

variable "region" {
  type    = string
  default = "nyc1"
}

variable "size" {
  type    = string
  default = "s-1vcpu-1gb"
}

variable "ssh_key_name" {
  type    = string
  default = "os3-terraform-key"
}

variable "ssh_public_key_path" {
  type    = string
  default = "~/.ssh/os3_terraform.pub"
}

variable "admin_cidr" {
  type        = string
  description = "CIDR público autorizado para SSH, por ejemplo, la IP administrativa con /32."
  validation {
    condition     = can(cidrhost(var.admin_cidr, 0)) && !contains(["0.0.0.0/0", "::/0"], var.admin_cidr)
    error_message = "Indica una red administrativa CIDR restringida."
  }
}
