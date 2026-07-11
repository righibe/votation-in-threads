from reporter import Reporter
from vote_manager import VoteManager
from simulator import election_simulator
from models import Vote

vote_manager = VoteManager()

simulator = election_simulator()

numero_de_eleitores = int(input("Pressione Enter para iniciar a simulação de votação\nDigite o número de eleitores: "))

simulator.simulate_voting(numero_de_eleitores)

reporter = Reporter(simulator.vote_manager, simulator.candidatos)

print("\nRelatório de Votação:")
reporter.report()

#unsafe_manager = UnsafeVoteManager()
#simulator2 = election_simulator(unsafe_manager)
#simulator2.simulate_voting(1000)
#print(f"Unsafe: {sum(unsafe_manager.vote_count.values())} votos registrados")