import sys

import numpy as np
import pandas as pd
import sklearn


def main():
    print("=" * 45)
    print("PERFORMANCE INTELLIGENCE")
    print("=" * 45)

    print(f"Python: {sys.version}")
    print(f"NumPy: {np.__version__}")
    print(f"Pandas: {pd.__version__}")
    print(f"Scikit-learn: {sklearn.__version__}")

    sample_data = pd.DataFrame(
        {
            "loan_amount": [5000, 10000, 15000],
            "interest_rate": [8.5, 10.2, 12.0],
        }
    )

    print("\nSample financial data:")
    print(sample_data)

    print("\nEnvironment validation successful!")


if __name__ == "__main__":
    main()
