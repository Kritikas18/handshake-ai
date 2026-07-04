
set -e


pytest /tests/test_outputs.py \
  --ctrf=/app/ctrf.json \
  -rA

if [ $? -eq 0 ]; then
  echo 1 > /app/reward.txt
else
  echo 0 > /app/reward.txt
fi