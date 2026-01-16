"""
Sample Python application for MakeApp sandbox testing
"""

def greet(name: str = "World") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"

def main():
    print(greet("MakeApp"))
    print("Sandbox project running...")

if __name__ == "__main__":
    main()
