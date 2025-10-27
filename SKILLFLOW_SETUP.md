# SkillFlow Automation Assistant - Complete Setup Guide

## ✅ What's Been Installed

Your SkillFlow Automation Assistant now includes:

### Core Components
- **PocketFlow Engine** - Async workflow orchestration system
- **SkillFlow Nodes** - Specialized nodes for automation, learning, and discovery
- **LLM Client** - Unified interface for OpenAI, Anthropic, and Thesys C1
- **Interactive CLI** - Menu-driven interface for all workflows

### Key Features
1. **Automation Discovery** - Identify automation opportunities in workflows
2. **Code Generation** - Generate Python automation code with explanations
3. **Skill Assessment** - Evaluate automation skills and identify gaps
4. **Multi-LLM Support** - Works with OpenAI, Anthropic Claude, and Thesys C1

## 🚀 Quick Start

### 1. Configure Your API Keys

Edit `.env` file and add your API keys:

```bash
# OpenAI (required for basic functionality)
OPENAI_API_KEY=sk-your-key-here

# Optional: Anthropic Claude
ANTHROPIC_API_KEY=your-anthropic-key

# Optional: Thesys C1
THESYS_API_KEY=your-thesys-key
THESYS_BASE_URL=https://api.thesys.dev/v1/embed
```

### 2. Activate Virtual Environment

```bash
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows
```

### 3. Run the Application

```bash
python main.py
```

You'll see an interactive menu:
```
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║        SkillFlow Automation Assistant                    ║
║                                                           ║
║        Discover automation opportunities                 ║
║        Generate automation code                          ║
║        Assess skills and learn                           ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

Select a workflow:
1. Discovery - Find automation opportunities
2. Automation - Generate automation code
3. Learning - Assess skills and get learning path
4. Exit
```

## 📁 Project Structure

```
skillflow-automation-assistant/
├── pocketflow_core/
│   ├── __init__.py
│   └── pocketflow.py              # Core workflow engine
│
├── nodes/
│   ├── __init__.py
│   ├── base_node.py               # Base node classes
│   └── skillflow_nodes.py          # SkillFlow-specific nodes
│       ├── ConversationInputNode
│       ├── IntentClassifierNode
│       ├── ProcessAnalysisNode
│       ├── CodeGenerationNode
│       └── SkillAssessmentNode
│
├── flows/
│   ├── __init__.py
│   ├── example_flow.py            # Example workflows
│   └── skillflow_workflows.py      # SkillFlow workflows
│       ├── create_discovery_flow()
│       ├── create_automation_flow()
│       └── create_learning_flow()
│
├── utils/
│   ├── __init__.py
│   ├── helpers.py                 # Utility functions
│   └── llm_client.py              # LLM client
│       ├── LLMClient class
│       ├── get_client()
│       └── chat()
│
├── main.py                        # CLI entry point
├── test_workflow.py               # Basic tests
├── test_skillflow.py              # SkillFlow tests
├── requirements.txt               # Dependencies
├── .env.example                   # Environment template
├── .env                           # Your configuration
└── README.md                      # Documentation
```

## 🔧 Using Each Workflow

### 1. Discovery Workflow

Find automation opportunities in your processes:

```
Enter choice (1-4): 1

Describe your workflow: I spend 2 hours daily on data entry, 
4 hours weekly on report generation, and 1 hour monthly on 
email distribution.

⏳ Analyzing workflow...

✅ Found 3 automation opportunities:

1. Data Entry
   Frequency: daily
   Time: 120 min
   Score: 8.0
   ROI: 4.0:1

2. Report Generation
   Frequency: weekly
   Time: 240 min
   Score: 7.0
   ROI: 16.0:1

3. Email Distribution
   Frequency: monthly
   Time: 60 min
   Score: 5.0
   ROI: 2.0:1
```

### 2. Automation Workflow

Generate Python code for automation:

```
Enter choice (1-4): 2

What do you want to automate? Read CSV files and send emails
Your skill level (beginner/intermediate/advanced): intermediate

⏳ Generating code...

✅ Code generated:

```python
import pandas as pd
import smtplib
from email.mime.text import MIMEText

# DISTINCTION: Use context managers for resource safety
with open('data.csv') as f:
    df = pd.read_csv(f)
    
# DISTINCTION: Batch operations for efficiency
for index, row in df.iterrows():
    send_email(row['email'], row['message'])
```

📖 Explanation:
This code reads a CSV file and sends emails to each recipient...

🎯 Key Distinctions:
   • Use context managers for resource safety
   • Batch operations for efficiency
```

### 3. Learning Workflow

Assess your automation skills:

```
Enter choice (1-4): 3

Tell me about your automation experience: I know Python basics,
have written some scripts, but haven't used async or APIs much.

⏳ Assessing skills...

✅ Assessment complete:

Overall Level: INTERMEDIATE

Strengths:
   ✓ Python fundamentals
   ✓ Script writing
   ✓ Problem solving

Areas to develop:
   → Async programming
   → API integration
   → Error handling patterns

Recommended focus:
   • Learn asyncio and async/await
   • Study REST API integration
   • Master exception handling
```

## 🧪 Testing

### Run All Tests

```bash
# Test basic PocketFlow functionality
python test_workflow.py

# Test SkillFlow integration
python test_skillflow.py
```

### Expected Output

```
============================================================
SKILLFLOW WORKFLOW TESTS
============================================================

[TEST 1] Discovery Flow
✓ Created discovery flow: Automation Discovery Flow
  Nodes: 4
  Connections: 3

[TEST 2] Automation Flow
✓ Created automation flow: Code Generation Flow
  Nodes: 3
  Connections: 2

[TEST 3] Learning Flow
✓ Created learning flow: Skill Assessment Flow
  Nodes: 3
  Connections: 2

[TEST 4] LLM Client
✓ LLM Client initialized
  Provider: openai
  Model: gpt-4-turbo-preview

[TEST 5] SkillFlow Nodes
✓ All SkillFlow nodes imported successfully
```

## 🔌 Using the LLM Client Directly

```python
from utils.llm_client import get_client

# Get default client (OpenAI)
client = get_client()

# Or specify provider
client = get_client(provider="anthropic")

# Send a chat message
response = client.chat([
    {"role": "system", "content": "You are helpful."},
    {"role": "user", "content": "Hello!"}
])

print(response["content"])

# Extract JSON from response
json_data = client.extract_json(response["content"])
```

## 📦 Dependencies

Core dependencies installed:
- `openai` - OpenAI API client
- `anthropic` - Anthropic Claude API
- `python-dotenv` - Environment variable management
- `pydantic` - Data validation
- `fastapi` - Web framework (for future REST API)
- `uvicorn` - ASGI server
- `chromadb` - Vector database (for future embeddings)
- `pytest` - Testing framework

## 🚨 Troubleshooting

### "OPENAI_API_KEY not found"
- Make sure you've added your API key to `.env`
- Check that `.env` is in the project root directory
- Restart the application after updating `.env`

### "Anthropic package not installed"
- Run: `pip install anthropic`
- Or: `pip install -r requirements.txt`

### Import errors
- Make sure virtual environment is activated
- Run: `pip install -r requirements.txt`
- Check that all files are in correct directories

## 🎯 Next Steps

1. **Add Your API Key** - Update `.env` with your OpenAI key
2. **Try Each Workflow** - Run `python main.py` and test all three
3. **Customize Nodes** - Modify `nodes/skillflow_nodes.py` for your needs
4. **Build REST API** - Create `api.py` with FastAPI endpoints
5. **Deploy** - Use Docker or cloud platform of choice

## 📚 Architecture Overview

```
User Input
    ↓
[ConversationInputNode] - Validates input
    ↓
[IntentClassifierNode] - Determines intent
    ↓
Based on intent:
├─→ [ProcessAnalysisNode] - For discovery
├─→ [CodeGenerationNode] - For automation
└─→ [SkillAssessmentNode] - For learning
    ↓
[OutputNode] - Formats results
    ↓
Display to User
```

## 🔐 Security Notes

- Never commit `.env` file with real API keys
- Use environment variables for sensitive data
- Rotate API keys regularly
- Use `.env.example` as template for team members

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the code comments in relevant files
3. Check API provider documentation
4. Review git commit history for context

## 🎉 You're All Set!

Your SkillFlow Automation Assistant is ready to use. Start with:

```bash
python main.py
```

Enjoy automating! 🚀

