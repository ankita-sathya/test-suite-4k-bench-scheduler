import json

def pack_benches(test_cases, bench_capacity):
    """Pack test cases into benches."""
    benches = []
    current_bench = []
    current_bench_size = 0
    for test_case in test_cases:
        if current_bench_size + test_case <= bench_capacity:
            current_bench.append(test_case)
            current_bench_size += test_case
        else:
            benches.append(current_bench)
            current_bench = [test_case]
            current_bench_size = test_case
    if current_bench:
        benches.append(current_bench)
    return benches

def distribute_cases(test_cases, bench_capacities):
    """Distribute test cases across benches."""
    benches = []
    for bench_capacity in bench_capacities:
        benches.extend(pack_benches(test_cases, bench_capacity))
    return benches

def demo() -> dict:
    """Run the bin-packing optimizer on small sample data."""
    test_cases = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
    bench_capacities = [1500, 2000, 2500]
    return {"benches": distribute_cases(test_cases, bench_capacities)}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
