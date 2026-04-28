import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TREE_FILE = os.path.join(BASE_DIR, "..", "tree", "reflection-tree.tsv")


def load_tree():
    tree = {}

    with open(TREE_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            tree[row["id"]] = row

    return tree


def ask_question(node):
    print("\n" + node["text"])

    options = node["options"].split("|")

    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    while True:
        choice = input("Choose an option number: ")

        if choice.isdigit():
            choice = int(choice)

            if 1 <= choice <= len(options):
                return options[choice - 1]

        print("Invalid choice. Try again.")


def run_tree(tree):
    current = "START"
    answers = {}

    while current:
        node = tree[current]
        node_type = node["type"]

        if node_type == "start":
            print("\n" + node["text"])
            current = "A1_OPEN"

        elif node_type == "question":
            answer = ask_question(node)
            answers[current] = answer

            transitions = {
                "A1_OPEN": lambda a: "A1_Q_HIGH" if a in ["Productive", "Mixed"] else "A1_Q_LOW",
                "A1_Q_HIGH": lambda a: "A1_Q2_HIGH",
                "A1_Q_LOW": lambda a: "A1_Q2_LOW",
                "A1_Q2_HIGH": lambda a: "A1_R_INT",
                "A1_Q2_LOW": lambda a: "A1_R_EXT",

                "A2_OPEN": lambda a: "A2_Q_HIGH" if a in ["I helped someone", "I taught someone"] else "A2_Q_LOW",
                "A2_Q_HIGH": lambda a: "A2_Q2_HIGH",
                "A2_Q_LOW": lambda a: "A2_Q2_LOW",
                "A2_Q2_HIGH": lambda a: "A2_R_CONTRIB",
                "A2_Q2_LOW": lambda a: "A2_R_ENTITLE",

                "A3_OPEN": lambda a: "A3_Q_SELF" if a == "Just me" else "A3_Q_OTHER",
                "A3_Q_SELF": lambda a: "A3_Q2_SELF",
                "A3_Q_OTHER": lambda a: "A3_Q2_OTHER",
                "A3_Q2_SELF": lambda a: "A3_R_SELF",
                "A3_Q2_OTHER": lambda a: "A3_R_ALTRO",
            }

            if current in transitions:
                current = transitions[current](answer)

        elif node_type == "reflection":
            print("\n" + node["text"])
            input("Press Enter to continue...")

            reflection_routes = {
                "A1_R_INT": "BRIDGE_1_2",
                "A1_R_EXT": "BRIDGE_1_2B",
                "A2_R_CONTRIB": "BRIDGE_2_3",
                "A2_R_ENTITLE": "BRIDGE_2_3B",
                "A3_R_SELF": "SUMMARY2",
                "A3_R_ALTRO": "SUMMARY",
            }

            current = reflection_routes.get(current)

        elif node_type == "bridge":
            print("\n" + node["text"])
            current = node["target"]

        elif node_type == "summary":
            print("\n" + node["text"])

            if current == "SUMMARY":
                current = "END"
            else:
                current = "END2"

        elif node_type == "end":
            print("\n" + node["text"])
            break

        else:
            break


if __name__ == "__main__":
    tree = load_tree()
    run_tree(tree)