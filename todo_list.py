#!/usr/bin/env python3
"""
To-Do List Application
A simple terminal-based task management application
"""

import json
import os
import datetime
from typing import List, Dict, Any

# File to save tasks
TASKS_FILE = "tasks.json"

def load_tasks() -> List[Dict[str, Any]]:
    """
    Load tasks from a JSON file.
    If the file doesn't exist, return an empty list.
    """
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            print("Error reading tasks file. Starting with empty task list.")
            return []
    return []

def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    """
    Save tasks to a JSON file.
    """
    try:
        with open(TASKS_FILE, 'w') as file:
            json.dump(tasks, file, indent=2)
    except IOError:
        print("Error: Could not save tasks to file.")

def display_menu() -> None:
    """
    Display the main menu options to the user.
    """
    print("\n" + "="*50)
    print("           TO-DO LIST APPLICATION")
    print("="*50)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")
    print("="*50)

def get_user_choice() -> int:
    """
    Get and validate user's menu choice.
    Returns a valid integer between 1 and 5.
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-5): "))
            if 1 <= choice <= 5:
                return choice
            else:
                print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def add_task(tasks: List[Dict[str, Any]]) -> None:
    """
    Add a new task to the task list.
    """
    print("\n--- ADD NEW TASK ---")
    task_description = input("Enter task description: ").strip()
    
    if not task_description:
        print("Task description cannot be empty!")
        return
    
    # Get current date and time
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Create new task dictionary
    new_task = {
        "id": len(tasks) + 1,  # Simple ID assignment
        "description": task_description,
        "status": "Pending",
        "created_date": current_time,
        "completed_date": None
    }
    
    tasks.append(new_task)
    print(f"Task '{task_description}' added successfully!")

def display_tasks(tasks: List[Dict[str, Any]]) -> None:
    """
    Display all tasks in a formatted way.
    """
    if not tasks:
        print("\nNo tasks found. Your task list is empty!")
        return
    
    print("\n--- ALL TASKS ---")
    print(f"{'ID':<4} {'Status':<12} {'Description':<30} {'Created':<20}")
    print("-" * 70)
    
    for task in tasks:
        status = "✓ Completed" if task["status"] == "Completed" else "✗ Pending"
        print(f"{task['id']:<4} {status:<12} {task['description']:<30} {task['created_date']:<20}")

def display_separate_tasks(tasks: List[Dict[str, Any]]) -> None:
    """
    Display completed and pending tasks separately.
    """
    if not tasks:
        print("\nNo tasks found. Your task list is empty!")
        return
    
    pending_tasks = [task for task in tasks if task["status"] == "Pending"]
    completed_tasks = [task for task in tasks if task["status"] == "Completed"]
    
    print("\n--- PENDING TASKS ---")
    if pending_tasks:
        print(f"{'ID':<4} {'Description':<30} {'Created':<20}")
        print("-" * 60)
        for task in pending_tasks:
            print(f"{task['id']:<4} {task['description']:<30} {task['created_date']:<20}")
    else:
        print("No pending tasks!")
    
    print("\n--- COMPLETED TASKS ---")
    if completed_tasks:
        print(f"{'ID':<4} {'Description':<30} {'Completed':<20}")
        print("-" * 60)
        for task in completed_tasks:
            completed_date = task['completed_date'] if task['completed_date'] else "Not specified"
            print(f"{task['id']:<4} {task['description']:<30} {completed_date:<20}")
    else:
        print("No completed tasks!")

def mark_task_completed(tasks: List[Dict[str, Any]]) -> None:
    """
    Mark a task as completed.
    """
    if not tasks:
        print("\nNo tasks found. Nothing to mark as completed!")
        return
    
    print("\n--- MARK TASK AS COMPLETED ---")
    display_tasks(tasks)
    
    try:
        task_id = int(input("\nEnter the ID of the task to mark as completed: "))
        
        # Find the task with the given ID
        for task in tasks:
            if task["id"] == task_id:
                if task["status"] == "Completed":
                    print(f"Task '{task['description']}' is already completed!")
                    return
                
                # Mark as completed and set completion date
                task["status"] = "Completed"
                task["completed_date"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"Task '{task['description']}' marked as completed!")
                return
        
        print(f"Task with ID {task_id} not found!")
        
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")

def delete_task(tasks: List[Dict[str, Any]]) -> None:
    """
    Delete a task from the task list.
    """
    if not tasks:
        print("\nNo tasks found. Nothing to delete!")
        return
    
    print("\n--- DELETE TASK ---")
    display_tasks(tasks)
    
    try:
        task_id = int(input("\nEnter the ID of the task to delete: "))
        
        # Find and remove the task with the given ID
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                removed_task = tasks.pop(i)
                print(f"Task '{removed_task['description']}' deleted successfully!")
                
                # Reassign IDs to maintain sequential numbering
                for j, remaining_task in enumerate(tasks):
                    remaining_task["id"] = j + 1
                
                return
        
        print(f"Task with ID {task_id} not found!")
        
    except ValueError:
        print("Invalid input. Please enter a valid task ID.")

def main() -> None:
    """
    Main function to run the To-Do List application.
    """
    print("Welcome to the To-Do List Application!")
    
    # Load existing tasks from file
    tasks = load_tasks()
    
    if tasks:
        print(f"Loaded {len(tasks)} existing tasks from file.")
    
    # Main application loop
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            add_task(tasks)
            save_tasks(tasks)  # Save after adding
        elif choice == 2:
            print("\nChoose display option:")
            print("1. All tasks together")
            print("2. Separate completed and pending tasks")
            try:
                display_choice = int(input("Enter your choice (1 or 2): "))
                if display_choice == 1:
                    display_tasks(tasks)
                elif display_choice == 2:
                    display_separate_tasks(tasks)
                else:
                    print("Invalid choice. Showing all tasks together.")
                    display_tasks(tasks)
            except ValueError:
                print("Invalid input. Showing all tasks together.")
                display_tasks(tasks)
        elif choice == 3:
            mark_task_completed(tasks)
            save_tasks(tasks)  # Save after updating
        elif choice == 4:
            delete_task(tasks)
            save_tasks(tasks)  # Save after deleting
        elif choice == 5:
            print("\nThank you for using the To-Do List Application!")
            print("Your tasks have been saved to 'tasks.json'.")
            break

if __name__ == "__main__":
    main()