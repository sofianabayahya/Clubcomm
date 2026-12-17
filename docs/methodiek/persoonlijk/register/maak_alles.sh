#!/bin/sh
# Spoor 1 — bouwt het methodiekregister opnieuw op, in de juiste volgorde (latere stappen vullen eerdere aan).
set -e
cd "$(dirname "$0")"
python3 aanvulling_1_3.py
python3 families.py
python3 module_derde_man.py
python3 themales_derde_man.py
python3 filmkaarten.py
cd ../handboek && python3 bouw.py && python3 module.py && python3 themales.py && python3 lesspeler.py && python3 magneten.py ../register/videolessen/fk001-magneten.json
