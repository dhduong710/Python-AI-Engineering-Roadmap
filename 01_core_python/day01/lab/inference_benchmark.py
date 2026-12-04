model_name = input("Model name: ")
total_samples = int(input("Total samples: "))
correct_predictions = int(input("Correct predictions: "))
total_inference_time = int(input("Total inference time (seconds): "))

print("\n=== AI Inference Benchmark Report")
print(f"Model: {model_name}")
print(f"Total samples: {total_samples}")
print(f"Correct predictions: {correct_predictions}")
print(f"Incorrect predictions: {total_samples - correct_predictions}")

accuracy = correct_predictions / total_samples
print(f"Accuracy: {accuracy:.2%}")

error = 1 - accuracy
print(f"Error rate: {error:.2%}")

latency = (total_inference_time / total_samples) * 1000
print(f"Average latency: {latency:.2f} ms/sample")

throughput = total_samples / total_inference_time
print(f"Throughput: {throughput:.2f} samples/s")

print(f"Accuracy passed: {accuracy >= 0.9}")
print(f"Latency passed: {latency <= 60}")
print(f"Throughput passed: {throughput >= 15}")
print(f"Overall passed: {(accuracy>=0.9)&(latency<=60)&(throughput>=15)}")
