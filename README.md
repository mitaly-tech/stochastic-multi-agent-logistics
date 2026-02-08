# Real-Time Multi-Agent Logistics Optimization System

## 🚚 Project Overview
This project implements a high-performance, stochastic logistics engine designed to solve the **Vehicle Routing Problem (VRP)** under real-world complexity. The system is built to handle the transition from static pathfinding to **Strategic Logistics Management**, accounting for volatile fuel prices, probabilistic traffic patterns, and strict perishability constraints.

---

## 🛠 Tech Stack & Tools
* **Language**: Python 3.10+ (Selected for its robust scientific and optimization libraries).
* **Optimization Engine**: **Google OR-Tools** (Industry-standard library for combinatorial optimization).
* **Numerical Processing**: **NumPy** (Used for high-speed matrix manipulations of travel times).
* **Architecture**: Modular Domain-Driven Design (DDD).
* **Environment**: Virtualenv / Pip-managed dependencies.

---

## 🏗 Architectural Design & Data Flow
The project follows a **Modular Micro-Architecture** to ensure high maintainability and system scalability.

1.  **Input Layer**: `main.py` initializes the environment (Current time, Weather, Fuel Market data).
2.  **Stochastic Module**: `src/stochastic/traffic.py` calculates a **Probability Density** for traffic jams.
3.  **Domain Module**: `src/domain/` applies business logic: calculating decay for perishables and fuel costs.
4.  **Optimization Engine**: `src/engine/solver.py` builds the distance matrix and executes the **Guided Local Search**.
5.  **Output Layer**: Resultant routes are parsed and logged for fleet dispatch.

---

## 🌟 Core Technical Implementations

### 1. Stochastic Traffic & Weather Engine
**Logic:** Travel time is modeled as a variable, not a constant.
* **Peak Hour Windows**: 65% jam probability during 8-10 AM and 5-8 PM.
* **Weather Scaling**: Dynamic multipliers for Rain (1.3x) and Storm (2.1x) conditions.
* **Real-Time Adaptation**: The system scales the distance matrix based on a calculated **Traffic Delay Multiplier** (e.g., a 10km trip becomes a 20.5km equivalent effort in heavy rain).



### 2. Multi-Objective Cost Function ($J$)
**Logic:** Balancing operational efficiency with customer satisfaction.
* **Weighted Loss Function**: Minimizes $J = (w_1 \cdot \text{Fuel}) + (w_2 \cdot \text{Perishability Penalty}) + (w_3 \cdot \text{Breakdown Risk})$.
* **Financial Impact**: Includes a **$250 penalty** per spoiled perishable node to prioritize high-value freshness.
* **Fuel Volatility**: Dynamically reacts to ±8% market price fluctuations.

### 3. Fleet Heterogeneity & Hard Constraints
**Logic:** Different vehicles have distinct physical and legal limits.
* **Capacity Logic**: 
    * **Heavy Trucks**: 2000kg.
    * **Vans**: 800kg.
    * **Bikes**: 150kg.
* **Shift Constraints**: A **6-hour (360 min) hard cap** is enforced per vehicle to satisfy labor laws and perishable windows.

---

## 📈 Algorithm Selection: Guided Local Search (GLS)
**Selection Justification**: VRP is an **NP-Hard** problem. I chose **Guided Local Search** because:
* **Avoidance of Local Optima**: It uses a "Penalty" system to force the solver out of "good enough" solutions toward "optimal" solutions.
* **Efficiency**: It produces high-quality results within the required 15-minute re-routing window.
* **Complexity**: Operates at $O(n^2 \log n)$ per iteration.

---

## 🧠 Strategic Decision Log 
* **Decoupled Logic**: "By separating the traffic logic from the solver, we can upgrade our weather data source (e.g., connecting to a live API) without ever touching the optimization code."
* **Risk-Averse Routing**: "The 6-hour shift limit isn't just a number; it's a risk mitigation strategy. If one vehicle breaks down, the workload is distributed across the fleet rather than a single point of failure."
* **Economic Alignment**: "The objective function aligns with the P&L (Profit and Loss). We don't just optimize for distance; we optimize for the total cost of the delivery lifecycle."

---

### Final Project Status: **Phase 1 Foundations Complete**

## 📊 Optimization Results
Below is a screenshot of the system successfully calculating a multi-agent route under **Rain** conditions with a **2.24x Traffic Multiplier**.

![Logistics Optimization Result](assets/result_screenshot.png)

### Key Metrics Observed:
* **Market Fuel Multiplier**: 1.03
* **Active Fleet**: 3 / 25 Vehicles (Triggered by 360-min time constraint)
* **Total Objective Cost**: 746 (Includes fuel, risk, and perishability penalties)


## ⚙️ Environment Setup
Follow these instructions to configure your local environment and initialize the optimization engine:

**Step 1: Create a Virtual Environment**
Isolated environment to prevent dependency conflicts.
```bash
python -m venv .venv

# On Windows:
.venv\Scripts\activate

# On macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt

python main.py