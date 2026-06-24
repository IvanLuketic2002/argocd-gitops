from fastapi import FastAPI
import os
import socket

app = FastAPI(title="ArgoCD GitOps App")

@app.get("/")
def root():
    return {
        "message": "Deployed via ArgoCD GitOps!",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "hostname": socket.gethostname()
    }

@app.get("/health")
def health():
    return {"status": "ok"}
