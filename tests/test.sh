#!/bin/bash
# pytest and pytest-json-ctrf are baked into the environment image, so
# nothing is installed here. Harbor reads the reward from
# /logs/verifier/reward.txt and the CTRF report from /logs/verifier/ctrf.json.
mkdir -p /logs/verifier

pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
_EXIT_CODE=$?

if [ $_EXIT_CODE -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $_EXIT_CODE