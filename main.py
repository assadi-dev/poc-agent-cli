import typer
import uuid
from rich import print

app = typer.Typer()
session = str(uuid.uuid4())
user_id = str(uuid.uuid4())

@app.command()
def hello(name: str):
    print(f"Hello {name}")

@app.command()
def chat():
 
    print("Chat started. Type 'exit' or 'quit' to stop.")

    try:
        while True:
            text = input("You: ")
            if text.lower() in ["exit", "quit"]:
                print("\n[green]Goodbye!👋[/green]")
                break
            if text.lower() == "session-id":
                print(f"Session ID: [bold white]{session}[/bold white]")
                continue
            if text.lower() == "user-id":
                print(f"User ID: [bold white]{user_id}[/bold white]")
                continue
            print(f"Echo: {text}")
    except KeyboardInterrupt:
        print("\n[green]Goodbye!👋[/green]")


@app.command()
def chat_with_image():
    print("Chat started. Type 'exit' or 'quit' to stop.")
    try:
        while True:
            text = input("You: ")
            if text.lower() in ["exit", "quit"]:
                print("\n[green]Goodbye!👋[/green]")
                break

            print(f"Echo: {text}")
    except KeyboardInterrupt:
        print("\n[green]Goodbye!👋[/green]")

@app.command()
def session_id():
    print(session)

if __name__ == "__main__":
    app()