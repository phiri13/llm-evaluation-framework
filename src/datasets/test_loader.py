from src.datasets.loader import load_dataset

if __name__ == "__main__":
    dataset = load_dataset("data/raw/qa_sample_v1.json")
    print(f"Loaded dataset '{dataset.name}' with {dataset.size()} samples")

