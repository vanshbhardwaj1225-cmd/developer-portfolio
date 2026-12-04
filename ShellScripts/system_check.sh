#!/usr/bin/env bash

echo "=== Developer Environment Health Check ==="
echo "User       : $(whoami)"
echo "Hostname   : $(hostname)"
echo "Date & Time: $(date)"
echo "Current Dir: $(pwd)"
echo "--- Disk Usage ---"
df -h .
