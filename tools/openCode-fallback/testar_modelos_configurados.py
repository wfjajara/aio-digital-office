import json
import os
import sys
import urllib.request
import urllib.error

CONFIG_PATH = r"C:\Users\WFJA\.config\opencode\opencode.json"

def resolver_chave(api_key_str):
    """Resolve {env:VAR} para o valor da variavel de ambiente ou retorna a string bruta."""
    if api_key_str.startswith("{env:") and api_key_str.endswith("}"):
        nome_var = api_key_str[5:-1]
        return os.environ.get(nome_var, "")
    return api_key_str or ""

def montar_url_base(provedor, model_id):
    """Monta a URL completa do endpoint chat/completions para um provedor."""
    base_url = provedor.get("options", {}).get("baseURL", "").rstrip("/")
    if not base_url:
        return None
    return f"{base_url}/chat/completions"

def testar_modelo(provedor_nome, provedor, model_id, model_cfg):
    """Testa um unico modelo e retorna (status, mensagem)."""
    url = montar_url_base(provedor, model_id)
    if not url:
        return "FALHA", "Sem baseURL configurada"

    api_key = resolver_chave(provedor.get("options", {}).get("apiKey", ""))

    corpo = json.dumps({
        "model": model_id,
        "messages": [{"role": "user", "content": "Oi"}],
        "max_tokens": 5,
        "temperature": 0
    }).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=corpo,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}" if api_key else ""
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            if resp.status == 200:
                return "OK", f"HTTP {resp.status}"
            return "FALHA", f"HTTP {resp.status}"
    except urllib.error.HTTPError as e:
        return "FALHA", f"HTTP {e.code}: {e.read().decode('utf-8', errors='ignore')[:100]}"
    except Exception as e:
        return "FALHA", str(e)[:100]

def main():
    if not os.path.exists(CONFIG_PATH):
        print(f"Erro: arquivo nao encontrado: {CONFIG_PATH}")
        sys.exit(1)

    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        config = json.load(f)

    provedores = config.get("provider", {})
    if not provedores:
        print("Nenhum provedor encontrado na configuracao.")
        sys.exit(0)

    resultados = []
    total = 0
    sucessos = 0
    falhas = 0

    print("=" * 70)
    print("TESTANDO TODOS OS MODELOS CONFIGURADOS NO opencode.json")
    print("=" * 70)

    for provedor_nome, provedor in provedores.items():
        modelos = provedor.get("models", {})
        for model_id, model_cfg in modelos.items():
            total += 1
            status, mensagem = testar_modelo(provedor_nome, provedor, f"{provedor_nome}/{model_id}", model_cfg)

            if status == "OK":
                sucessos += 1
            else:
                falhas += 1

            print(f"[{status}] {provedor_nome}/{model_id} - {mensagem}")
            resultados.append((provedor_nome, model_id, status, mensagem))

    print("=" * 70)
    print(f"TOTAL: {total}  |  SUCESSOS: {sucessos}  |  FALHAS: {falhas}")
    print("=" * 70)

    if falhas > 0:
        print("\nMODELOS COM FALHA:")
        for r in resultados:
            if r[2] != "OK":
                print(f"  - {r[0]}/{r[1]}: {r[3]}")

if __name__ == "__main__":
    main()