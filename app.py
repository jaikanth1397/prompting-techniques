from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import importlib

console = Console()

EXAMPLES = {
    "1": "prompt_techniques.zero_shot",
    "2": "prompt_techniques.one_shot",
    "3": "prompt_techniques.few_shot",
    "4": "prompt_techniques.multi_shot",
    "5": "prompt_techniques.chain_of_thought",
    "6": "prompt_techniques.zero_shot_cot",
    "7": "prompt_techniques.system_user_assistant_roles",
    "8": "prompt_techniques.prompt_structuring_basics",
    "9": "prompt_techniques.prompt_reuse_versioning",
    "10": "prompt_techniques.json_prompting_structured_outputs",
    "11": "prompt_techniques.prompt_design_patterns",
    "12": "prompt_techniques.prompt_tuning_vs_instruction_tuning",
}


def show_menu():
    console.print(
        Panel.fit(
            "[bold green]Prompt Engineering Playground[/bold green]\n"
            "Career & Productivity Edition",
            border_style="green"
        )
    )

    table = Table(title="Choose a Prompting Topic", show_lines=True)
    table.add_column("Option", style="bold cyan")
    table.add_column("Topic", style="white")

    table.add_row("1", "Zero-Shot Prompting")
    table.add_row("2", "One-Shot Prompting")
    table.add_row("3", "Few-Shot Prompting")
    table.add_row("4", "Multi-Shot Prompting")
    table.add_row("5", "Chain-of-Thought Prompting")
    table.add_row("6", "Zero-Shot CoT")
    table.add_row("7", "System / User / Assistant Roles")
    table.add_row("8", "Prompt Structuring Basics")
    table.add_row("9", "Prompt Reuse & Versioning")
    table.add_row("10", "JSON Prompting for Structured Outputs")
    table.add_row("11", "Prompt Design Patterns")
    table.add_row("12", "Prompt Engineering vs Prompt Tuning")
    table.add_row("0", "Exit")

    console.print(table)


def main():
    while True:
        show_menu()
        choice = console.input("\n[bold yellow]Enter your choice:[/bold yellow] ").strip()

        if choice == "0":
            console.print("\n[bold green]Goodbye! Keep practicing prompts 🚀[/bold green]")
            break

        if choice in EXAMPLES:
            module = importlib.import_module(EXAMPLES[choice])
            console.print("\n" + "=" * 80 + "\n")
            module.run()
            console.print("\n" + "=" * 80 + "\n")
            input("Press Enter to return to menu...")
        else:
            console.print("[bold red]Invalid choice. Please try again.[/bold red]\n")


if __name__ == "__main__":
    main()