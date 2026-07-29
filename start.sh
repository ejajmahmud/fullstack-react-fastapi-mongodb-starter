killport 5000
killport 5173

run-frontend() {
    cd frontend && bun run dev
}

run-backend() {
    cd backend && uv run app.py
}

run-frontend &
run-backend &
