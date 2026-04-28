import csv

TREE_FILE = "tree/reflection-tree.tsv"

def load_tree():
    tree = {}
    with open(TREE_FILE, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file, delimiter='\t')
        for row in reader:
            tree[row['id']] = row
    return tree

def ask_question(node):
    print("\n" + node['text'])
    options = node['options'].split('|')
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")

    while True:
        choice = input("Choose an option number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice)-1]

def run_tree(tree):
    current = "START"
    answers = {}

    while current:
        node = tree[current]
        node_type = node['type']

        if node_type == "start":
            print("\n" + node['text'])
            current = "A1_OPEN"

        elif node_type == "question":
            answer = ask_question(node)
            answers[current] = answer

            if current == "A1_OPEN":
                current = "A1_Q_AGENCY_HIGH" if answer in ["Productive", "Mixed"] else "A1_Q_AGENCY_LOW"

            elif current == "A1_Q_AGENCY_HIGH":
                current = "A1_R_INT"

            elif current == "A1_Q_AGENCY_LOW":
                current = "A1_R_EXT"

            elif current == "A2_OPEN":
                current = "A2_Q_HIGH" if answer in ["I helped someone", "I supported my team"] else "A2_Q_LOW"

            elif current == "A2_Q_HIGH":
                current = "A2_R_CONTRIB"

            elif current == "A2_Q_LOW":
                current = "A2_R_ENTITLE"

            elif current == "A3_OPEN":
                current = "A3_Q_SELF" if answer == "Just me" else "A3_Q_OTHER"

            elif current == "A3_Q_SELF":
                current = "A3_R_SELF"

            elif current == "A3_Q_OTHER":
                current = "A3_R_ALTRO"

        elif node_type == "reflection":
            print("\n" + node['text'])
            input("Press Enter to continue...")

            transitions = {
                "A1_R_INT": "BRIDGE_1_2",
                "A1_R_EXT": "BRIDGE_1_2B",
                "A2_R_CONTRIB": "BRIDGE_2_3",
                "A2_R_ENTITLE": "BRIDGE_2_3B",
                "A3_R_SELF": "SUMMARY",
                "A3_R_ALTRO": "SUMMARY"
            }

            current = transitions.get(current)

        elif node_type == "bridge":
            print("\n" + node['text'])
            current = node['target']

        elif node_type == "summary":
            print("\n" + node['text'])
            current = "END"

        elif node_type == "end":
            print("\n" + node['text'])
            break

        else:
            break

if __name__ == "__main__":
    tree = load_tree()
    run_tree(tree)