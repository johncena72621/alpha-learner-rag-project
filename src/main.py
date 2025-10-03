from src.model_training import train_model

def run_pipeline():
    print("--- Starting Alpha Learner Pipeline ---")
    train_model()
    print("\n--- Pipeline execution complete! ---")

if __name__ == "__main__":
    run_pipeline()