"""
this progam asks a user for their name and says "Hella, Name!"
Soren Lukas Doctor - September 2025
"""

# this a a single line
def main() -> None:
    name: str = "soren"
    print("Hello," + name)
    print (f"Hello, {name}!")
    print ("Hello,",name)

if __name__ == "__main__":
    main()