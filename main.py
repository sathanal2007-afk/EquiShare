from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict
# --- இந்த புது இம்போர்ட்டை ஆட் பண்ணு ---
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="EquiShare - Empathy First Expense Splitter")

# --- CORS செட்டிங்ஸை இங்கே ஆட் பண்ணு ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # எல்லா லோக்கல் பிரவுசர் கனெக்ஷனையும் அனுமதிக்கும்
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ... உன்னோட மீதி பழைய கோடு (Expense மாடல், அல்காரிதம் எல்லாம்) அப்படியே கீழே இருக்கட்டும் ...
# Simple Data Models
class Expense(BaseModel):
    description: str
    amount: float
    paid_by: str
    participants: List[str]

# In-memory storage for testing
expenses_db = []

@app.get("/")
def home():
    return {"message": "Welcome to EquiShare API - Real-world, Bonding-focused Splitter!"}

@app.post("/add-expense/")
def add_expense(expense: Expense):
    if expense.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")
    if expense.paid_by not in expense.participants:
        # Just a safety check, even if the buyer isn't split-sharing, usually they are in the group
        pass
    expenses_db.append(expense)
    return {"status": "Success", "message": f"Expense '{expense.description}' added successfully!"}

@app.get("/settle/")
def calculate_balances():
    """
    Real-world Graph Algorithm: Calculates net balances and optimizes debts 
    so friends don't have to do awkward multiple transactions.
    """
    balances: Dict[str, float] = {}

    # Step 1: Calculate net balance for everyone
    for exp in expenses_db:
        split_amount = exp.amount / len(exp.participants)
        
        # Credit the person who paid
        balances[exp.paid_by] = balances.get(exp.paid_by, 0.0) + exp.amount
        
        # Debit all participants
        for p in exp.participants:
            balances[p] = balances.get(p, 0.0) - split_amount

    # Step 2: Separate into debtors (people who owe) and creditors (people who get back)
    debtors = []
    creditors = []
    
    for person, amount in balances.items():
        if round(amount, 2) > 0:
            creditors.append({"name": person, "amount": round(amount, 2)})
        elif round(amount, 2) < 0:
            debtors.append({"name": person, "amount": round(abs(amount), 2)})

    # Step 3: Greedy Settlement Optimization algorithm
    settlements = []
    i, j = 0, 0
    
    while i < len(debtors) and j < len(creditors):
        debtor = debtors[i]
        creditor = creditors[j]
        
        # Find minimum amount to settle between the two
        settle_amount = min(debtor["amount"], creditor["amount"])
        
        if settle_amount > 0.01: # Skip negligible micro-balances
            settlements.append({
                "from": debtor["name"],
                "to": creditor["name"],
                "amount": round(settle_amount, 2),
                "message": f"Gentle Nudge: Hey {debtor['name']}, whenever you're free, please clear ₹{round(settle_amount, 2)} with {creditor['name']}. No rush! ✨"
            })
            
        debtor["amount"] -= settle_amount
        creditor["amount"] -= settle_amount
        
        if debtor["amount"] <= 0:
            i += 1
        if creditor["amount"] <= 0:
            j += 1

    return {
        "net_balances": {k: round(v, 2) for k, v in balances.items() if round(v, 2) != 0},
        "optimized_settlements": settlements
    }