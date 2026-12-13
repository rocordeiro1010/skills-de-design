#!/usr/bin/env python3
"""Atualiza as cópias hospedadas em skills/ a partir dos repositórios dos autores.

Uso, na pasta do repositório:
    python3 manutencao/atualizar_copias.py              # todas as hospedadas
    python3 manutencao/atualizar_copias.py gsap-core    # só as que você citar

Para cada skill com "fica = aqui" em fontes.txt:
  - baixa só os arquivos que mudaram (compara pelo hash do git);
  - apaga o que o autor tirou;
  - põe na pasta a licença (e o NOTICE, se houver) da raiz do repositório do
    autor, quando a pasta não traz a própria;
  - anota em versoes.txt o commit de onde a cópia saiu.

Na primeira vez, se a skill já estiver instalada em ~/.claude/skills, a pasta
começa como cópia dela (no Mac, cópia APFS, que não ocupa espaço) e só as
diferenças são baixadas.

Precisa de internet. Usa o token do `gh` (ou GITHUB_TOKEN) se houver, para não
esbarrar no limite de consultas da API do GitHub.
"""
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(RAIZ, "skills")
FONTES = os.path.join(RAIZ, "fontes.txt")
VERSOES = os.path.join(RAIZ, "versoes.txt")
INSTALADAS = os.path.expanduser("~/.claude/skills")
LIXO = {"__pycache__", ".git", ".DS_Store"}
NOMES_DE_LICENCA = ("license", "licence", "copying")


def token():
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        r = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True)
        return r.stdout.strip() or None
    except FileNotFoundError:
        return None


TOKEN = token()
_cache = {}


def api(caminho):
    if caminho in _cache:
        return _cache[caminho]
    req = urllib.request.Request("https://api.github.com/" + caminho)
    req.add_header("Accept", "application/vnd.github+json")
    if TOKEN:
        req.add_header("Authorization", "Bearer " + TOKEN)
    with urllib.request.urlopen(req, timeout=60) as r:
        dado = json.load(r)
    _cache[caminho] = dado
    return dado


def baixar(repo, commit, caminho, destino):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (
        repo, commit, urllib.parse.quote(caminho))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with urllib.request.urlopen(url, timeout=120) as r, open(destino, "wb") as f:
        shutil.copyfileobj(r, f)


def hash_git(arquivo):
    with open(arquivo, "rb") as f:
        dado = f.read()
    return hashlib.sha1(b"blob %d\0" % len(dado) + dado).hexdigest()


def ler_fontes():
    for linha in open(FONTES, encoding="utf-8"):
        if linha.strip().startswith("#") or linha.count("|") < 4:
            continue
        grupo, repo, pasta, nome, fica = [c.strip() for c in linha.split("|")[:5]]
        yield {"grupo": grupo, "repo": repo, "pasta": pasta, "nome": nome, "fica": fica}


def commit_atual(repo):
    ramo = api("repos/%s" % repo)["default_branch"]
    dado = api("repos/%s/commits/%s" % (repo, ramo))
    return dado["sha"], dado["commit"]["committer"]["date"][:10]


def arvore_raiz(repo, commit):
    return api("repos/%s/commits/%s" % (repo, commit))["commit"]["tree"]["sha"]


def arvore(repo, commit, pasta):
    """Arquivos da pasta no commit: {caminho relativo: (hash, modo)}."""
    sha = arvore_raiz(repo, commit)
    if pasta != ".":
        for parte in pasta.split("/"):
            itens = api("repos/%s/git/trees/%s" % (repo, sha))["tree"]
            achado = [i for i in itens if i["path"] == parte and i["type"] == "tree"]
            if not achado:
                raise RuntimeError("a pasta %s não existe mais em %s" % (pasta, repo))
            sha = achado[0]["sha"]
    dado = api("repos/%s/git/trees/%s?recursive=1" % (repo, sha))
    if dado.get("truncated"):
        raise RuntimeError("lista de arquivos grande demais em %s/%s" % (repo, pasta))
    arquivos = {}
    for i in dado["tree"]:
        if i["type"] != "blob":
            continue
        if any(p in LIXO for p in i["path"].split("/")):
            continue
        if i["mode"] == "120000":
            print("    aviso: atalho ignorado:", i["path"])
            continue
        arquivos[i["path"]] = (i["sha"], i["mode"])
    return arquivos


def extras_de_licenca(repo, commit, arquivos):
    """Licença e NOTICE da raiz do repositório, se a pasta não traz a própria."""
    if any(c.split("/")[-1].lower().startswith(NOMES_DE_LICENCA) and "/" not in c
           for c in arquivos):
        return {}
    raiz = api("repos/%s/git/trees/%s" % (repo, arvore_raiz(repo, commit)))["tree"]
    extras = {}
    for i in raiz:
        nome = i["path"]
        if i["type"] == "blob" and (nome.lower().startswith(NOMES_DE_LICENCA)
                                    or nome.upper().startswith("NOTICE")):
            extras[nome] = (i["sha"], i["mode"])
    return extras


def semear(nome, destino):
    origem = os.path.join(INSTALADAS, nome)
    if os.path.isdir(destino) or not os.path.isfile(os.path.join(origem, "SKILL.md")):
        return
    if subprocess.run(["cp", "-Rc", origem + "/", destino],
                      capture_output=True).returncode != 0:
        shutil.rmtree(destino, ignore_errors=True)
        shutil.copytree(origem, destino, ignore=shutil.ignore_patterns(*LIXO))
    print("    começou da cópia instalada em ~/.claude/skills")


def sincronizar(f):
    repo, nome = f["repo"], f["nome"]
    destino = os.path.join(SKILLS, nome)
    commit, data = commit_atual(repo)
    arquivos = arvore(repo, commit, f["pasta"])
    prefixo = "" if f["pasta"] == "." else f["pasta"] + "/"
    licencas = extras_de_licenca(repo, commit, arquivos)

    semear(nome, destino)
    os.makedirs(destino, exist_ok=True)

    desejados = {}
    for rel, (sha, modo) in arquivos.items():
        desejados[rel] = (prefixo + rel, sha, modo)
    for rel, (sha, modo) in licencas.items():
        desejados[rel] = (rel, sha, modo)

    baixados = 0
    for rel, (caminho_no_repo, sha, modo) in sorted(desejados.items()):
        alvo = os.path.join(destino, rel)
        if not (os.path.isfile(alvo) and hash_git(alvo) == sha):
            baixar(repo, commit, caminho_no_repo, alvo)
            baixados += 1
        os.chmod(alvo, 0o755 if modo == "100755" else 0o644)

    apagados = 0
    for pasta, subpastas, nomes in os.walk(destino, topdown=False):
        for n in nomes:
            completo = os.path.join(pasta, n)
            if os.path.relpath(completo, destino) not in desejados:
                os.remove(completo)
                apagados += 1
        for s in subpastas:
            completo = os.path.join(pasta, s)
            if os.path.isdir(completo) and not os.listdir(completo):
                os.rmdir(completo)

    print("    %d arquivos, %d baixados, %d apagados%s" % (
        len(desejados), baixados, apagados,
        ", licença do repositório incluída" if licencas else ""))
    return "%s | %s | %s | %s" % (nome, repo, commit[:7], data)


def main():
    pedidas = set(sys.argv[1:])
    versoes = {}
    if os.path.exists(VERSOES):
        for linha in open(VERSOES, encoding="utf-8"):
            if "|" in linha and not linha.startswith("#"):
                versoes[linha.split("|")[0].strip()] = linha.rstrip("\n")
    falhas = 0
    for f in ler_fontes():
        if f["fica"] != "aqui" or f["repo"] == "local":
            continue
        if pedidas and f["nome"] not in pedidas:
            continue
        print("→ %s  (github.com/%s)" % (f["nome"], f["repo"]))
        try:
            versoes[f["nome"]] = sincronizar(f)
        except Exception as e:  # segue com as outras
            print("    ✗ falhou:", e)
            falhas += 1
    with open(VERSOES, "w", encoding="utf-8") as out:
        out.write("# De onde saiu cada cópia hospedada: skill | repositório | commit | data do commit\n")
        out.write("# Gerado por manutencao/atualizar_copias.py\n")
        for nome in sorted(versoes):
            out.write(versoes[nome] + "\n")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
