import random
class Gene:
    def __init__(self, value=None):
        self.value = value if value is not None else random.randint(0, 1)

    def mutate(self):
        self.value = 1 - self.value

    def __repr__(self):
        return str(self.value)
    

class Chromosome:
    def __init__(self, genes=None):
        if genes:
            self.genes = genes
        else:
            self.genes = [Gene() for _ in range(10)]

    def mutate(self):
        for gene in self.genes:
            if random.random() < 0.5:
                gene.mutate()

    def is_perfect(self):
        return all(gene.value == 1 for gene in self.genes)

    def __repr__(self):
        return ''.join(str(g) for g in self.genes)
    

class DNA:
    def __init__(self, chromosomes=None):
        if chromosomes:
            self.chromosomes = chromosomes
        else:
            self.chromosomes = [Chromosome() for _ in range(10)]

    def mutate(self):
        for chromosome in self.chromosomes:
            if random.random() < 0.5:
                chromosome.mutate()

    def is_perfect(self):
        return all(chromosome.is_perfect() for chromosome in self.chromosomes)

    def __repr__(self):
        return '\n'.join(str(chromo) for chromo in self.chromosomes)


class Organism:
    def __init__(self, dna, environment):
        self.dna = dna
        self.environment = environment

    def evolve(self):
        if random.random() < self.environment:
            self.dna.mutate()

    def is_perfect(self):
        return self.dna.is_perfect()


def simulate_evolution(population_size=10, environment=0.8):
    organisms = [Organism(DNA(), environment) for _ in range(population_size)]
    generations = 0

    while True:
        generations += 1
        for organism in organisms:
            organism.evolve()
            if organism.is_perfect():
                print(f"\nPerfect organism found after {generations} generations!\n")
                print(organism.dna)
                return generations
            

simulate_evolution(population_size=20)