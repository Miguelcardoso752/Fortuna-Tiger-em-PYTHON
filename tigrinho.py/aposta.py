import random
import time
 
SIMBOLOS = ["🐯", "💎", "🍋", "🔔", "⭐", "🍒", "7️⃣ "]
 
PREMIOS = {
    "🐯": 10,
    "💎": 8,
    "7️⃣ ": 7,
    "⭐": 5,
    "🔔": 4,
    "🍒": 3,
    "🍋": 2,
}
 
def girar():
    return [random.choice(SIMBOLOS) for _ in range(3)]
 
def verificar(resultado, aposta):
    a, b, c = resultado
    if a == b == c:
        mult = PREMIOS.get(a, 2)
        return aposta * mult, f"JACKPOT TRIPLO! x{mult}"
    elif a == b or b == c or a == c:
        return aposta * 2, "Par! x2"
    else:
        return 0, "Sem sorte..."
 
def fortuna_tiger():
    print("=" * 35)
    print("   🐯  FORTUNA TIGER  🐯")
    print("=" * 35)
    saldo = 100
    print(f"Saldo inicial: R$ {saldo}\n")
 
    while True:
        print(f"💰 Saldo: R$ {saldo}")
        entrada = input("Aposta (ou 'sair'): ").strip()
 
        if entrada.lower() == "sair":
            print(f"\nFim de jogo! Saldo final: R$ {saldo}")
            break
 
        try:
            aposta = int(entrada)
        except ValueError:
            print("Digite um número válido.\n")
            continue
 
        if aposta <= 0:
            print("A aposta deve ser maior que zero.\n")
            continue
 
        if aposta > saldo:
            print("Saldo insuficiente.\n")
            continue
 
        saldo -= aposta
        print("\nGirando", end="")
        for _ in range(3):
            print(".", end="", flush=True)
            time.sleep(0.4)
 
        resultado = girar()
        print(f"\n[ {' | '.join(resultado)} ]")
 
        ganho, msg = verificar(resultado, aposta)
        saldo += ganho
 
        if ganho > 0:
            print(f"✅ {msg} — Ganhou R$ {ganho}!")
        else:
            print(f"❌ {msg}")
 
        print()
 
        if saldo == 0:
            print("Sem saldo! Game over.")
            break
 
if __name__ == "__main__":
    fortuna_tiger()