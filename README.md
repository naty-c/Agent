# 🚀 Task Organization Agent with Trello

Welcome to my very first **Python project**: a smart agent that turns daily activities into interactive cards in Trello! 

This project represents not only my first steps in Python, but also my excitement in building something practical and interactive.

## ✨ Features

- **Add tasks**: create Trello cards with name, description, and due date.  
- **List tasks**: retrieve all tasks or filter them by status (`To Do`, `In Progress`, `Completed`).  
- **Update status**: move tasks between lists as they progress.  
- **Temporal context**: Automatically fetch the current date and time to organize daily activities.

## 🖼️ Demo
Here are some screenshots of the agent in action:

### Agent asking for tasks

![Agent asking for tasks](/screenshots/agent-ask.png)

### Card created in Trello

![Card created in Trello](/screenshots/trello-card.png)

### Card moved to In Progress

![Card moved to In Progress](/screenshots/trello-move.png)

### Card moved to Completed

![Card moved to Completed](/screenshots/trello-completed.png)

## ⚙️ Technical Setup
To run this project you need:
- Python 3.7+
- Trello account
- Trello API Key and Token

Steps:
1. Create a Power-Up in Trello  
2. Get your API Key  
3. Generate and authorize your Token  
4. Save credentials in `.env`  

👉 Full guide available in the original project by [Henrique Eduardo Souza](https://github.com/digitalinnovationone/agent-carbon-footprint/blob/main/agents/agent04/readme.md).

## 🛠️ Tech Stack

| Tool / Library | Purpose |
|----------------|---------|
| **Python** | Core programming language |
| **py-trello** | Trello API integration |
| **dotenv** | Secure environment variables |
| **google-adk** | Agent framework |
| **VS Code** | Development environment |

## ⚡ Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/AGENT.git
   cd AGENT
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure your `.env` file:
   ```txt
   TRELLO_API_KEY=your_api_key
   TRELLO_API_SECRET=your_api_secret
   TRELLO_TOKEN=your_token
   ```
   There is an `.env.example` ready for you. Feel free to use!

4. Run the agent:
   ```bash
   adk web
   ```

## 🤖 Credits

This project was developed during the [DIO](https://www.dio.me/bootcamp) **From Prompt to Agent Bootcamp**, inspired and guided by Henrique Eduardo Souza.  

It represents my first steps in Python and my enthusiasm in creating something that interacts with Trello in real time. It’s a mix of:

- Learning Python fundamentals
- Exploring APIs
- Structuring a real project
- And most importantly, having fun while coding! 👩🏻‍💻

## 🌟 Future Ideas

- Add **voice interaction** so I can tell the agent my tasks out loud.  
- Integrate with **Google Calendar** for automatic scheduling.  
- Create a **dashboard** to visualize progress.  

## 💡 Final Thoughts

This project is my starting point in Python. I hope it inspires other beginners to take their first step, experiment, and discover the joy of building something that actually works. 