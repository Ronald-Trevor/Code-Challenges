class Category:
    def __init__(self,name):
        self.name = name
        self.ledger = []

    def deposit(self,amount,description=""):
        self.ledger.append({'amount':amount,'description':description})

    def withdraw(self,amount,description=""):
        
        if self.get_balance() >= amount:
            self.ledger.append({'amount':-amount,'description':description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self,amount,destination_category):
        if self.get_balance() >= amount:
            self.withdraw(amount, f"Transfer to {destination_category.name}")
            destination_category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self,amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = self.name.center(30, "*") + "\n"

        lines = []
        for entry in self.ledger:
            desc = entry["description"]
            amt = entry["amount"]

            desc_display = desc[:23].ljust(23)

            amt_display = f"{amt:.2f}".rjust(7)

            line = desc_display + amt_display
            lines.append(line)

        ledger_str = "\n".join(lines)

        total = f"Total: {self.get_balance():.2f}"

        
        return title + ledger_str + "\n" + total

def create_spend_chart(categories):
    spent = []
    names = []
    total_spent = 0
    
    for category in categories:
        category_spent = 0
        for entry in category.ledger:
            if entry["amount"] < 0:
                category_spent += -entry["amount"]
        spent.append(category_spent)
        total_spent += category_spent
        names.append(category.name)
    
    if total_spent == 0:
        percentages = [0] * len(categories)
    else:
        percentages = [
            (s / total_spent) * 100 // 10 * 10 for s in spent
        ]
    
    chart = "Percentage spent by category\n"
    
    for i in range(100, -1, -10):
        chart += f"{i:3}| "
        for perc in percentages:
            if perc >= i:
                chart += "o  "
            else:
                chart += "   "
        chart += "\n"
    
    chart += "    " + "-" * (3 * len(categories) + 1) + "\n"
    
    max_length = max(len(name) for name in names)
    
    for row in range(max_length):
        chart += "     "
        for name in names:
            if row < len(name):
                chart += name[row] + "  "
            else:
                chart += "   "
        chart += "\n"
    
    return chart.rstrip("\n") 