# Metrics Module
# Purpose: Evaluates model performance with various metrics
# Functions: calculate_accuracy() - computes model accuracy

def calculate_accuracy(y_true, y_pred):
    """
    Calculates accuracy score(MAE index)

    Args:
        y_true: actual labels
        y_pred: predicted labels

    Returns:
        accuracy percentage (0-100)
    """
    if len(y_true) == 0:
        return 0

    correct = sum(1 for true, pred in zip(y_true, y_pred) if true == pred)
    accuracy = (correct / len(y_true)) * 100
    return accuracy


def calculate_precision(y_true, y_pred, positive_class=1):
    """
    Calculates precision score for a given class

    Args:
        y_true: actual labels
        y_pred: predicted labels
        positive_class: class to evaluate

    Returns:
        precision value (0-1)
    """
    true_positives = sum(1 for true, pred in zip(y_true, y_pred)
                         if pred == positive_class and true == positive_class)
    predicted_positives = sum(1 for pred in y_pred if pred == positive_class)

    if predicted_positives == 0:
        return 0
    return true_positives / predicted_positives


# ===== Example Usage =====
if __name__ == "__main__":
    print("=" * 70)
    print("METRICS FUNCTIONS - USAGE EXAMPLES")
    print("=" * 70)

    # Example 1: calculate_accuracy()
    print("\n[1] calculate_accuracy() - Measures overall correctness")
    print("-" * 70)
    y_true_1 = [1, 2, 3, 4, 5]
    y_pred_1 = [1, 2, 3, 4, 5]
    accuracy_1 = calculate_accuracy(y_true_1, y_pred_1)
    print(f"Actual:    {y_true_1}")
    print(f"Predicted: {y_pred_1}")
    print(f"Accuracy:  {accuracy_1}%")
    print(f"Explanation: All 5 predictions correct = 5/5 × 100 = 100%")

    # Example 2: calculate_accuracy() with some errors
    print("\n[2] calculate_accuracy() - With prediction errors")
    print("-" * 70)
    y_true_2 = [1, 2, 3, 4, 5]
    y_pred_2 = [1, 2, 2, 4, 5]
    accuracy_2 = calculate_accuracy(y_true_2, y_pred_2)
    print(f"Actual:    {y_true_2}")
    print(f"Predicted: {y_pred_2}")
    print(f"Accuracy:  {accuracy_2}%")
    print(f"Explanation: 4 correct out of 5 = 4/5 × 100 = 80%")

    # Example 3: calculate_precision()
    print("\n[3] calculate_precision() - Measures precision for class 1")
    print("-" * 70)
    y_true_3 = [1, 1, 0, 1, 0, 1, 0]
    y_pred_3 = [1, 1, 1, 1, 0, 0, 0]
    precision = calculate_precision(y_true_3, y_pred_3, positive_class=1)
    print(f"Actual:    {y_true_3}")
    print(f"Predicted: {y_pred_3}")
    print(f"Precision (class=1): {precision:.2f}")
    print(f"Explanation:")
    print(f"  True Positives: predictions=[1,1,1,1], actuals=[1,1,0,1] = 3")
    print(f"  Predicted Positives: [1,1,1,1] = 4")
    print(f"  Precision = 3/4 = 0.75")

    # Example 4: calculate_precision() for class 0
    print("\n[4] calculate_precision() - Measures precision for class 0")
    print("-" * 70)
    precision_0 = calculate_precision(y_true_3, y_pred_3, positive_class=0)
    print(f"Actual:    {y_true_3}")
    print(f"Predicted: {y_pred_3}")
    print(f"Precision (class=0): {precision_0:.2f}")
    print(f"Explanation:")
    print(f"  True Positives (class 0): predictions=[0,0,0], actuals=[0,0,0] = 2")
    print(f"  Predicted Positives (class 0): [0,0,0] = 3")
    print(f"  Precision = 2/3 = 0.67")

    # Example 5: Binary classification model evaluation
    print("\n[5] Complete Model Evaluation - Binary Classification")
    print("-" * 70)
    y_actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]
    y_model = [1, 0, 1, 0, 0, 1, 1, 0, 1, 1]

    acc = calculate_accuracy(y_actual, y_model)
    prec_1 = calculate_precision(y_actual, y_model, positive_class=1)
    prec_0 = calculate_precision(y_actual, y_model, positive_class=0)

    print(f"Actual:    {y_actual}")
    print(f"Predicted: {y_model}")
    print(f"\nMetrics:")
    print(f"  Accuracy:        {acc:.2f}%")
    print(f"  Precision (1):   {prec_1:.2f}")
    print(f"  Precision (0):   {prec_0:.2f}")

    print("\n" + "=" * 70)
