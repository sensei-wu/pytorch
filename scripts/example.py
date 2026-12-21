"""Minimal standalone script using the project package."""

import torch


def main() -> None:
    print(f"PyTorch {torch.__version__}")


if __name__ == "__main__":
    main()
