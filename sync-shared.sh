#!/bin/sh
# Copies the shared files into each skill, so every skill works on its own.
set -e
cd "$(dirname "$0")"
for skill in skills/*/; do
  [ "$skill" = skills/business-setup/ ] && continue  # it needs no shared files
  mkdir -p "${skill}references" "${skill}scripts"
  cp shared/meta-facts.md "${skill}references/"
  cp shared/meta_math.py "${skill}scripts/"
done
cp shared/form-tools.md skills/meta-conversion-tracking/references/
for name in meta-conversion-tracking meta-naming; do
  cp shared/campaign-id.md "skills/$name/references/"
done
