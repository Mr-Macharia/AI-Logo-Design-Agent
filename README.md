# 🎨 AI Logo Design Agent - Brand Identity Automation

An intelligent multi-agent system built with CrewAI that automates the end-to-end logo design process, from brand research to final design delivery. This project demonstrates the power of AI agent collaboration in creative workflows.

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![CrewAI](https://img.shields.io/badge/CrewAI-1.6.0-orange.svg)](https://crewai.com)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 🌟 Overview

This project showcases an autonomous AI agent system that designs professional brand logos through a structured multi-agent workflow. Using CrewAI's agent orchestration framework, the system simulates a real design agency with specialized roles collaborating to deliver comprehensive brand identity solutions.

**Featured Case Study:** PANAWA Enterprises Ltd - A safety equipment and protective gear company requiring a dual-logo system representing both industrial protection and eco-sustainability.

## ✨ Features

- **Multi-Agent Collaboration**: 5 specialized AI agents working in sequence
- **Automated Research**: Web scraping and brand analysis tools
- **Creative Reasoning**: GPT-4 powered design ideation
- **Quality Assurance**: Built-in review and revision cycles
- **Complete Design Documentation**: Research reports, design guidelines, and final specifications
- **RAG Integration**: Context-aware design using brand knowledge base

## 🏗️ Architecture

### Agent Roles

1. **Brand Researcher** 🔍
   - Conducts market research and competitive analysis
   - Extracts brand essence and positioning
   - Tools: Web search, content extraction, RAG retrieval

2. **Concept Designer** 💡
   - Generates creative logo concepts
   - Develops symbolic frameworks
   - Uses advanced reasoning for design ideation

3. **Visual Identity Specialist** 🎨
   - Defines color palettes and typography
   - Creates comprehensive brand guidelines
   - Ensures visual consistency

4. **Brand Logo Designer** ✏️
   - Produces detailed logo specifications
   - Refines visual elements
   - Integrates all design components

5. **Logo Quality Reviewer** ✅
   - Evaluates design quality and scalability
   - Provides feedback for revisions
   - Ensures technical excellence

### Workflow Process

```
Brand Research → Concept Design → Visual Identity → Logo Design → Quality Review → Final Revision
```

## 📂 Project Structure

```
logo_design/
├── src/logo_design/
│   ├── crew.py              # Agent and task definitions
│   ├── main.py              # Entry point
│   ├── config/
│   │   ├── agents.yaml      # Agent configurations
│   │   └── tasks.yaml       # Task definitions
│   └── tools/
│       ├── custom_tool.py   # RAG tool for brand knowledge
│       └── research_tool.py # Web research capabilities
├── knowledge/
│   └── brand_information.txt # Brand context for RAG
├── results/
│   ├── brand_research_report.txt
│   ├── concept_design_recommendation.txt
│   ├── visual_identity_guidelines.txt
│   ├── brand_logo_design_description.txt
│   ├── logo_quality_review_report.txt
│   └── final_brand_logo_design.txt
├── pyproject.toml
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 - 3.13
- OpenAI API key or Azure OpenAI endpoint
- UV package manager (recommended)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-logo-design-agent.git
cd ai-logo-design-agent
```

2. **Install UV package manager**
```bash
pip install uv
```

3. **Install dependencies**
```bash
crewai install
```

4. **Configure environment variables**
```bash
cp .env.example .env
# Add your API keys to .env
```

Required environment variables:
```env
OPENAI_API_KEY=your_openai_key
AZURE_OPENAI_ENDPOINT=your_azure_endpoint  # If using Azure
AZURE_OPENAI_API_KEY=your_azure_key
TAVILY_API_KEY=your_tavily_key  # For web search
```

### Usage

**Run the logo design crew:**
```bash
crewai run
```

**Or use the Python script directly:**
```bash
python src/logo_design/main.py
```

**Provide brand information:**
- Place your brand details in `knowledge/brand_information.txt`
- Or provide inputs when prompted

**Access results:**
All design deliverables will be saved in the `results/` directory.

## 📊 Sample Output

### PANAWA Enterprises Ltd - Final Logo Design

The system generated a comprehensive dual-logo brand system:

#### **Primary Logo: "Shield of Smart Safety"**
- **Design**: Geometric shield with hexagonal patterns
- **Symbolism**: Protection, smart connectivity, technological precision
- **Colors**: Deep Navy Blue (#0A1F44), Electric Yellow (#FFD300), Silver Gray (#C4C4C4)
- **Typography**: Montserrat Bold
- **Tagline**: *Protect. Perform. Personalize.*

#### **Secondary Logo: "Eco-Armor"**
- **Design**: Stylized leaf merging with helmet silhouette
- **Symbolism**: Sustainability meets protection
- **Colors**: Forest Green (#2E7D32), Charcoal Gray (#4A4A4A), Soft White (#F5F5F5)

[View complete design documentation →](results/final_brand_logo_design.txt)

## 🛠️ Customization

### Modify Agents
Edit `src/logo_design/config/agents.yaml` to customize:
- Agent roles and responsibilities
- Goal statements
- Background stories
- Tool assignments

### Modify Tasks
Edit `src/logo_design/config/tasks.yaml` to customize:
- Task descriptions
- Expected outputs
- Context dependencies
- File output paths

### Add Custom Tools
Create new tools in `src/logo_design/tools/` and register them in `src/logo_design/crew.py`

### Adjust AI Models
Modify LLM configuration in `src/logo_design/crew.py`:
```python
llm_creative = LLM(
    model="azure/gpt-4",  # or "gpt-4", "claude-3-opus", etc.
    temperature=0.5
)
```

## 🔧 Technologies Used

- **[CrewAI](https://crewai.com)** - Multi-agent orchestration framework
- **[LiteLLM](https://litellm.ai)** - Unified LLM API interface
- **[Tavily](https://tavily.com)** - AI-powered web search
- **Python 3.10+** - Core programming language
- **Azure OpenAI / OpenAI GPT-4** - Language models

## 📈 Future Enhancements

- [ ] Image generation integration (DALL-E, Midjourney API)
- [ ] Interactive web UI for brand input
- [ ] Export to design file formats (SVG, AI, Figma)
- [ ] Multi-language support
- [ ] Brand voice analysis from social media
- [ ] A/B testing recommendations
- [ ] Trademark similarity checking

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [CrewAI](https://crewai.com) framework
- Powered by OpenAI GPT-4 and Azure OpenAI
- Web research by Tavily API
- Inspired by modern design agency workflows

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter) - your.email@example.com

Project Link: [https://github.com/yourusername/ai-logo-design-agent](https://github.com/yourusername/ai-logo-design-agent)

---

**⭐ If you found this project helpful, please consider giving it a star!**
