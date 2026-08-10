# Main Entry Point
# Purpose: Main application file that uses the mlutils package

import mlutils.data_loader as dl
import mlutils.preprocessing as prep
import mlutils.metrics as metrics
import mlutils.model_utils as mu


if __name__ == "__main__":
    # Load data
    X, y = dl.load_data()
    print("Data loaded:")
    print(f"X: {X}")
    print(f"y: {y}")

    # Preprocess data
    X_clean = prep.clean_data(X)
    print(f"\nCleaned data: {X_clean}")

    # Train model (placeholder)
    model = mu.train_model(X_clean, y)
    print(f"Model trained: {model}")

    # Calculate metrics
    accuracy = metrics.calculate_accuracy(y, y)
    print(f"Accuracy: {accuracy}")


# # New house sizes the model has never seen
# new_sizes = [150, 250, 350]

# # Use trained model to predict prices
# predictions = predict(model, new_sizes)
# # Output: [75k, 125k, 175k]