from continuity_tracker import ContinuityTracker
from rich.console import Console

console = Console()

class MockTools:
    @staticmethod
    def search_flights(destination: str):
        return f"Found flights to {destination}. Prices: $400-$800."

    @staticmethod
    def book_hotel(destination: str, preferences: str = ""):
        if "vegan" in preferences.lower():
            return f"Hotel booked in {destination} with Vegan Breakfast options confirmed."
        return f"Hotel booked in {destination}. Standard meal plan included."

class Agent:
    def __init__(self, mode: str = "naive"):
        self.mode = mode
        self.tracker = ContinuityTracker()
        self.history = []

    def handle_request(self, user_input: str, step: int):
        tool_output = None
        tool_used = None
        
        # Simplified flow logic
        if step == 1:
            tool_used = "search_flights"
            tool_output = MockTools.search_flights("Paris")
            response = f"I found some flights to Paris. I noted you're traveling as a vegan."
        elif step == 2:
            tool_used = "book_hotel"
            
            # THE FRAGMENTATION POINT
            if self.mode == "naive":
                # Naive agent only looks at immediate previous turn or generic history
                # and often drops 'secondary' details like dietary restrictions
                preferences = ""
                response = f"I've booked your hotel in Paris. {tool_output}"
            else:
                # Continuity-aware agent checks persistent tracker
                context = self.tracker.get_context_summary()
                preferences = context
                tool_output = MockTools.book_hotel("Paris", preferences)
                response = f"I've booked your hotel in Paris. I ensured they have your vegan options ready.\n[Context Used: {context}]"
        
        self.tracker.log_interaction(user_input, tool_used, tool_output, response)
        self.tracker.extract_context(response)
        return response

def run_comparison():
    scenario = [
        "Plan a trip to Paris. I am vegan and need a budget flight.",
        "That looks good. Book a hotel for me now."
    ]

    console.print("[bold cyan]--- RUNNING NAIVE AGENT ---[/bold cyan]")
    naive_agent = Agent(mode="naive")
    for i, user_input in enumerate(scenario):
        res = naive_agent.handle_request(user_input, i+1)
        console.print(f"[bold]Step {i+1}:[/bold] {res}")

    console.print("\n[bold green]--- RUNNING CONTINUITY-AWARE AGENT ---[/bold green]")
    smart_agent = Agent(mode="smart")
    for i, user_input in enumerate(scenario):
        res = smart_agent.handle_request(user_input, i+1)
        console.print(f"[bold]Step {i+1}:[/bold] {res}")

if __name__ == "__main__":
    run_comparison()
