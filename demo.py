import subprocess
import time
import sys
import os

def run_project():
    print("🚀 Starting Day 18: Context Memory Prioritization Engine...")
    
    # Check if frontend is built
    if not os.path.exists("frontend/dist/index.html"):
        print("⚠️ Frontend not built. Building now...")
        subprocess.run(["npm", "run", "build"], cwd="frontend")

    # Start FastAPI Backend
    print("📡 Starting Backend API on http://localhost:8000")
    backend = subprocess.Popen([sys.executable, "main.py"])

    try:
        # Start Vite Dev Server for live visualization if build failed
        if not os.path.exists("frontend/dist/index.html"):
            print("📺 Starting Frontend Dev Server on http://localhost:5173")
            frontend = subprocess.Popen(["npm", "run", "dev"], cwd="frontend")
        else:
            print("✅ Serving Production Build at http://localhost:8000")
            frontend = None

        while True:
            time.sleep(1)
            if backend.poll() is not None:
                print("❌ Backend crashed.")
                break
            if frontend and frontend.poll() is not None:
                print("❌ Frontend crashed.")
                break

    except KeyboardInterrupt:
        print("\nStopping project...")
        backend.terminate()
        if frontend:
            frontend.terminate()

if __name__ == "__main__":
    run_project()
