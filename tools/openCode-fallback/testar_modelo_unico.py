import json
import os
import sys
import urllib.request
import urllib.error

CONFIG_PATH = r"C:\Users\WFJA\.config\opencode\opencode.json"

def resolver_chave(api_key_str):
    if api_key_str.startswith("{env:") and api_key_str.endswith("}"):
        nome_var = api_key_str[5:-1]
        return os.environ.get(nome_var, "")
    return api_key_str or ""

def montar_url_base(provedor, model_id):
    base_url = provedor.get("options", {}).get("baseURL", "").rstrip("/")
    if not base_url:
        return None
    return f"{base_url}/chat/completions"

def testar_modelo(provedor_nome, provedor, model_id, model_cfg):
    url = montar_url_base(provedor, f"{provedor_nome}/{model_id}")
    if not url:
        return "FALHA", "Sem baseURL configurada"

    api_key = resolver_chave(provedor.get("options", {}).get("apiKey", ""))

    corpo = json.dumps({
        "model": f"{provedor_nome}/{model_id}",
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
        body = e.read().decode("utf-8", errors="ignore")[:150]
        return "FALHA", f"HTTP {e.code}: {body}"
    except Exception as e:
        return "FALHA", str(e)[:150]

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

    modelos_para_testar = [
        ("free-llm", "auto:coding"),
        ("free-llm", "auto:smart"),
        ("free-llm", "auto:fast"),
        ("free-llm", "auto:long"),
        ("free-llm", "auto"),
        ("cloudflare", "@cf/qwen/qwen2.5-coder-32b-instruct"),
        ("cloudflare", "@cf/meta/llama-4-scout-17b-16e-instruct"),
        ("cloudflare", "@cf/openai/gpt-oss-20b"),
        ("cloudflare", "@cf/qwen/qwen3.8-27b"),
        ("cloudflare", "@cf/mistralai/mistral-small-3.1-24b-instruct"),
        ("cloudflare", "@cf/meta/llama-3.3-70b-instruct-fp8-fast"),
        ("cloudflare", "@cf/deepseek-ai/deepseek-v4.1-flash-1017"),
        ("cloudflare", "@cf/zai-org/glm-5.3"),
        ("cloudflare", "@cf/openai/gpt-oss-120b"),
        ("cloudflare", "@cf/deepseek-ai/deepseek-v4.1-flash-1214"),
        ("aethercomputee", "mimo-2.6-flash"),
        ("aethercomputee", "glm-5.4"),
        ("aethercomputee", "glm-5.3-flash"),
        ("aethercomputee", "deepseek-v4.1-flash"),
        ("aethercomputee", "claude-fable-5.2"),
        ("fireworks", "accounts/fireworks/models/glm-5p3-flash"),
        ("fireworks", "accounts/fireworks/models/ember-1"),
        ("fireworks", "accounts/fireworks/models/hy4-flash"),
        ("fireworks", "accounts/fireworks/models/deepseek-v4p1-flash"),
        ("fireworks", "accounts/fireworks/models/kimi-k3p1-pro"),
        ("fireworks", "accounts/fireworks/models/minimax-m3p1-flash"),
        ("gonka", "zai-org/GLM-5.3-Flash"),
        ("gonka", "MiniMaxAI/MiniMax-M2.7"),
        ("gonka", "deepseek-ai/DeepSeek-V4-Flash-0731"),
        ("baseten", "zai-org/GLM-5.3"),
        ("baseten", "zai-org/GLM-5.3-Flash"),
        ("baseten", "deepseek-ai/DeepSeek-V4.1-Flash"),
        ("baseten", "deepseek-ai/DeepSeek-V4-Pro-0813"),
        ("baseten", "moonshotai/Kimi-K3"),
        ("baseten", "nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B"),
        ("baseten", "openai/gpt-oss-120b"),
        ("kilo", "upstage/solar-mini-4-5-free"),
        ("kilo", "prime-intellect/intellect-4:free"),
        ("kilo", "scaledown/toolcall-fast:free"),
        ("kilo", "~recursive/flint-latest:free"),
        ("kilo", "recursive/flint-v1.1:free"),
        ("kilo", "scaledown/toolcall:free"),
        ("kilo", "liquid/lfm-3-1.7b:free"),
        ("kilo", "nvidia/nemotron-3.5-super-vl:free"),
        ("kilo", "nvidia/nemotron-3.5-lightning:free"),
        ("kilo", "nvidia/nemotron-3-ultra-550b-a55b:free"),
        ("kilo", "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free"),
        ("unorouter-live", "mindshub-air:free"),
        ("unorouter-live", "tagflow-code-27b:free"),
        ("unorouter-live", "qwen3.8-27b:free"),
        ("unorouter-live", "mercury-3:free"),
        ("unorouter-live", "nemotron-3.5-super-vl:free"),
        ("unorouter-live", "flint-v1.1:free"),
        ("unorouter-live", "glm-5.3-flash:free"),
        ("unorouter-live", "intern-s2:free"),
        ("unorouter-live", "gpt-6-luna:free"),
        ("unorouter-live", "gpt-6:free"),
    ]

    total = len(modelos_para_testar)
    print("=" * 70)
    print(f"TESTE INTERATIVO: {total} modelos (um por vez - resultados mostrados ao final de cada um)")
    print("=" * 70)

    sucessos_gerais = 0
    falhas_gerais = 0

    for idx, (provedor_nome, model_id) in enumerate(modelos_para_testar, 1):
        provedor = provedores.get(provedor_nome, {})
        model_cfg = provedor.get("models", {}).get(model_id, {})

        print(f"\n{'='*70}")
        print(f"[{idx}/{total}] Testando: {provedor_nome}/{model_id}")
        print(f"{'='*70}")

        status, mensagem = testar_modelo(provedor_nome, provedor, model_id, model_cfg)

        if status == "OK":
            sucessos_gerais += 1
            print(f"SUCESSO: {status} - {mensagem}")
        else:
            falhas_gerais += 1
            print(f"FALHA: {status} - {mensagem}")

        # Linha de estatistica (nao pula linha, fica na mesma)
        print(f"  -> Acumulado: Sucessos={sucessos_gerais} | Falhas={falhas_gerais} | Restantes={total-idx}")
        print()  # linha em branco entre testes

    print("=" * 70)
    print("TESTE CONCLUIDO!")
    print("=" * 70)
    print(f"Total: {total} | SUCESSOS: {sucessos_gerais} | FALHAS: {falhas_gerais}")
    print("=" * 70)

if __name__ == "__main__":
    main()