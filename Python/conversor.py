import os
import urllib.request
import json
from datetime import datetime


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def buscar_cotacoes():
    """Busca cotações em tempo real usando a API gratuita (sem chave necessária)."""
    url = "https://latest.currency-api.pages.dev/v1/currencies/brl.json"
    fallback_url = "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/brl.json"

    for endpoint in [url, fallback_url]:
        try:
            with urllib.request.urlopen(endpoint, timeout=5) as response:
                data = json.loads(response.read().decode())
                rates = data["brl"]  # taxas com BRL como base

                # A API retorna: 1 BRL = X moeda estrangeira
                # Para converter BRL -> moeda: saldo * rates[moeda]
                cotacoes = {
                    "USD": rates.get("usd"),
                    "EUR": rates.get("eur"),
                    "JPY": rates.get("jpy"),
                    "ARS": rates.get("ars"),
                }

                # Verifica se todos os valores foram encontrados
                if all(v is not None for v in cotacoes.values()):
                    return cotacoes, datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        except Exception:
            continue

    return None, None


def formatar_valor(valor, moeda):
    """Formata o valor de acordo com a moeda."""
    simbolos = {
        "USD": "US$",
        "EUR": "€",
        "JPY": "¥",
        "ARS": "$",
    }
    simbolo = simbolos.get(moeda, "")

    # Iene normalmente não usa casas decimais
    if moeda == "JPY":
        return f"{simbolo} {valor:,.0f}"
    return f"{simbolo} {valor:,.2f}"


def main():
    limpar_tela()
    print("=" * 55)
    print("       BEM-VINDO AO CONVERSOR DE MOEDAS! 💸")
    print("=" * 55)
    print("\n🔄 Buscando cotações em tempo real...")

    cotacoes, ultima_atualizacao = buscar_cotacoes()

    if cotacoes is None:
        print("\n⚠️  Não foi possível buscar as cotações online.")
        print("   Usando valores de fallback (podem estar desatualizados).")
        cotacoes = {
            "USD": 1 / 5.80,
            "EUR": 1 / 6.50,
            "JPY": 1 / 0.037,
            "ARS": 1 / 0.0042,
        }
        ultima_atualizacao = "offline"

    saldo_real = float(input("\nDigite o seu saldo em reais (R$): "))

    moedas = {
        "1": ("USD", "Dólar Americano 🇺🇸"),
        "2": ("EUR", "Euro 🇪🇺"),
        "3": ("JPY", "Iene Japonês 🇯🇵"),
        "4": ("ARS", "Peso Argentino 🇦🇷"),
    }

    while True:
        limpar_tela()
        print("=" * 55)
        print(f"  💰 Seu saldo: R$ {saldo_real:,.2f}")
        print(f"  🕐 Cotações atualizadas em: {ultima_atualizacao}")
        print("=" * 55)
        print("\n  ESCOLHA A MOEDA PARA CONVERTER:\n")

        for opcao, (codigo, nome) in moedas.items():
            taxa = cotacoes[codigo]
            valor_convertido = saldo_real * taxa
            print(f"  [{opcao}] {nome}")
            print(f"       = {formatar_valor(valor_convertido, codigo)}")
            print()

        print("  [5] 🔄 Atualizar cotações agora")
        print("  [0] 🚪 Sair")
        print("-" * 55)

        opcao = input("\n  Escolha uma opção: ").strip()

        if opcao in moedas:
            codigo, nome = moedas[opcao]
            taxa = cotacoes[codigo]
            valor_convertido = saldo_real * taxa
            print(f"\n  ✅ R$ {saldo_real:,.2f} = {formatar_valor(valor_convertido, codigo)}")
            print(f"     Taxa usada: 1 BRL = {taxa:.6f} {codigo}")

        elif opcao == "5":
            print("\n  🔄 Atualizando cotações...")
            novas_cotacoes, nova_atualizacao = buscar_cotacoes()
            if novas_cotacoes:
                cotacoes = novas_cotacoes
                ultima_atualizacao = nova_atualizacao
                print("  ✅ Cotações atualizadas com sucesso!")
            else:
                print("  ❌ Falha ao atualizar. Mantendo cotações anteriores.")

        elif opcao == "0":
            limpar_tela()
            print("\n  👋 Saindo do sistema... TCHAUUUU!\n")
            break

        else:
            print("\n  ❌ OPÇÃO INVÁLIDA. Escolha outra.")

        input("\n  Pressione ENTER para voltar ao menu...")


if __name__ == "__main__":
    main()