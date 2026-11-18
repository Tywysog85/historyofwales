#!/bin/bash
for k in "$@"; do grep -A1 "^## $k |" /tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/g81_slatechips.txt | cut -c1-1900; done
