# SkillFlow Automation Assistant

A powerful automation assistant that helps users build and execute complex workflows through an intuitive interface.

## Features

- Visual workflow builder
- Node-based automation system
- Integration with multiple APIs
- Real-time execution monitoring
- Extensible plugin architecture

## Quick Start

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/skillflow-automation-assistant.git
cd skillflow-automation-assistant
```

2. Create and activate virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Configure API keys
```bash
cp .env.example .env
# Edit .env with your API keys
```

5. Run the application
```bash
python main.py
```

## Project Structure

```
skillflow-automation-assistant/
├── pocketflow_core/          # Core workflow engine
│   └── pocketflow.py
├── nodes/                    # Node implementations
├── flows/                    # Flow definitions
├── utils/                    # Utility functions
├── main.py                   # Entry point
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variables template
└── README.md                 # This file
```

## Configuration

Create a `.env` file based on `.env.example`:

```
OPENAI_API_KEY=your_key_here
THESYS_API_KEY=your_key_here
```

## Development

### Running Tests
```bash
pytest
```

### Building Documentation
```bash
make docs
```

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

