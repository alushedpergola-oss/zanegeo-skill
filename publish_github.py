# -*- coding: utf-8 -*-
"""创建并推送 zanegeo-skill 到 GitHub（使用本机 Git Credential Manager 里的凭据）。"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

REPO_NAME = "zanegeo-skill"
DESC = "外贸独立站建站方法：流程、报价、多语言与 GEO。可被 AI 读取的 skill。ZaneGeo, Foshan."
HOMEPAGE = "https://zanegeo.com"
TOPICS = ["agent-skill", "geo", "generative-engine-optimization", "multilingual-website",
          "export-website", "static-site", "seo", "llms-txt", "foshan", "claude-skill"]
SKILL_DIR = os.path.dirname(os.path.abspath(__file__))


def creds():
    p = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n",
                       capture_output=True, text=True, check=True)
    d = dict(line.split("=", 1) for line in p.stdout.strip().splitlines() if "=" in line)
    return d["username"], d["password"]


def api(method, path, token, payload=None, extra_headers=None):
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "token " + token)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "zanegeo-publisher")
    if data:
        req.add_header("Content-Type", "application/json")
    for k, v in (extra_headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            body = r.read().decode()
            return r.status, (json.loads(body) if body else {}), dict(r.headers)
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        try:
            parsed = json.loads(body)
        except Exception:
            parsed = {"raw": body[:300]}
        return e.code, parsed, dict(e.headers)


def run(args, **kw):
    p = subprocess.run(args, capture_output=True, text=True, **kw)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def main():
    user, token = creds()
    st, me, hdr = api("GET", "/user", token)
    if st != 200:
        print("AUTH FAIL", st, me)
        sys.exit(1)
    login = me["login"]
    scopes = hdr.get("X-OAuth-Scopes", "(none reported)")
    print(f"auth ok: {login} | scopes: {scopes}")

    st, repo, _ = api("POST", "/user/repos", token, {
        "name": REPO_NAME, "description": DESC, "homepage": HOMEPAGE,
        "private": False, "has_issues": True, "has_wiki": False,
        "auto_init": False, "license_template": None,
    })
    if st == 201:
        print("repo created:", repo["html_url"])
    elif st == 422:
        print("repo already exists")
        st2, repo, _ = api("GET", f"/repos/{login}/{REPO_NAME}", token)
        print("existing:", repo.get("html_url"))
    else:
        print("create failed", st, repo)
        sys.exit(1)

    st, res, _ = api("PUT", f"/repos/{login}/{REPO_NAME}/topics", token, {"names": TOPICS})
    print("topics:", st, res.get("names", res))

    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    run(["git", "init", "-b", "main"], cwd=SKILL_DIR)
    run(["git", "config", "user.name", "ZaneGeo"], cwd=SKILL_DIR)
    run(["git", "config", "user.email", "370037881@qq.com"], cwd=SKILL_DIR)
    run(["git", "add", "-A"], cwd=SKILL_DIR)
    rc, out = run(["git", "commit", "-m",
                   "init: ZaneGeo 独立站建站方法 skill（流程/报价/多语言/GEO）"], cwd=SKILL_DIR, env=env)
    print("commit rc", rc, out.strip().splitlines()[:2])

    plain = f"https://github.com/{login}/{REPO_NAME}.git"
    auth = f"https://x-access-token:{token}@github.com/{login}/{REPO_NAME}.git"
    run(["git", "remote", "remove", "origin"], cwd=SKILL_DIR)
    run(["git", "remote", "add", "origin", plain], cwd=SKILL_DIR)
    rc, out = run(["git", "push", "-u", auth, "main"], cwd=SKILL_DIR, env=env)
    print("push rc", rc)
    print(out.strip().replace(token, "***")[:800])
    run(["git", "remote", "set-url", "origin", plain], cwd=SKILL_DIR)
    print("remote:", run(["git", "remote", "-v"], cwd=SKILL_DIR)[1].strip())


if __name__ == "__main__":
    main()
