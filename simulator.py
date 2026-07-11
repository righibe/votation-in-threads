from vote_manager import VoteManager
import threading
import random
from models import Vote


class election_simulator:
    def __init__(self, ):
        self.vote_manager = VoteManager()
        self.candidatos = {
        11: "Ana Ribeiro",
        14: "Pedro Menezes",
        17: "Laura Barbosa",
        20: "Vinícius Rocha",
        23: "Isabela Teixeira",
        31: "Henrique Duarte",
        38: "Fernanda Moraes",
        44: "Leonardo Pires",
        52: "Carolina Machado",
        77: "Thiago Monteiro"
    }
        
    def simulate_voting(self, num_voters):
        threads = []

        for i in range(num_voters):
            candidato = random.choice(list(self.candidatos.keys()))
            thread = threading.Thread(target=self.eleitor_vota, args=(i,))
            threads.append(thread)

        for t in threads:
            t.start()

        for t in threads:
            t.join()


    def eleitor_vota(self, id):
        candidato = random.choice(list(self.candidatos.keys()))
        self.vote_manager.vote(Vote(numberCandidate=candidato, id=id))

    def report(self):
        for numero, votos in self.vote_manager.vote_count.items():
            nome = self.candidatos[numero]
            print(f"{nome}: {votos} votos")