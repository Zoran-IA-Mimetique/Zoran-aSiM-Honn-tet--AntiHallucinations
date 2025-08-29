# Démonstration simple : honnêteté radicale vs hallucination
import random

def zoran_response(question: str) -> str:
    # Simule une incertitude avec rollback ΔM11.3
    if random.random() < 0.5:
        return "Je ne sais pas, et je préfère ne pas inventer (ΔM11.3 rollback)."
    else:
        return "Réponse stable et validée par cohérence interne."

if __name__ == "__main__":
    q = input("Posez une question à Zoran aSiM : ")
    print(zoran_response(q))
