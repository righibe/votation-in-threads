from simulator import election_simulator
from vote_manager import VoteManager
import vote_manager



class Reporter:
    def __init__(self, vote_manager, candidatos):
        self.vote_manager = vote_manager
        self.candidatos = candidatos

    def report(self):
        for numero, votos in self.vote_manager.vote_count.items():
            nome = self.candidatos[numero]
            print(f"{nome}: {votos} votos")

    
        total = sum(self.vote_manager.vote_count.values())
        lista_ordenada = sorted(self.vote_manager.vote_count.items(), key=lambda x: x[1], reverse=True)
    
        print(f"\nTotal de votos: {total}")
        print("\nRanking dos 5 melhores candidatos:")
    
        for i, (numero, votos) in enumerate(lista_ordenada[:5], start=1):
            nome = self.candidatos[numero]
            porcentagem = (votos / total) * 100
            print(f"{i}. {nome}: {votos} votos ({porcentagem:.2f}%)")