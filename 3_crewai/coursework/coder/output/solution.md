```python
def calculate_series(n):
    total = 0.0
    for i in range(n):
        term = (-1)**i / (2 * i + 1)
        total += term
    return total * 4

if __name__ == "__main__":
    n = 1000000
    result = calculate_series(n)
    print(f"Result for {n} terms: {result}")
```

Result for 1000000 terms: 3.1415916535897743