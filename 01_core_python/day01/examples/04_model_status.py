model_name = "baseline_model"

accuracy = 0.92
latency_ms = 120.0

minimum_accuracy = 0.90
maximum_latency = 150.0

accuracy_pass = accuracy >= minimum_accuracy
latency_pass = latency_ms <= maximum_latency

model_pass = accuracy_pass and latency_pass

print(f"Model: {model_name}")
print(f"Accuracy: {accuracy:.2%}")
print(f"Latency: {latency_ms:.2f} ms")

print(f"Accuracy passed: {accuracy_pass}")
print(f"Latency passed: {latency_pass}")
print(f"Model passed: {model_pass}")
