def create_spend_chart(categories):
    title = "Percentage spent by category\n"
    spent = []
    for cat in categories:
        spent_amt = sum(-item["amount"] for item in cat.ledger if item["amount"] < 0)
        spent.append(spent_amt)
    total_spent = sum(spent)
    percent = [int((amt / total_spent * 100)//10)*10 if total_spent else 0 for amt in spent]

    chart = ""
    for i in range(100, -1, -10):
        chart += str(i).rjust(3) + "|"
        for p in percent:
            chart += " o " if p >= i else "   "
        chart += " \n"
    chart += "    " + "-" * (len(categories)*3 + 1) + "\n"

    # Vertical category names with double space separator and double space after last
    names = [cat.name for cat in categories]
    maxlen = max(len(n) for n in names)
    for i in range(maxlen):
        line = "     "
        for name in names:
            line += (name[i] if i < len(name) else " ") + "  "
        chart += line.rstrip() + "  \n" if i < maxlen-1 else line.rstrip() + "  "  # no newline for final line

    return title + chart
