
#!/bin/bash

LOG="outputs/logs/activity.log"

mkdir -p outputs/logs

if [ ! -f "$LOG" ]; then
    echo "No activity log found. Creating one..."
    touch "$LOG"
fi

echo "========== OSim LOG SUMMARY =========="

echo "Total log entries:"
wc -l < "$LOG"

echo ""
echo "Errors:"
grep -i "ERROR" "$LOG" || echo "No errors found"

echo ""
echo "Warnings:"
grep -i "WARNING" "$LOG" || echo "No warnings found"

echo ""
echo "Recent activities:"
tail -n 10 "$LOG"

echo "======================================="
