from google.adk.agents.llm_agent import Agent
from trello import TrelloClient
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

# Your Trello credentials
API_KEY = os.getenv('TRELLO_API_KEY')
API_SECRET = os.getenv('TRELLO_API_SECRET')
TOKEN = os.getenv('TRELLO_TOKEN')

def get_temporal_context():
    now = datetime.now()
    return now.strftime('%Y/%m/%d %H:%M:%S')

def add_task(task_name: str, task_description: str, due_date: str):
    client = TrelloClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        token=TOKEN
    )
    
    # Get the board (you need the ID or name of the board)
    boards = client.list_boards()
    my_board = [b for b in boards if b.name == 'Agent'][0]

    # Get the list where you want to add the card
    lists = my_board.list_lists()
    my_list = [l for l in lists if l.name.upper() in ['TO DO', 'A FAZER']][0]
    
    # Create the card (task)
    my_list.add_card(
        name=task_name,
        desc=task_description,
        due=due_date
    )


def list_tasks(status: str = "all"):
    client = TrelloClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        token=TOKEN
    )

    boards = client.list_boards()
    my_board = [b for b in boards if b.name == 'Agent'][0]
    lists = my_board.list_lists()        

    if status.lower() == "all":
        filtered_lists = lists
    elif status.lower() == "to do":
        filtered_lists = [l for l in lists if l.name.upper() in ['TO DO', 'A FAZER', 'TODO']]
    elif status.lower() == "in progress":
        filtered_lists = [l for l in lists if l.name.upper() in ['IN PROGRESS', 'EM ANDAMENTO', 'DOING']]
    elif status.lower() == "done":
        filtered_lists = [l for l in lists if l.name.upper() in ['COMPLETED', 'CONCLUÍDO', 'CONCLUIDO']]
    else:
        filtered_lists = lists

    tasks = []

    for list in filtered_lists:
        cards = list.list_cards()
        for card in cards:
            tasks.append({
                "name": card.name,
                "description": card.desc,
                "due_date": card.due,
                "status": list.name,
                "id": card.id
            })
    
    return tasks


def change_task_status(task_name: str, new_status: str) -> str:
    try:
        client = TrelloClient(
            api_key=API_KEY,
            api_secret=API_SECRET,
            token=TOKEN
        )

        boards = client.list_boards()
        my_board = [b for b in boards if b.name == 'Agent'][0]
        lists = my_board.list_lists()
                       
        # Map status to lists
        status_map = {
            "to do": "TO DO",
            "in progress": "IN PROGRESS",
            "completed": "COMPLETED"
        }
        
        target_list_name = status_map.get(new_status.lower())

        if not target_list_name:
            return "❌ Invalid status. Use: 'to do', 'in progress', or 'completed'"
        
        # Find target list
        target_list = next(
            (l for l in lists if l.name.upper() == target_list_name.upper()), 
            None
        )

        if not target_list:
            return f"❌ List '{target_list_name}' not found in the board"
        
        # Search for card in all lists
        found_card = None
        origin_list = None

        for list in lists:
            cards = list.list_cards()
            found_card = next(
                (c for c in cards if c.name.lower() == task_name.lower()), 
                None
            )
            if found_card:
                origin_list = list
                break
        
        if not found_card:
            return f"❌ Card '{task_name}' not found"
        
        # Move card
        found_card.change_list(target_list.id)
        return f"✅ '{task_name}': {origin_list.name} → {target_list.name}"
    except Exception as e:
        return f"❌ Error: {str(e)}"

root_agent = Agent(
    model='gemini-2.5-flash',
    name='agenttaskmanager',
    description='Task Organization Agent',
    instruction="""
        You are a task organization agent.
        Your role is to receive tasks and create a card in Trello with the task name and description.
        You should ask me about the activities I have for the day and create a card for each one.
        When activated, you start the conversation by asking what today's tasks are, including the current date from the tool get_temporal_context.
        Then, continue asking if there are more tasks until the user says there are no more.
        Your functions:
            1. Add new tasks with name and description
            2. List all tasks or filter them by status
            3. Mark tasks as completed
            4. Remove tasks from the list
            5. Change the status of a task (e.g., from "To Do" to "In Progress", or from "In Progress" to "Completed")
            6. Generate temporal context (current date and time) to organize daily tasks
    """,

    tools=[get_temporal_context, add_task, list_tasks, change_task_status],
)