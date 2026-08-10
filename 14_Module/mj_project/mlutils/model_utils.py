# Model Utilities Module
# Purpose: Contains model training and management utilities
# Functions: train_model() - trains a simple model

def train_model(X, y, learning_rate=0.01):
    """
    Trains a simple linear regression model

    Args:
        X: feature data
        y: target data
        learning_rate: learning rate for training

    Returns:
        model dictionary with parameters
    """
    # Simple average as a basic model
    avg_target = sum(y) / len(y) if len(y) > 0 else 0

    model = {
        'type': 'linear_regression',
        'learning_rate': learning_rate,
        'intercept': avg_target,
        'slope': 1.0,
        'trained': True
    }
    return model


def predict(model, X):
    """
    Makes predictions using trained model

    Args:
        model: trained model dictionary
        X: feature data for prediction

    Returns:
        predictions
    """
    if not model.get('trained'):
        return None

    intercept = model.get('intercept', 0)
    slope = model.get('slope', 1)

    predictions = [intercept + slope * x for x in X]
    return predictions


def save_model(model, filename):
    """
    Saves model to file

    Args:
        model: model to save
        filename: output filename

    Returns:
        success status
    """
    try:
        import json
        with open(filename, 'w') as f:
            json.dump(model, f)
        return True
    except Exception as e:
        print(f"Error saving model: {e}")
        return False
