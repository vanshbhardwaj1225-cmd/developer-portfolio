#!/usr/bin/env bash

TARGET_DIR="${1:-.}"
echo "Auditing directory: $TARGET_DIR"
echo "Total files : $(find "$TARGET_DIR" -type f | wc -l)"
echo "Total dirs  : $(find "$TARGET_DIR" -type d | wc -l)"
echo "Recent files:"
ls -lt "$TARGET_DIR" | head -n 8
