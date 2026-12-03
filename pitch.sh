cat << 'EOF' > ~/KitobBor/pitch.sh
#!/bin/bash
cd ~/KitobBor

echo "🚀 FastAPI backend (8000-port) ishga tushmoqda..."
./venv/bin/uvicorn backend.main:app --host 127.0.0.1 --port 8000 &
BACK_PID=$!

echo "🌐 Frontend (5500-port) ishga tushmoqda..."
python3 -m http.server 5500 --directory ~/KitobBor/frontend &
FRONT_PID=$!

echo "✅ Tayyor! Brauzerda oching: http://127.0.0.1:5500"
echo "🛑 Ikkalasini ham to'xtatish uchun Ctrl+C bosing."

trap "kill $BACK_PID $FRONT_PID 2>/dev/null; echo 'Serverlar toxtatildi.'; exit" SIGINT SIGTERM
wait
EOF
chmod +x ~/KitobBor/pitch.sh
