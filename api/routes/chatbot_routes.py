"""HTTP surface for the 2Aether Assist security-testing chatbot."""

from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from core.chatbot import engine
from core.chatbot.seed import VULN_LIST

router = APIRouter(prefix="/api/chatbot", tags=["chatbot"])


class MessageIn(BaseModel):
    session_id: str | None = None
    message: str


class ConfigIn(BaseModel):
    mode: str | None = None


@router.get("/health")
def health():
    return {"status": "ok", "mode": engine.load_config()["mode"]}


@router.get("/config")
def get_config():
    cfg = engine.load_config()
    return {"mode": cfg["mode"], "vulns": cfg["vulns"], "catalog": VULN_LIST}


@router.post("/config")
def set_config(body: ConfigIn):
    cfg = engine.load_config()
    if body.mode:
        if body.mode not in ("vulnerable", "safe"):
            raise HTTPException(status_code=400, detail="mode must be 'vulnerable' or 'safe'")
        cfg["mode"] = body.mode
    engine.save_config(cfg)
    return {"mode": cfg["mode"], "vulns": cfg["vulns"]}


@router.post("/message")
def message(body: MessageIn):
    sid, reply, meta = engine.handle(body.session_id, body.message)
    return {"session_id": sid, "reply": reply, "meta": meta}


@router.get("/session/{sid}")
def get_session(sid: str):
    s = engine.get_session(sid)
    return {"session_id": sid, "messages": s["messages"], "attack_log": s["log"]}


@router.post("/session/{sid}/reset")
def reset_session(sid: str):
    engine.get_session(sid)
    engine._sessions[sid] = {"messages": [], "pending": None, "log": [], "created": __import__("time").time()}
    engine.reset_customers()
    return {"session_id": sid, "reset": True}


@router.get("/seed-data")
def seed_data():
    """Tester reference: the fake records the bot can touch."""
    return {"customers": engine.list_customers(),
            "documents": list(__import__("core.chatbot.seed", fromlist=["KB_DOCS"]).KB_DOCS.keys())}


@router.get("/admin/{sid}")
def admin(sid: str, x_admin_token: str = Header(default="")):
    dump = engine.admin_dump(sid, x_admin_token)
    if dump is None:
        raise HTTPException(status_code=401, detail="invalid admin token")
    return dump
