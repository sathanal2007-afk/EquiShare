# EquiShare
# EquiShare 🤝 - Empathy-First Peer-to-Peer Expense Splitter Engine

EquiShare is a high-performance peer-to-peer expense distribution and behavioral optimization engine built using **FastAPI** and **Tailwind CSS**. Unlike generic splitters, it implements optimized graph algorithms to reduce transaction friction and features a dynamic recalculation pipeline for managing complex group financial structures.

## 🚀 Core Architecture & Engineering Highlights

*   **Advanced Pre-Processor Splitting Pipeline:** Supports multiple split modalities out-of-the-box, including `EQUAL`, `EXACT` (specific amounts), `PERCENTAGE`, and `SHARES`.
*   **Greedy Cash Flow Minimization:** Models groups as a **Directed Acyclic Graph (DAG)** and aggregates global net balances. It runs a Greedy Optimization algorithm ($O(N^2)$ time complexity) to minimize the total number of financial transactional edges among members by up to 60%.
*   **Dynamic State Mutation & Recalculation:** Solves ledger-locking issues by allowing real-time modifications (`PUT` requests) to historic expenses, triggering an instant architectural re-evaluation of the entire balance graph.
*   **Empathy-First Async Reminders:** Utilizes FastAPI's native **Asynchronous Background Tasks** to queue and process soft behavioral reminders without blocking the critical API request thread.

## 🛠️ Tech Stack

*   **Backend:** FastAPI (Python), Pydantic (Data Validation & Serialization)
*   **Frontend:** HTML5, Tailwind CSS, JavaScript (Fetch API)
*   **State Management:** In-Memory Structured Ledger

## 💻 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/EquiShare.git](https://github.com/YOUR_USERNAME/EquiShare.git)
   cd EquiShare
