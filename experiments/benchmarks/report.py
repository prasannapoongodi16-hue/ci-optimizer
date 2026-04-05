# experiments/benchmarks/report.py

from experiments.benchmarks.runner import BenchmarkRunner


def generate_report():
    runner = BenchmarkRunner()
    results = runner.run_all()

    report = {
        "benchmark_summary": results,
        "best_agent": max(results, key=lambda k: results[k]["total_reward"])
    }

    return report


if __name__ == "__main__":
    report = generate_report()
    print("=== BENCHMARK REPORT ===")
    print(report)