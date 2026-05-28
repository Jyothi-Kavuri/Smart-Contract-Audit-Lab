# Smart Contract Audit Lab (Python Simulation)

class VulnerableBank:
    def __init__(self):
        self.balances = {}
        self.contract_balance = 0

    # Deposit money
    def deposit(self, user, amount):
        if user not in self.balances:
            self.balances[user] = 0

        self.balances[user] += amount
        self.contract_balance += amount

        print(f"{user} deposited {amount}")

    # Vulnerable withdraw function
    def withdraw(self, user, amount):
        if self.balances.get(user, 0) >= amount:

            # Sending money BEFORE updating balance
            print(f"Sending {amount} to {user}")

            # Vulnerability simulation
            print("⚠ Reentrancy attack possible here!")

            self.balances[user] -= amount
            self.contract_balance -= amount

            print(f"{user} withdrew {amount}")

        else:
            print("Insufficient balance")

    def show_balance(self, user):
        print(f"{user} Balance:", self.balances.get(user, 0))

    def contract_info(self):
        print("Contract Balance:", self.contract_balance)


# Secure Version
class SecureBank:
    def __init__(self):
        self.balances = {}
        self.contract_balance = 0

    def deposit(self, user, amount):
        if user not in self.balances:
            self.balances[user] = 0

        self.balances[user] += amount
        self.contract_balance += amount

        print(f"{user} deposited {amount}")

    # Secure withdraw function
    def withdraw(self, user, amount):
        if self.balances.get(user, 0) >= amount:

            # FIX: Update balance BEFORE sending
            self.balances[user] -= amount
            self.contract_balance -= amount

            print(f"Securely sent {amount} to {user}")
            print("✅ Reentrancy prevented")

        else:
            print("Insufficient balance")

    def show_balance(self, user):
        print(f"{user} Balance:", self.balances.get(user, 0))

    def contract_info(self):
        print("Contract Balance:", self.contract_balance)


# ----------------------------
# Testing the Audit Lab
# ----------------------------

print("===== Vulnerable Bank =====")

vb = VulnerableBank()

vb.deposit("Alice", 1000)
vb.show_balance("Alice")

vb.withdraw("Alice", 300)

vb.show_balance("Alice")
vb.contract_info()


print("\n===== Secure Bank =====")

sb = SecureBank()

sb.deposit("Bob", 1000)
sb.show_balance("Bob")

sb.withdraw("Bob", 300)

sb.show_balance("Bob")
sb.contract_info()