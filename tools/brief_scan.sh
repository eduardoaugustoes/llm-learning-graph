#!/bin/sh
# Scan research briefs and configs for slots that ask an agent for its deliberation (docs/workflows/README.md, "The safety rule").
# Prints every hit with file:line; exit 1 if any. Reword each hit into a request for a decision, evidence or a consequence.
grep -nEi "why|reason|rationale|thinking|explain your|justify" "$@" && exit 1 || exit 0
