# models.py
class Expense:
    """
    Represents a single expense entry with all necessary attributes.
    """
    def __init__(self, expense_id, date, amount, category, description):
        self.id = expense_id
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

    def to_dict(self):
        """Convert expense to dictionary for CSV storage"""
        return {
            'id': self.id,
            'date': self.date,
            'amount': self.amount,
            'category': self.category,
            'description': self.description
        }

    @classmethod
    def from_dict(cls, data):
        """Create Expense object from dictionary"""
        return cls(
            expense_id=int(data['id']),
            date=data['date'],
            amount=float(data['amount']),
            category=data['category'],
            description=data['description']
        )

    def __repr__(self):
        return f"Expense(ID: {self.id}, Date: {self.date}, Category: {self.category}, Amount: ${self.amount:.2f}, Desc: {self.description})"