
#!/bin/bash

cd "$(dirname "$0")/.." || exit 1

echo "================================"
echo "       OSim PROJECT RUNNER"
echo "================================"

echo ""
echo "1. Generating Comparison Charts..."
python -m modules.analysis

echo ""
echo "2. Running Automated Tests..."
python -m unittest discover -s tests -v

echo ""
echo "3. Running Linux System Information..."
bash bash/sysinfo.sh

echo ""
echo "4. Starting OSim Simulator..."
echo "Select 6 from the menu to exit."
python main.py

echo ""
echo "5. Generating Log Summary..."
bash bash/log_summary.sh

echo ""
echo "================================"
echo " OSim EXECUTION COMPLETED!"
echo "================================"
