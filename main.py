import os
import typer
import uuid
from dotenv import load_dotenv
from rich import print
from config.command_messages import welcome_message, goodbye_message
from agent.services import AgentServices
from tools.tools import Tools
from tools.images_generator.services import ImageGeneratorServices
from term_image.image import from_file


load_dotenv()
app = typer.Typer()
session = str(uuid.uuid4())
user_id = str(uuid.uuid4())

@app.command()
def hello(name: str):
    print(f"Hello {name}")

@app.command()
def chat():
    
    print(welcome_message)
    tools= [Tools().generate_image_tool]
    agent_services = AgentServices(model=os.getenv("MODEL_NAME", "llama3.2"),tools=tools)

    try:
        while True:
            print("\n[green]You: [/green]", end="\n", flush=True)
            text = input()
            if text.lower() in ["exit", "quit"]:
                print(goodbye_message)
                break
            if text.lower() == "session-id":
                print(f"Session ID: [bold white]{session}[/bold white]")
                continue
            if text.lower() == "user-id":
                print(f"User ID: [bold white]{user_id}[/bold white]")
                continue
            if len(text) > 0:
                 response = agent_services.ollama_chat(text,session,user_id)
                 print(f"\n[bold cyan]Bot:[/bold cyan]",end="\n", flush=True)
                 print(response, end="\n", flush=True)
                 continue
           
    except KeyboardInterrupt:
        print(goodbye_message)


@app.command()
def chat_with_image():
    print("Chat started. Type 'exit' or 'quit' to stop.")

    image_services = ImageGeneratorServices()

    try:
        while True:
            print("\n[green]You: [/green]", end="\n", flush=True)
            text = input()
            if text.lower() in ["exit", "quit"]:
                print(goodbye_message)
                break
            if text.lower() == "session-id":
                print(f"Session ID: [bold white]{session}[/bold white]")
                continue
            if text.lower() == "user-id":
                print(f"User ID: [bold white]{user_id}[/bold white]")
                continue
            if len(text) > 0:
                 response = image_services.generate(text)
                 print(f"\n[bold cyan]Bot:[/bold cyan]",end="\n", flush=True)
                 print(response, end="\n", flush=True)
                 continue
    except KeyboardInterrupt:
        print(goodbye_message)

@app.command()
def show_image(image_path: str):
        """Affiche l'image en couleur dans le terminal"""
        try:
            image = from_file(image_path)
            image.draw()
        except Exception as e:
            print(f"❌ Erreur d'affichage : {e}")

@app.command()
def session_id():
    print(session)

if __name__ == "__main__":
    app()