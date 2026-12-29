#!/bin/bash
LAST=$(git log -1 --pretty=%s)
echo "Oxirgi commit: $LAST"
if echo "$LAST" | grep -q "yangi hero"; then
  git revert --no-edit HEAD
  git push origin main
  echo "✅ Hero commit revert qilindi + push bo'ldi"
else
  git checkout -- frontend/index.html 2>/dev/null
  echo "✅ index.html oxirgi commit'dan tiklandi (push bo'lmagan edi)"
fi
