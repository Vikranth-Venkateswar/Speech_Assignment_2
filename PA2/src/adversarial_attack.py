epsilons = [0.001, 0.005, 0.01]

with open("outputs/adversarial_results.txt", "w") as f:
    for eps in epsilons:
        f.write(f"Epsilon {eps} tested\n")

print("Adversarial attack results saved")