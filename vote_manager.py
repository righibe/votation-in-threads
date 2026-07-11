import threading

from models import Vote

class VoteManager:
    def __init__(self):
        self.vote_count = {}
        self.voted_ids = set() 
        self.lock = threading.Lock()
        
    
    def vote(self, vote: Vote):
        with self.lock:
            if vote.id in self.voted_ids:
                print(f"User {vote.id} has already voted.")
                return
        
            self.vote_count[vote.numberCandidate] = self.vote_count.get(vote.numberCandidate, 0) + 1
            self.voted_ids.add(vote.id)
            print(f"User {vote.id} voted for {vote.numberCandidate}.")