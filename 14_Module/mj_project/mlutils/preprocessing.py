# Preprocessing Module
# Purpose: Handles data cleaning and preprocessing
# Functions: clean_data() - removes noise and formats data

def clean_data(X):
    """
    Cleans raw data by removing duplicates and normalizing values

    Args:
        X: list of raw features

    Returns:
        cleaned data (normalized)
    """
    # Remove duplicates
    X_unique = list(set(X))

    # Normalize (simple scaling)
    max_val = max(X_unique) if X_unique else 1
    X_normalized = [x / max_val for x in X_unique]

    return X_normalized


def scale_features(X, scale_factor=100):
    """
    Scales features by given factor

    Args:
        X: list of features
        scale_factor: scaling multiplier

    Returns:
        scaled features
    """
    return [x * scale_factor for x in X]

def min_max_scale(data):
    min_v = min(data)
    max_v = max(data)
    scaled_data = []
    for value in data:
        scaled_value = (value-min_v)/(max_v-min_v)
        scaled_data.append(scaled_value)
    return scaled_data


# ===== Example Usage =====
if __name__ == "__main__":
    print("=" * 60)
    print("PREPROCESSING FUNCTIONS - USAGE EXAMPLES")
    print("=" * 60)

    # Example 1: clean_data()
    print("\n[1] clean_data() - Remove duplicates & normalize")
    print("-" * 60)
    X1 = [1, 2, 3, 4, 5, 6, 7, 3, 2]
    print(f"Input:  {X1}")
    result1 = clean_data(X1)
    print(f"Output: {result1}")
    print(f"Explanation: Removed duplicates, normalized to 0-1 by dividing by max(7)")

    # Example 2: scale_features()
    print("\n[2] scale_features() - Scale up by factor")
    print("-" * 60)
    X2 = [0.1, 0.2, 0.3, 0.4, 0.5]
    print(f"Input (scale_factor=100):  {X2}")
    result2 = scale_features(X2, scale_factor=100)
    print(f"Output: {result2}")
    print(f"Explanation: Each value multiplied by 100")

    print(f"\nInput (scale_factor=1000): {X2}")
    result2_alt = scale_features(X2, scale_factor=1000)
    print(f"Output: {result2_alt}")

    # Example 3: min_max_scale()
    print("\n[3] min_max_scale() - Min-Max normalization to 0-1")
    print("-" * 60)
    X3 = [10, 20, 30, 40, 50]
    print(f"Input:  {X3}")
    result3 = min_max_scale(X3)
    print(f"Output: {result3}")
    print(f"Formula: (value - min) / (max - min)")
    print(f"Min: 10, Max: 50")
    print(f"(10-10)/(50-10)=0.0, (20-10)/(50-10)=0.25, etc.")

    # Example 4: Combined usage
    print("\n[4] Combined Usage - Chain multiple functions")
    print("-" * 60)
    raw_data = [5, 10, 15, 20, 25, 10, 5]
    print(f"Raw data:        {raw_data}")
    cleaned = clean_data(raw_data)
    print(f"After clean_data(): {cleaned}")
    scaled = scale_features(cleaned, scale_factor=100)
    print(f"After scale_features(×100): {scaled}")

    print("\n" + "=" * 60)