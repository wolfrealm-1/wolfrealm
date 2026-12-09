#!/usr/bin/env python3
"""Deploy manual do site estático direto na API do Netlify.

Usado como saída de emergência quando o deploy automático do Git é pulado
(ex.: créditos da conta esgotados). Não passa pelo build do Netlify: envia os
arquivos de disco por digest SHA-1.

Quando a conta está sem créditos, o Netlify recusa deploys de produção
("Account credit usage exceeded"), mas aceita um deploy de rascunho:

    NETLIFY_AUTH_TOKEN=... python3 tools/netlify_manual_deploy.py --draft

O rascunho fica pronto e é publicado em produção com um restore:

    curl -X POST -H "Authorization: Bearer $NETLIFY_AUTH_TOKEN" \
      https://api.netlify.com/api/v1/sites/558e2e6f-ab6f-4997-8e27-984710ed9886/deploys/<id>/restore

Sem --draft o script tenta publicar direto (só funciona com créditos na conta).

O netlify.toml é copiado para a raiz do publish para que headers, cache e o
redirect /livro continuem valendo no deploy manual.
"""
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time
import urllib.parse
import urllib.request

SITE_ID = "558e2e6f-ab6f-4997-8e27-984710ed9886"
API = "https://api.netlify.com/api/v1"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_DIR = os.path.join(ROOT, "site")
TOML = os.path.join(ROOT, "netlify.toml")


def token():
    t = os.environ.get("NETLIFY_AUTH_TOKEN")
    if not t:
        sys.exit("defina NETLIFY_AUTH_TOKEN")
    return t


def req(path, data=None, method=None, content_type="application/json", raw=False):
    url = path if path.startswith("http") else API + path
    body = None
    if data is not None:
        body = data if raw else json.dumps(data).encode()
        if raw and isinstance(data, str):
            body = data.encode()
    r = urllib.request.Request(url, data=body, method=method or ("POST" if body is not None else "GET"))
    r.add_header("Authorization", "Bearer " + token())
    r.add_header("Content-Type", content_type)
    with urllib.request.urlopen(r, timeout=120) as resp:
        payload = resp.read()
    return json.loads(payload) if payload else {}


def main():
    draft = "--draft" in sys.argv
    tmp = tempfile.mkdtemp(prefix="nf-publish-")
    publish = os.path.join(tmp, "site")
    shutil.copytree(SITE_DIR, publish)
    shutil.copy2(TOML, os.path.join(publish, "netlify.toml"))

    digests, by_sha = {}, {}
    for base, _dirs, files in os.walk(publish):
        for name in files:
            full = os.path.join(base, name)
            rel = "/" + os.path.relpath(full, publish).replace(os.sep, "/")
            with open(full, "rb") as fh:
                sha = hashlib.sha1(fh.read()).hexdigest()
            digests[rel] = sha
            by_sha[sha] = full

    print(f"arquivos: {len(digests)}")
    deploy = req(f"/sites/{SITE_ID}/deploys", {"files": digests, "draft": draft})
    deploy_id = deploy["id"]
    required = deploy.get("required") or []
    print(f"deploy {deploy_id} criado, enviando {len(required)} arquivo(s)")

    for i, sha in enumerate(required, 1):
        full = by_sha[sha]
        rel = os.path.relpath(full, publish).replace(os.sep, "/")
        with open(full, "rb") as fh:
            data = fh.read()
        for attempt in range(1, 6):
            r = urllib.request.Request(
                f"{API}/deploys/{deploy_id}/files/{urllib.parse.quote(rel)}",
                data=data,
                method="PUT",
            )
            r.add_header("Authorization", "Bearer " + token())
            r.add_header("Content-Type", "application/octet-stream")
            try:
                with urllib.request.urlopen(r, timeout=180):
                    pass
                break
            except (urllib.error.URLError, OSError) as err:
                if attempt == 5:
                    raise
                print(f"  falhou {rel} ({err}); tentativa {attempt + 1}")
                time.sleep(3 * attempt)
        if i % 50 == 0 or i == len(required):
            print(f"  {i}/{len(required)}")

    for _ in range(60):
        d = req(f"/deploys/{deploy_id}")
        state = d.get("state")
        print("estado:", state, d.get("error_message") or "")
        if state in ("ready", "error"):
            print("ssl_url:", d.get("ssl_url") or d.get("deploy_ssl_url"))
            break
        time.sleep(5)
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
