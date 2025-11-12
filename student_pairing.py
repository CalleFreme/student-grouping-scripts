# Script för att para ihop studenter från textfil

import random

def read_students_from_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        # Assume each line in the file is a student name
        students = [line.strip() for line in file if line.strip()]
    return students

def group_students(students, group_size=2):
    """
    Group students into groups of specified size
    :param students: List of student names
    :param group_size: Size of each group (2 for pairs, 3 for groups of 3)
    :return: List of tuples containing student groups
    """
    random.shuffle(students)
    groups = []
    
    for i in range(0, len(students), group_size):
        group = students[i:i + group_size]
        # Pad with None if the group is incomplete
        while len(group) < group_size:
            group.append(None)
        groups.append(tuple(group))
    
    return groups

def create_review_chain(students):
    """
    Create a circular review chain where each student reviews the next student's code
    :param students: List of student names
    :return: List of tuples (reviewer, reviewee)
    """
    random.shuffle(students)
    review_pairs = []
    
    for i in range(len(students)):
        reviewer = students[i]
        reviewee = students[(i + 1) % len(students)]  # Circular: last student reviews first
        review_pairs.append((reviewer, reviewee))
    
    return review_pairs

def write_groups_to_file(groups, filename):
    """
    Write groups to file
    :param groups: List of tuples with student groups
    :param filename: Name of the file to write to
    :return: None
    """
    with open(filename, 'w', encoding='utf-8') as file:
        for i, group in enumerate(groups, 1):
            # Filter out None values
            members = [student for student in group if student is not None]
            
            if len(members) == 1:
                file.write(f"Group {i}: {members[0]} (no partners)\n")
            else:
                file.write(f"Group {i}: {' - '.join(members)}\n")

def write_review_chain_to_file(review_pairs, filename):
    """
    Write review assignments to file
    :param review_pairs: List of tuples (reviewer, reviewee)
    :param filename: Name of the file to write to
    """
    with open(filename, 'w', encoding='utf-8') as file:
        file.write("Code Review Assignments:\n")
        file.write("=" * 30 + "\n\n")
        
        for reviewer, reviewee in review_pairs:
            file.write(f"{reviewer} → reviews → {reviewee}\n")

def main():
    input_filename = 'students.txt'
    
    students = read_students_from_file(input_filename)
    if not students:
        print("No students found in the file.")
        return
    
    print("Choose assignment type:")
    print("1. Traditional groups (pairs or groups of 3)")
    print("2. Code review chain (each student reviews one other)")
    
    choice = input("Enter choice (1 or 2): ")
    
    if choice == "1":
        output_filename = 'groups.txt'
        group_size = int(input("Enter group size (2 for pairs, 3 for groups of 3): "))
        groups = group_students(students, group_size)
        write_groups_to_file(groups, output_filename)
        print(f"Grouped {len(students)} students into groups of {group_size}. Groups written to {output_filename}.")
        
    elif choice == "2":
        output_filename = 'review_assignments.txt'
        review_pairs = create_review_chain(students)
        write_review_chain_to_file(review_pairs, output_filename)
        print(f"Created review chain for {len(students)} students. Assignments written to {output_filename}.")
        
    else:
        print("Invalid choice. Please run the script again.")

if __name__ == "__main__":
    main()