# GamaEngine

**Gama** is a simple 2D game engine build around [Pygame](https://www.pygame.org/docs/). Inspired by [Scratch](https://scratch.mit.edu/).

## Development

### Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Minkx1/gama-engine.git
   cd gama-engine

2. Create and activate a virtual environment:
  
    - Linux / macOS:

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

    - Windows (PowerShell):

    ```PowerShell
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    ```

3. Install the package in editable mode with development dependencies:

```bash
pip install -e ".[dev]"
```

### Running the Demo

```bash
python tests/main.py
```

## License

This project is licensed under the [MIT License](LICENSE)
