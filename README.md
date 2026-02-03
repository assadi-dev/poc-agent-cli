# POC Agent Multimodal

Ce projet est une preuve de concept (POC) pour un agent multimodal interactif utilisant Python. Il propose une interface en ligne de commande (CLI) enrichie pour interagir avec des fonctionnalités de chat et potentiellement d'analyse d'images.

## Fonctionnalités

- **CLI Interactive** : Utilisation de `typer` et `rich` pour une interface terminal esthétique et fonctionnelle.
- **Mode Chat** : Une boucle interactive (`python main.py chat`) permettant de discuter avec l'agent.
- **Gestion de Session** : Attribution automatique d'un `session-id` et d'un `user-id` (UUIDv4) pour chaque exécution.
- **Commandes Spéciales** :
  - `session-id` : Affiche l'ID de la session actuelle dans le chat.
  - `user-id` : Affiche l'ID de l'utilisateur actuel dans le chat.
- **Support Multimodal (En cours)** : Commande `chat-with-image` préparée pour l'intégration de capacités d'analyse d'images.

## Installation

```bash
# Activer l'environnement virtuel (si applicable)
# venv\Scripts\activate

# Installer les dépendances
pip install typer rich
```

## Utilisation

### Lancer le chat
```bash
python main.py chat
```

### Autres commandes
- `python main.py hello [NOM]` : Une commande de test simple.
- `python main.py session-id` : Affiche l'ID de session directement.
- `python main.py chat-with-image` : Lance le mode chat multimodal.

## Développement
Le projet utilise :
- `typer` pour la gestion des commandes CLI.
- `rich` pour le formatage du texte dans le terminal.
- `uuid` pour l'identification unique.
