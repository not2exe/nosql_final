import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    with open("loadtest/results.json", "r") as f:
        results = json.load(f)

    os.makedirs("loadtest/charts", exist_ok=True)

    names = list(results.keys())
    labels = [
        "Single\ninsert",
        "Bulk\ninsert\n(1000)",
        "Find\nby _id",
        "Find by\nstudentId",
        "Aggregation\n(avg)",
        "Range\nscan",
    ]

    fig, ax = plt.subplots(figsize=(10, 6))
    means = [results[n]["mean_ms"] for n in names]
    bars = ax.bar(labels, means, color=["#2196F3", "#4CAF50", "#FF9800", "#9C27B0", "#F44336", "#00BCD4"])
    ax.set_ylabel("Средняя задержка (мс)")
    ax.set_title("Средняя задержка операций")
    for bar, val in zip(bars, means):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f"{val:.2f}", ha="center", va="bottom", fontsize=9)
    plt.tight_layout()
    plt.savefig("loadtest/charts/mean_latency.png", dpi=150)
    plt.close()
    print("Сохранено: loadtest/charts/mean_latency.png")

    fig, ax = plt.subplots(figsize=(10, 6))
    data = [results[n]["latencies"] for n in names]
    bp = ax.boxplot(data, tick_labels=labels, patch_artist=True, showfliers=False)
    colors = ["#2196F3", "#4CAF50", "#FF9800", "#9C27B0", "#F44336", "#00BCD4"]
    for patch, color in zip(bp["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    ax.set_ylabel("Задержка (мс)")
    ax.set_title("Распределение задержек операций")
    plt.tight_layout()
    plt.savefig("loadtest/charts/latency_boxplot.png", dpi=150)
    plt.close()
    print("Сохранено: loadtest/charts/latency_boxplot.png")

    fig, ax = plt.subplots(figsize=(10, 6))
    ops = [results[n]["ops_per_sec"] for n in names]
    bars = ax.bar(labels, ops, color=["#2196F3", "#4CAF50", "#FF9800", "#9C27B0", "#F44336", "#00BCD4"])
    ax.set_ylabel("Операций в секунду")
    ax.set_title("Throughput (ops/sec)")
    for bar, val in zip(bars, ops):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                f"{val:.0f}", ha="center", va="bottom", fontsize=9)
    plt.tight_layout()
    plt.savefig("loadtest/charts/throughput.png", dpi=150)
    plt.close()
    print("Сохранено: loadtest/charts/throughput.png")

    print("\nВсе графики сохранены в loadtest/charts/")


if __name__ == "__main__":
    main()
