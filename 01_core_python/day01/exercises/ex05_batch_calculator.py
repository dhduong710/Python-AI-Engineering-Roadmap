dataset_size = int(input("Dataset size: "))
batch_size = int(input("Batch size: "))
epochs = int(input("Epoch: "))

full_batches = dataset_size // batch_size
remaining_samples = dataset_size - full_batches * batch_size

if (dataset_size % batch_size == 0): batches_per_epoch = full_batches
else: batches_per_epoch = full_batches + 1
total_training_steps = batches_per_epoch * epochs

print(f"Full batches: {full_batches}")
print(f"Remaining samples: {remaining_samples}")
print(f"Batches per epoch: {batches_per_epoch}")
print(f"total_training_steps: {total_training_steps}")
