#!/usr/bin/env python3
"""
Hello World Application

A simple Python application that demonstrates basic greeting functionality.
Created by MakeApp CLI test.
"""


def greet(name: str = "World") -> str:
    """
    Return a greeting message for the given name.
    
    Args:
        name: The name to greet. Defaults to "World".
        
    Returns:
        A greeting string in the format "Hello, {name}!"
    """
    return f"Hello, {name}!"


def main():
    """Main entry point for the application."""
    message = greet()
    print(message)


if __name__ == "__main__":
    main()
