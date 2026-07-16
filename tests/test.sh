#!/bin/bash
mkdir -p /logs/verifier

if pytest "$(dirname "$0")/test_outputs.py" --ctrf /logs/verifier/ctrf.json; then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi
