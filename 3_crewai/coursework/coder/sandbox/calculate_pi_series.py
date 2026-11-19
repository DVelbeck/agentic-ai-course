def calculate_pi(num_terms):
    total = 0.0
    for i in range(num_terms):
        term = (-1)**i / (2*i + 1)
        total += term
    return 4 * total

if __name__ == '__main__':
    num_terms = 1000000
    pi_approx = calculate_pi(num_terms)
    print(f"Approximation of pi using {num_terms} terms: {pi_approx}")
