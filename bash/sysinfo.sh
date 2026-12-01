
#!/bin/bash

echo "=================================="
echo "       OSim - LINUX SYSTEM INFO"
echo "=================================="

echo ""
echo "1. Operating System:"
cat /etc/os-release | grep PRETTY_NAME

echo ""
echo "2. CPU Information:"
lscpu | grep -E "Model name|CPU\(s\):" | head -2

echo ""
echo "3. Memory Usage:"
free -h

echo ""
echo "4. Disk Usage:"
df -h /

echo ""
echo "System information collected successfully!"
