\# ⚡ CPU Arena – CPU Scheduling Simulator



\\<p align="center">

\&#x20; \\<strong>An Interactive CPU Scheduling Simulator\\</strong>

\&#x20; \\<br>

\&#x20; Explore, simulate, and visualize CPU scheduling algorithms through a modern interactive interface.

\\</p>



\\<p align="center">

\&#x20; \\<img src="\[https://img.shields.io/badge/Python-3.x-blue?logo=python\&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?logo=python\\\&logoColor=white)" />

\&#x20; \\<img src="\[https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit\&logoColor=white](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit\\\&logoColor=white)" />

\&#x20; \\<img src="\[https://img.shields.io/badge/Data-Pandas-150458?logo=pandas\&logoColor=white](https://img.shields.io/badge/Data-Pandas-150458?logo=pandas\\\&logoColor=white)" />

\&#x20; \\<img src="\[https://img.shields.io/badge/Charts-Plotly-3F4F75?logo=plotly\&logoColor=white](https://img.shields.io/badge/Charts-Plotly-3F4F75?logo=plotly\\\&logoColor=white)" />

\&#x20; \\<img src="\[https://img.shields.io/badge/Version-1.0-purple](https://img.shields.io/badge/Version-1.0-purple)" />

\\</p>



\---



\## 📌 Overview



\*\*CPU Arena\*\* is an interactive CPU Scheduling Simulator developed using Python and Streamlit.



The project demonstrates how different CPU scheduling algorithms manage processes and allocate CPU time. Users can configure processes, select scheduling algorithms, visualize execution through Gantt Charts, and evaluate algorithm performance using standard scheduling metrics.



It provides a practical and visual way to understand important Operating Systems concepts.

## 🖥️ Application Screenshots

### 1. Dashboard

The main dashboard provides an overview of CPU Arena and its available scheduling algorithms.

![CPU Arena Dashboard](screenshots/dashboard.png)

### 2. Simulator

Configure processes, select scheduling algorithms, and customize simulation parameters.

![CPU Scheduling Simulator](screenshots/simulator.png)

### 3. Performance Analysis & Gantt Chart

Visualize process execution and analyze scheduling performance through interactive Gantt Charts and performance metrics.

![Gantt Chart and Performance Overview](screenshots/gantt-chart.png)

---

\## ✨ Features



\- \*\*7 CPU Scheduling Algorithms\*\* implemented.

\- Interactive process configuration.

\- Support for Arrival Time, Burst Time, and Priority.

\- Configurable Time Quantum for Round Robin algorithms.

\- Dynamic Gantt Chart visualization.

\- Performance analysis and comparison.

\- Calculation of scheduling metrics.

\- Modern dark-themed user interface.

\- Modular and organized Python code structure.



\## 🧠 Implemented Algorithms



| Algorithm            | Type           | Description                                            |

| -------------------- | -------------- | ------------------------------------------------------ |

| FCFS                 | Non-Preemptive | Executes processes in arrival order.                   |

| SJF                  | Non-Preemptive | Selects the process with the shortest burst time.      |

| SRTF                 | Preemptive     | Selects the process with the shortest remaining time.  |

| Round Robin          | Preemptive     | Allocates CPU time using a fixed time quantum.         |

| Priority Scheduling  | Non-Preemptive | Executes the highest-priority available process.       |

| Priority Scheduling  | Preemptive     | Allows higher-priority processes to preempt execution. |

| Priority Round Robin | Combined       | Combines priority scheduling with Round Robin.         |



\*\*Priority Convention:\*\* A smaller priority number represents a higher priority.



\## 📊 Performance Metrics



CPU Arena calculates the following metrics for every process:



| Metric                | Meaning                                      |

| --------------------- | -------------------------------------------- |

| Completion Time (CT)  | Time when a process finishes execution.      |

| Turnaround Time (TAT) | Total time spent in the system.              |

| Waiting Time (WT)     | Total time a process spends waiting.         |

| Response Time (RT)    | Time from arrival until first CPU execution. |



\### Formulas



\- \*\*Turnaround Time:\*\* `TAT = CT - AT`

\- \*\*Waiting Time:\*\* `WT = TAT - BT`

\- \*\*Response Time:\*\* `RT = First Start Time - AT`



Where:



\- AT = Arrival Time

\- BT = Burst Time



The simulator also calculates average Waiting Time, Turnaround Time, and Response Time.



\## 🛠️ Technologies Used



\- \*\*Python\*\* – Core programming language.

\- \*\*Streamlit\*\* – Interactive web application framework.

\- \*\*Pandas\*\* – Data organization and result presentation.

\- \*\*Plotly\*\* – Interactive Gantt Chart visualization.

\- \*\*Git \& GitHub\*\* – Version control and project hosting.



\## 📁 Project Structure



```text

CPU-Scheduling-Simulator/

│

├── algorithms/

│   ├── fcfs.py

│   ├── sjf.py

│   ├── srtf.py

│   ├── rr.py

│   ├── priority.py

│   ├── priority\_preemptive.py

│   └── priority\_rr.py

│

├── core/

│   └── process.py

│

├── visualization/

│   └── gantt\_chart.py

│

├── tests/

│   ├── test\_fcfs.py

│   ├── test\_sjf.py

│   ├── test\_srtf.py

│   ├── test\_rr.py

│   ├── test\_priority.py

│   ├── test\_priority\_preemptive.py

│   └── test\_priority\_rr.py

│

├── assets/

│   └── style.css

│

├── app.py

├── requirements.txt

├── README.md

└── .gitignore

```



\## 🚀 Installation \& Setup



Follow these steps to run CPU Arena locally.



\### 1. Clone the Repository



```bash

git clone https://github.com/abdulrhm3n/CPU-Scheduling-Simulator.git

```



\### 2. Navigate to the Project Directory



```bash

cd CPU-Scheduling-Simulator

```



\### 3. Create a Virtual Environment (Optional but Recommended)



```bash

python -m venv venv

```



Activate it:



\*\*Windows:\*\*



```bash

venv\\Scripts\\activate

```



\*\*Linux / macOS:\*\*



```bash

source venv/bin/activate

```



\### 4. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 5. Run the Application



```bash

streamlit run app.py

```



The application will open in your browser.



\## 🧪 Running Tests



The project includes individual test modules for the implemented scheduling algorithms.



Run a test using:



```bash

python -m tests.test\_fcfs

```



Replace `test\_fcfs` with the corresponding test module to test another algorithm.



\## 🎯 Learning Objectives



This project was developed to strengthen practical understanding of:



\- Operating Systems and process scheduling.

\- Preemptive and non-preemptive algorithms.

\- Process state and CPU allocation.

\- Scheduling performance evaluation.

\- Python application development.

\- Software modularity and testing.

\- Data visualization.



\## 🔮 Future Improvements



Potential future enhancements include:



\- Algorithm performance comparison dashboard.

\- Exporting simulation results.

\- More advanced process scheduling scenarios.

\- Additional scheduling algorithms.

\- Improved interactive visualizations.



\## 👨‍💻 Author



\*\*Abdulrahman Yasser\*\*



Computer Science Student | Interested in Software Development, Data Science, and Artificial Intelligence.



\## 🔗 Project Repository



\[CPU Arena – CPU Scheduling Simulator](https://github.com/abdulrhm3n/CPU-Scheduling-Simulator)



\---



\\<p align="center">   ⭐ If you find this project useful, consider giving it a star!   \\<br>\\<br>   \\<strong>CPU Arena — Understand Scheduling. Visualize Execution. Analyze Performance.\\</strong> \\</p>



