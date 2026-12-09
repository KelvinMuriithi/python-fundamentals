class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner =owner
        self._balance = balance
        pass
    
    @property 
    def owner(self):
        return self._owner
    
    @owner.setter
    def owner(self, name):
        if not isinstance(name, str):
            raise TypeError("Owner is expected to be a string!")
        if not name.strip():
            raise ValueError("Owner cannot be empty")
        self._owner = name.strip()
    
    @property #getter property
    def balance(self):
        return self._balance
    pass

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError('Balance cannot be a negative value')
        self._balance = amount
    
    def deposit(self, amount, callback=None):
        if amount<0:
            raise ValueError('Deposit amount cannot be a negative!')
        self.balance += amount
        if callback: callback(self.balance)
        
def notify(bal): print(f'Hi your bank account balance is KES {bal}') 


account = BankAccount( 101, -100000)
account.balance= -1
deposit = account.deposit(100001, callback=notify)
print(deposit)



    