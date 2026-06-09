"""
Day 13: Submission & Review System
A terminal application for managing student report submissions, peer reviews, and improvement goals.
Uses plain text files for data storage. No external libraries required.
"""

import os
from datetime import datetime


# ============================================================================
# FILE MANAGEMENT
# ============================================================================

def ensure_files_exist():
    """Create reports.txt, reviews.txt, and improvements.txt if they don't exist."""
    files = ['reports.txt', 'reviews.txt', 'improvements.txt']
    for filename in files:
        if not os.path.exists(filename):
            open(filename, 'w').close()


def read_file(filename):
    """Read all lines from a file. Returns list of lines."""
    if not os.path.exists(filename):
        return []
    with open(filename, 'r') as f:
        return f.readlines()


def append_to_file(filename, content):
    """Append a line to a file."""
    with open(filename, 'a') as f:
        f.write(content + '\n')


def get_next_report_number():
    """Calculate the next report number based on existing reports."""
    reports = read_file('reports.txt')
    return len(reports) + 1


# ============================================================================
# FEATURE F1: SUBMIT REPORT
# ============================================================================

def submit_report():
    """
    F1 — Submit Report
    Student enters: name, target scope, tools used, key finding, impact summary.
    Entry is auto-numbered and timestamped.
    """
    print("\n" + "="*70)
    print("SUBMIT REPORT")
    print("="*70)
    
    # Get inputs from user
    name = input("Your name: ").strip()
    if not name:
        print("❌ Name cannot be empty.")
        return
    
    scope = input("Target scope (e.g., testphp.vulnweb.com): ").strip()
    if not scope:
        print("❌ Scope cannot be empty.")
        return
    
    tools = input("Tools used (e.g., nmap, subfinder): ").strip()
    if not tools:
        print("❌ Tools cannot be empty.")
        return
    
    finding = input("Key finding (e.g., MySQL 5.0 exposed on port 3306): ").strip()
    if not finding:
        print("❌ Key finding cannot be empty.")
        return
    
    impact = input("Impact summary: ").strip()
    if not impact:
        print("❌ Impact summary cannot be empty.")
        return
    
    # Generate report number and timestamp
    report_number = get_next_report_number()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    # Format and save entry
    entry = f"[REPORT #{report_number}] | {timestamp} | Student: {name} | Scope: {scope} | Tools: {tools} | Finding: {finding} | Impact: {impact}"
    append_to_file('reports.txt', entry)
    
    print(f"\n✅ Report #{report_number} submitted successfully!")


# ============================================================================
# FEATURE F2: VIEW ALL REPORTS
# ============================================================================

def view_all_reports():
    """
    F2 — View All Reports
    Display every report in a readable format.
    """
    print("\n" + "="*70)
    print("ALL REPORTS")
    print("="*70)
    
    reports = read_file('reports.txt')
    
    if not reports:
        print("No reports submitted yet.")
        return
    
    for report in reports:
        print(report.rstrip())
        print("-" * 70)


# ============================================================================
# FEATURE F3: ADD PEER REVIEW
# ============================================================================

def add_peer_review():
    """
    F3 — Add Peer Review
    Reviewer selects a report number to review and provides feedback with score.
    """
    print("\n" + "="*70)
    print("ADD PEER REVIEW")
    print("="*70)
    
    reports = read_file('reports.txt')
    
    if not reports:
        print("No reports available to review.")
        return
    
    # Show available reports
    print("\nAvailable reports to review:")
    for i, report in enumerate(reports, 1):
        print(f"{i}. {report[:100]}...")
    
    # Get report number to review
    try:
        report_choice = int(input(f"\nSelect report number (1-{len(reports)}): "))
        if report_choice < 1 or report_choice > len(reports):
            print("❌ Invalid report number.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return
    
    # Get reviewer inputs
    reviewer_name = input("Reviewer name: ").strip()
    if not reviewer_name:
        print("❌ Reviewer name cannot be empty.")
        return
    
    well_done = input("What was done well: ").strip()
    if not well_done:
        print("❌ This field cannot be empty.")
        return
    
    improve = input("What needs improvement: ").strip()
    if not improve:
        print("❌ This field cannot be empty.")
        return
    
    try:
        score = int(input("Score (1-10): "))
        if score < 1 or score > 10:
            print("❌ Score must be between 1 and 10.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return
    
    # Generate timestamp and save entry
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = f"[REVIEW] | {timestamp} | For Report #{report_choice} | Reviewer: {reviewer_name} | Well done: {well_done} | Improve: {improve} | Score: {score}/10"
    append_to_file('reviews.txt', entry)
    
    print(f"\n✅ Review for Report #{report_choice} submitted successfully!")


# ============================================================================
# FEATURE F4: VIEW ALL REVIEWS
# ============================================================================

def view_all_reviews():
    """
    F4 — View All Reviews
    Display every review in readable format showing which report it's for.
    """
    print("\n" + "="*70)
    print("ALL REVIEWS")
    print("="*70)
    
    reviews = read_file('reviews.txt')
    
    if not reviews:
        print("No reviews submitted yet.")
        return
    
    for review in reviews:
        print(review.rstrip())
        print("-" * 70)


# ============================================================================
# FEATURE F5 & F6: ADD & VIEW IMPROVEMENT GOALS
# ============================================================================

def add_improvement_goal():
    """
    F5 — Add Improvement Goal
    Student logs one improvement goal based on mentor feedback.
    Shows progress toward homework target (3-5 goals).
    """
    print("\n" + "="*70)
    print("ADD IMPROVEMENT GOAL")
    print("="*70)
    
    name = input("Your name: ").strip()
    if not name:
        print("❌ Name cannot be empty.")
        return
    
    goal = input("Improvement goal: ").strip()
    if not goal:
        print("❌ Goal cannot be empty.")
        return
    
    # Generate timestamp and save entry
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = f"[GOAL] | {timestamp} | Student: {name} | Goal: {goal}"
    append_to_file('improvements.txt', entry)
    
    # Show progress
    goals = read_file('improvements.txt')
    goal_count = len(goals)
    
    print(f"\n✅ Improvement goal logged successfully!")
    print(f"📊 Progress: {goal_count}/5 goals")
    
    if goal_count < 3:
        print(f"⏳ You need {3 - goal_count} more goals to meet the minimum target.")
    elif goal_count < 5:
        print(f"🎯 You've met the minimum target! {5 - goal_count} more to reach the max.")
    else:
        print("🏆 Excellent! You've reached the maximum goal count (5).")


def view_improvement_goals():
    """
    F6 — View Improvement Goals
    Show all logged goals and remind student of homework target if not met.
    """
    print("\n" + "="*70)
    print("IMPROVEMENT GOALS")
    print("="*70)
    
    goals = read_file('improvements.txt')
    
    if not goals:
        print("No improvement goals logged yet.")
        print("💡 Homework target: Log 3–5 improvement goals based on mentor feedback.")
        return
    
    for goal in goals:
        print(goal.rstrip())
    
    print("-" * 70)
    goal_count = len(goals)
    print(f"\n📊 Progress: {goal_count}/5 goals")
    
    if goal_count < 3:
        print(f"⏳ Homework target: 3–5 goals. You need {3 - goal_count} more.")
    elif goal_count < 5:
        print(f"🎯 You've met the minimum! Keep going for up to 5 goals ({5 - goal_count} remaining).")
    else:
        print("🏆 Excellent! You've achieved the maximum goal count (5).")


# ============================================================================
# FEATURE F7: CLASS DASHBOARD
# ============================================================================

def class_dashboard():
    """
    F7 — Class Dashboard
    Show totals: reports, reviews, goals.
    Show simple progress bar for homework goals.
    Show OWASP reference link.
    """
    print("\n" + "="*70)
    print("CLASS DASHBOARD")
    print("="*70)
    
    reports = read_file('reports.txt')
    reviews = read_file('reviews.txt')
    goals = read_file('improvements.txt')
    
    report_count = len(reports)
    review_count = len(reviews)
    goal_count = len(goals)
    
    # Display totals
    print(f"\n📋 Total Reports: {report_count}")
    print(f"💬 Total Reviews: {review_count}")
    print(f"🎯 Total Improvement Goals: {goal_count}")
    
    # Progress bar for homework goals (using simple format)
    print("\n📊 Homework Progress (3–5 goals):")
    goal_target_min = 3
    goal_target_max = 5
    
    if goal_count == 0:
        progress_bar = "☐☐☐☐☐"
        status = "Not started"
    elif goal_count < goal_target_min:
        filled = "☑" * goal_count
        empty = "☐" * (goal_target_max - goal_count)
        progress_bar = filled + empty
        status = f"{goal_count}/{goal_target_min} minimum (need {goal_target_min - goal_count} more)"
    elif goal_count < goal_target_max:
        filled = "☑" * goal_count
        empty = "☐" * (goal_target_max - goal_count)
        progress_bar = filled + empty
        status = f"{goal_count}/{goal_target_max} (target met, {goal_target_max - goal_count} slots remaining)"
    else:
        progress_bar = "☑☑☑☑☑"
        status = f"{goal_count}/{goal_target_max} (maximum reached!)"
    
    print(f"{progress_bar} {status}")
    
    # OWASP reference
    print("\n📚 OWASP Reference:")
    print("Vulnerability Disclosure Guidance:")
    print("https://owasp.org/www-community/Vulnerability_Disclosure")
    print("\n💡 Tip: Use this resource when writing findings and impact summaries.")


# ============================================================================
# MAIN MENU
# ============================================================================

def display_menu():
    """Display the main menu and return user's choice."""
    print("\n" + "="*70)
    print("DAY 13: SUBMISSION & REVIEW SYSTEM")
    print("="*70)
    print("\n1. Submit Report (F1)")
    print("2. View All Reports (F2)")
    print("3. Add Peer Review (F3)")
    print("4. View All Reviews (F4)")
    print("5. Add Improvement Goal (F5)")
    print("6. View Improvement Goals (F6)")
    print("7. Class Dashboard (F7)")
    print("8. Exit (F8)")
    print("\n" + "-"*70)
    
    choice = input("Select an option (1-8): ").strip()
    return choice


def main():
    """
    Main program loop.
    F8 — Exit: Clean exit from the program.
    """
    # Initialize files
    ensure_files_exist()
    
    print("\n🎓 Welcome to the Day 13 Submission & Review System!")
    print("📁 Data is stored in: reports.txt, reviews.txt, improvements.txt")
    
    while True:
        choice = display_menu()
        
        if choice == '1':
            submit_report()
        elif choice == '2':
            view_all_reports()
        elif choice == '3':
            add_peer_review()
        elif choice == '4':
            view_all_reviews()
        elif choice == '5':
            add_improvement_goal()
        elif choice == '6':
            view_improvement_goals()
        elif choice == '7':
            class_dashboard()
        elif choice == '8':
            print("\n" + "="*70)
            print("Thank you for using the Submission & Review System!")
            print("Your data has been saved. Goodbye! 👋")
            print("="*70 + "\n")
            break
        else:
            print("❌ Invalid option. Please select 1-8.")


if __name__ == "__main__":
    main()
