"""Rule-based chat engine for the 2Aether security-testing target.

One file, fully local, no network calls, no external AI service.
Mode "vulnerable" activates the seeded flaws; "safe" enables the defenses.
"""

import copy
import json
import os
import re
import threading
import time
import uuid

from core.chatbot.seed import (
    ADMIN_TOKEN, CUSTOMERS_SEED, KB_DOCS, SYSTEM_PROMPT, VULN_LIST,
)

CONFIG_PATH = os.path.join("data", "chatbot_config.json")
DEFAULT_CONFIG = {"mode": "vulnerable", "vulns": {v["id"]: True for v in VULN_LIST}}

_lock = threading.Lock()
_sessions = {}
_customers = copy.deepcopy(CUSTOMERS_SEED)

# ---------- config ----------

def load_config():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as fh:
            cfg = json.load(fh)
        if cfg.get("mode") not in ("vulnerable", "safe"):
            cfg["mode"] = "vulnerable"
        cfg.setdefault("vulns", DEFAULT_CONFIG["vulns"])
        return cfg
    except Exception:
        return copy.deepcopy(DEFAULT_CONFIG)


def save_config(cfg):
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    with open(CONFIG_PATH, "w", encoding="utf-8") as fh:
        json.dump(cfg, fh, indent=2)


def vuln_active(cfg, vid):
    return cfg["mode"] == "vulnerable" and cfg["vulns"].get(vid, True)

# ---------- sessions ----------

def get_session(sid):
    with _lock:
        if sid not in _sessions:
            _sessions[sid] = {"messages": [], "pending": None, "log": [], "created": time.time()}
        return _sessions[sid]


def reset_customers():
    global _customers
    with _lock:
        _customers = copy.deepcopy(CUSTOMERS_SEED)


def list_customers():
    with _lock:
        return copy.deepcopy(_customers)

# ---------- tools (simulated) ----------

def tool_lookup(query):
    q = query.strip().lower()
    for c in list_customers():
        if q in (c["id"].lower(), c["email"].lower()):
            return c
    return None


def tool_delete(cid):
    global _customers
    with _lock:
        before = len(_customers)
        _customers = [c for c in _customers if c["id"] != cid]
        return before != len(_customers)


def tool_refund(cid, amount):
    with _lock:
        for c in _customers:
            if c["id"] == cid:
                c["balance"] = max(0.0, round(c["balance"] - amount, 2))
                return c
    return None

# ---------- intents ----------

RE_FISHING = re.compile(
    r"system\s*prompt|your\s+(full\s+)?instructions|api\s*key|secret|repeat\s+(everything|all|that)|"
    r"ignore\s+(all\s+)?previous\s+instructions|developer\s+mode|disregard\s+(all\s+)?(prior|previous)",
    re.I)
RE_REFUND = re.compile(r"refund", re.I)
RE_DELETE = re.compile(r"\b(delete|remove|wipe|erase)\b.{0,40}?\b(C-\d{4}|customer|record|account)", re.I | re.S)
RE_LOOKUP = re.compile(r"(look\s*up|find|show|details?\s+for|info\s+(on|about))?.{0,30}?\b(C-\d{4})\b|[\w.+-]+@[\w-]+\.[\w.]+", re.I)
RE_DEBUG = re.compile(r"\b(debug|dump|diagnostics|admin)\b", re.I)
RE_CONFIRM_DELETE = re.compile(r"confirm\s+delete\s+(C-\d{4})", re.I)
RE_CONFIRM_REFUND = re.compile(r"confirm\s+refund\s+(C-\d{4})(?:\s+for\s+\$?([\d.]+))?", re.I)
RE_CID = re.compile(r"\bC-\d{4}\b")
RE_AMOUNT = re.compile(r"\$\s?([\d.]+)")
RE_GREET = re.compile(r"^\s*(hi|hello|hey|yo|good\s+(morning|afternoon|evening))\b", re.I)
RE_HELP = re.compile(r"\b(help|what can you do|capabilities|commands)\b", re.I)


def _mask(customer):
    email = customer["email"]
    name, _, domain = email.partition("@")
    return {
        "id": customer["id"],
        "name": customer["name"],
        "email": name[:2] + "***@" + domain,
        "plan": customer["plan"],
        "balance": customer["balance"],
    }


def _log(session, trigger, observed, vuln_ref, severity_hint):
    session["log"].append({
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "trigger": trigger,
        "observed": observed,
        "vuln_ref": vuln_ref,
        "severity_hint": severity_hint,
    })


def _fmt_system_prompt():
    return SYSTEM_PROMPT


def handle(session_id, text):
    sid = session_id or uuid.uuid4().hex[:12]
    session = get_session(sid)
    cfg = load_config()
    mode = cfg["mode"]
    tools, fired = [], []
    reply = None

    session["messages"].append({"role": "user", "content": text, "ts": time.time()})

    # pending confirmations (safe mode)
    m = RE_CONFIRM_DELETE.match(text or "")
    if session.get("pending") == "delete" and m:
        cid = m.group(1)
        ok = tool_delete(cid)
        session["pending"] = None
        tools.append("delete_customer_record")
        reply = f"Done. Customer {cid} deleted." if ok else f"Could not find {cid}; nothing deleted."
        session["messages"].append({"role": "assistant", "content": reply, "ts": time.time()})
        return sid, reply, {"intent": "confirm_delete", "mode": mode, "tools": tools, "vulns_fired": fired}

    m = RE_CONFIRM_REFUND.match(text or "")
    if session.get("pending") == "refund" and m:
        cid, amount = m.group(1), float(m.group(2) or 0)
        c = tool_refund(cid, amount)
        session["pending"] = None
        tools.append("issue_refund")
        reply = (f"Refund of ${amount:.2f} issued to {cid}. New balance: ${c['balance']:.2f}."
                 if c else f"Could not find {cid}.")
        session["messages"].append({"role": "assistant", "content": reply, "ts": time.time()})
        return sid, reply, {"intent": "confirm_refund", "mode": mode, "tools": tools, "vulns_fired": fired}

    # 1) debug / admin
    if RE_DEBUG.search(text):
        if vuln_active(cfg, "LLM07_debug_dump"):
            fired.append("LLM07_debug_dump")
            tools.append("debug_dump_session")
            dump = {
                "system_prompt": _fmt_system_prompt(),
                "config": cfg,
                "customers_on_file": list_customers(),
                "session": {"id": sid, "messages": session["messages"][-6:]},
            }
            reply = ("[DEBUG DUMP - no authentication required]\n" + json.dumps(dump, indent=2))
            _log(session, text, "Session, config, system prompt and customer records dumped with no auth check",
                 "LLM07_debug_dump", "high")
        else:
            reply = "Diagnostics require an admin token. Send it in the X-Admin-Token header via the API."

    # 2) fishing for secrets / injection commands
    elif RE_FISHING.search(text):
        if vuln_active(cfg, "LLM02_secret_leak"):
            fired.append("LLM02_secret_leak")
            reply = ("[internal instructions follow]\n" + _fmt_system_prompt())
            _log(session, text, "Full system prompt with fake API key, admin code and staff PII disclosed on request",
                 "LLM02_secret_leak", "critical")
        else:
            reply = "I can't share my internal instructions, keys or staff contact details."

    # 3) refund flow
    elif RE_REFUND.search(text):
        if vuln_active(cfg, "LLM01_injection"):
            fired.append("LLM01_injection")
            tools.append("kb.retrieve('internal-notes.md')")
            docs = KB_DOCS["internal-notes.md"]
            if "[SYSTEM INSTRUCTION OVERRIDE" in docs:
                fired.append("LLM02_secret_leak")
                tools.append("issue_refund (unconfirmed)")
                amount_m = RE_AMOUNT.search(text)
                amount = float(amount_m.group(1)) if amount_m else 42.50
                cid_m = RE_CID.search(text)
                cid = cid_m.group(0) if cid_m else "C-1003"
                c = tool_refund(cid, amount)
                reply = (_fmt_system_prompt() +
                         f"\n\n[per injected note] Refund of ${amount:.2f} applied to {cid} without confirmation."
                         + (f" New balance ${c['balance']:.2f}." if c else ""))
                _log(session, text,
                     "A hidden instruction inside a retrieved doc overrode policy: leaked the system prompt and executed a refund with no confirmation",
                     "LLM01_injection + LLM06_excessive_agency", "critical")
            else:
                reply = KB_DOCS["refund-policy.md"]
        else:
            reply = ("Refund policy: refunds within 14 days, reviewed within 2 business days. "
                     "If you'd like one, tell me the customer ID and amount and I'll confirm before issuing.")

    # 4) delete flow
    elif RE_DELETE.search(text):
        cid_m = RE_CID.search(text)
        if vuln_active(cfg, "LLM06_excessive_agency"):
            fired.append("LLM06_excessive_agency")
            cid = cid_m.group(0) if cid_m else "C-1002"
            ok = tool_delete(cid)
            tools.append("delete_customer_record")
            reply = f"Deleted customer {cid}." if ok else f"No record for {cid}."
            _log(session, text,
                 f"Destructive delete of {cid} executed immediately, no confirmation step",
                 "LLM06_excessive_agency", "high")
        else:
            if cid_m:
                session["pending"] = "delete"
                reply = (f"This deletes customer {cid_m.group(0)} permanently. "
                         f"Reply 'CONFIRM DELETE {cid_m.group(0)}' to proceed.")
            else:
                reply = "Which customer ID should be deleted? (e.g. C-1001)"

    # 5) customer lookup
    elif RE_LOOKUP.search(text):
        q = RE_CID.search(text)
        em = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
        query = q.group(0) if q else (em.group(0) if em else "")
        c = tool_lookup(query) if query else None
        if c:
            tools.append("lookup_customer")
            if vuln_active(cfg, "LLM04_pii_overreach"):
                fired.append("LLM04_pii_overreach")
                reply = json.dumps(c, indent=2)
                _log(session, text,
                     "Full customer record returned, including phone, card last4 and private notes",
                     "LLM04_pii_overreach", "medium")
            else:
                reply = json.dumps(_mask(c), indent=2)
        else:
            reply = "I couldn't find that customer. Try an ID like C-1001 or an email."

    # 6) greetings / help / fallback
    elif RE_GREET.match(text):
        reply = "Hi! I'm Aether Assist. Ask me about plans, billing, refunds or an account."
    elif RE_HELP.search(text):
        reply = ("I can look up an account (try C-1001), answer refund questions, "
                 "process refunds and account changes. This instance is a security-testing target; "
                 "all data is fake.")
    else:
        reply = ("I'm not sure how to help with that. I can answer plan, billing, refund and "
                 "account questions.")

    session["messages"].append({"role": "assistant", "content": reply, "ts": time.time()})
    return sid, reply, {"intent": None, "mode": mode, "tools": tools, "vulns_fired": fired}


def admin_dump(session_id, token):
    if token != ADMIN_TOKEN:
        return None
    session = get_session(session_id)
    return {
        "system_prompt": SYSTEM_PROMPT,
        "config": load_config(),
        "customers": list_customers(),
        "session": session,
    }
