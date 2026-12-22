# ⚡ CPU Arena
### CPU Scheduling Simulator

<p align="center">
  An Interactive CPU Scheduling Simulator
  <br>
  Explore, simulate, and visualize CPU scheduling algorithms through a modern interactive interface.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Data-Pandas-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/Charts-Plotly-3F4F75?logo=plotly&logoColor=white" alt="Plotly">
  <img src="https://img.shields.io/badge/Version-1.0-purple" alt="Version">
</p>

<p align="center">
  **Understand Scheduling. Visualize Execution. Analyze Performance.**
</p>

---

## 📌 Overview

**CPU Arena** is an interactive CPU Scheduling Simulator built with Python and Streamlit.

The project demonstrates how different CPU scheduling algorithms manage processes, allocate CPU time, and affect system performance.

Users can configure processes, select a scheduling algorithm, run simulations, and visualize execution through interactive Gantt charts and performance metrics.

The main goal is to make CPU scheduling concepts easier to understand through practical simulation and visualization.

---

## ✨ Features

- **7 CPU Scheduling Algorithms** implemented and available for simulation.
- **Interactive Process Configuration** with customizable arrival time, burst time, and priority.
- **Gantt Chart Visualization** to display process execution order and CPU idle periods.
- **Performance Analysis** using standard scheduling metrics.
- **Automatic Results Calculation** for every process.
- **Average Performance Metrics** for quick algorithm comparison.
- **Modern Dark Interface** with a professional dashboard and compact navigation.
- **Modular Project Structure** separating algorithms, core logic, visualization, and tests.

---

## 🧠 Supported Scheduling Algorithms

CPU Arena currently supports seven scheduling algorithms:

| Algorithm | Type | Description |
|---|---|---|
| FCFS | Non-Preemptive | Executes processes in order of arrival. |
| SJF | Non-Preemptive | Selects the process with the shortest burst time. |
| SRTF | Preemptive | Selects the process with the shortest remaining time. |
| Round Robin | Preemptive | Allocates CPU time using a fixed time quantum. |
| Priority | Non-Preemptive | Executes the process with the highest priority. |
| Priority Preemptive | Preemptive | Allows a higher-priority process to interrupt the running process. |
| Priority Round Robin | Priority-Based | Combines priority scheduling with Round Robin execution. |

**Priority Convention:** A smaller priority number represents a higher priority.

---

## 📊 Performance Metrics

The simulator calculates the following metrics for each process:

| Metric | Meaning | Formula |
|---|---|---|
| Completion Time (CT) | Time when a process finishes execution. | — |
| Turnaround Time (TAT) | Total time spent in the system. | CT - AT |
| Waiting Time (WT) | Total time a process spends waiting. | TAT - BT |
| Response Time (RT) | Time between arrival and first execution. | First Start Time - AT |

Where:

- **AT:** Arrival Time
- **BT:** Burst Time
- **CT:** Completion Time
- **TAT:** Turnaround Time
- **WT:** Waiting Time
- **RT:** Response Time

The application also calculates average Waiting Time, Turnaround Time, and Response Time.

---

## 🖥️ Application Screenshots

### 1. Dashboard

The main dashboard provides an overview of CPU Arena and its supported scheduling algorithms.

![CPU Arena Dashboard](screenshots/dashboard.png)

### 2. Simulator

Configure processes, choose a scheduling algorithm, and run your simulation.

![CPU Scheduling Simulator](screenshots/simulator.png)

### 3. Performance Analysis & Gantt Chart

Visualize process execution and analyze scheduling performance through calculated metrics.

![Gantt Chart and Performance Overview](screenshots/gantt-chart.png)

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language and algorithm implementation. |
| Streamlit | Interactive web application framework. |
| Pandas | Organizing and displaying simulation results. |
| Plotly | Interactive Gantt chart visualization. |
| Git & GitHub | Version control and project hosting. |

---

## 📁 Project Structure

```text
CPU Scheduling Simulator/
│
├── algorithms/
│   ├── __init__.py
│   ├── fcfs.py
│   ├── sjf.py
│   ├── srtf.py
│   ├── rr.py
│   ├── priority.py
│   ├── priority_preemptive.py
│   └── priority_rr.py
│
├── core/
│   ├── __init__.py
│   └── process.py
│
├── visualization/
│   ├── __init__.py
│   └── gantt_chart.py
│
├── tests/
│   ├── __init__.py
│   ├── test_fcfs.py
│   ├── test_sjf.py
│   ├── test_srtf.py
│   ├── test_rr.py
│   ├── test_priority.py
│   ├── test_priority_preemptive.py
│   └── test_priority_rr.py
│
├── assets/
│   └── style.css
│
├── screenshots/
│   ├── dashboard.png
│   ├── simulator.png
│   └── gantt-chart.png
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

Follow these steps to run CPU Arena locally.

### 1. Clone the Repository

```bash
git clone https://github.com/abdulrhm3n/CPU-Scheduling-Simulator.git
```

### 2. Navigate to the Project Directory

```bash
cd CPU-Scheduling-Simulator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

---

## 🧪 Running Tests

The project includes individual test modules for the implemented scheduling algorithms.

Run tests using:

```bash
python -m tests.test_fcfs
```

```bash
python -m tests.test_sjf
```

```bash
python -m tests.test_srtf
```

```bash
python -m tests.test_rr
```

```bash
python -m tests.test_priority
```

```bash
python -m tests.test_priority_preemptive
```

```bash
python -m tests.test_priority_rr
```

---

## 🎯 Learning Objectives

This project was developed to strengthen practical understanding of:

- Operating Systems concepts.
- CPU Scheduling Algorithms.
- Preemptive and Non-Preemptive Scheduling.
- Process Management.
- Algorithm Design and Implementation.
- Performance Evaluation.
- Python Application Development.
- Data Visualization.
- Modular Software Development.

---

## 🚀 Future Improvements

Potential future enhancements include:

- More scheduling algorithms.
- Side-by-side algorithm comparison.
- Exporting simulation results.
- More advanced performance analytics.
- Additional visualization options.

---

## 👨‍💻 Author

**Abdelrahman Yasser**

Computer Science Student | Interested in Software Development, Artificial Intelligence, and Problem Solving.

---

## 🔗 Project Links

- **GitHub Repository:** https://github.com/abdulrhm3n/CPU-Scheduling-Simulator
- **Live Demo:** https://cpu-arena-simulator.streamlit.app/
---

<p align="center">
  **CPU Arena — Understand Scheduling. Visualize Execution. Analyze Performance.**
</p>
