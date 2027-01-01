from simulation import experiment

first = experiment(50)
second = experiment(50)

assert first == second

print("Deterministic replay: Passed")