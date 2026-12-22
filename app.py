
import streamlit as st
import pandas as pd
from pathlib import Path

from core.process import Process

from algorithms.fcfs import fcfs
from algorithms.sjf import sjf
from algorithms.srtf import srtf
from algorithms.rr import rr
from algorithms.priority import priority_scheduling
from algorithms.priority_preemptive import priority_preemptive
from algorithms.priority_rr import priority_rr

from visualization.gantt_chart import create_gantt_chart


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CPU Arena",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LOAD CSS
# ==========================================

css_path = Path(__file__).parent / "assets" / "style.css"

if css_path.exists():
    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


# ==========================================
# SESSION STATE
# ==========================================

if "last_simulation" not in st.session_state:
    st.session_state.last_simulation = None

if "page_navigation" not in st.session_state:
    st.session_state.page_navigation = "Dashboard"


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def build_non_preemptive_gantt(results):

    gantt_segments = []

    ordered_results = sorted(
        results,
        key=lambda p: p.completion_time
    )

    current_time = 0

    for process in ordered_results:

        start_time = (
            process.completion_time - process.burst_time
        )

        if start_time > current_time:

            gantt_segments.append({
                "Process": "Idle",
                "Start": current_time,
                "End": start_time
            })

        gantt_segments.append({
            "Process": process.pid,
            "Start": start_time,
            "End": process.completion_time
        })

        current_time = process.completion_time

    return gantt_segments


def run_scheduling_algorithm(algorithm, processes, quantum):

    if algorithm == "FCFS":
        results = fcfs(processes)
        gantt_segments = build_non_preemptive_gantt(results)

    elif algorithm == "SJF (Non-Preemptive)":
        results = sjf(processes)
        gantt_segments = build_non_preemptive_gantt(results)

    elif algorithm == "SRTF (Preemptive)":
        results, gantt_segments = srtf(processes)

    elif algorithm == "Round Robin (RR)":
        results, gantt_segments = rr(processes, quantum)

    elif algorithm == "Priority (Non-Preemptive)":
        results = priority_scheduling(processes)
        gantt_segments = build_non_preemptive_gantt(results)

    elif algorithm == "Priority (Preemptive)":
        results, gantt_segments = priority_preemptive(processes)

    elif algorithm == "Priority with Round Robin":
        results, gantt_segments = priority_rr(processes, quantum)

    else:
        raise ValueError("Unknown scheduling algorithm")

    return results, gantt_segments


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-logo">💻</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="sidebar-brand">CPU<br>ARENA</div>',
                unsafe_allow_html=True)

    st.divider()

    navigation_items = [
        ("⌂", "Dashboard", "nav_dashboard"),
        ("◉", "Simulator", "nav_simulator"),
        ("ⓘ", "About", "nav_about")
    ]

    for icon, page_name, key in navigation_items:

        is_active = (
            st.session_state.page_navigation == page_name
        )

        if st.button(
            icon,
            key=key,
            help=page_name,
            type="primary" if is_active else "secondary"
        ):
            st.session_state.page_navigation = page_name
            st.rerun()

    st.markdown('<div class="sidebar-bottom">CPU<br>SIMULATOR</div>',
                unsafe_allow_html=True)


page = st.session_state.page_navigation


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<div class="page-eyebrow">OVERVIEW</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Welcome to CPU Arena. Your CPU scheduling workspace.'
        '</div>',
        unsafe_allow_html=True
    )

    # Hero Card

    st.markdown("""
    <div class="hero-card">
        <div class="hero-content">
            <div class="hero-tag">CPU SCHEDULING PLATFORM</div>
            <h2>Understand how your CPU works.</h2>
            <p>
                Simulate scheduling algorithms, visualize process execution,
                and compare performance through interactive analytics.
            </p>
        </div>
        <div class="hero-symbol">CPU</div>
    </div>
    """, unsafe_allow_html=True)

    # Overview Cards

    st.markdown("### Platform Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="overview-card">
            <div class="overview-icon purple">⚙</div>
            <div class="overview-number">07</div>
            <div class="overview-label">Scheduling Algorithms</div>
            <div class="overview-note">Available methods</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="overview-card">
            <div class="overview-icon cyan">▥</div>
            <div class="overview-number">01</div>
            <div class="overview-label">Execution Visualization</div>
            <div class="overview-note">Interactive Gantt chart</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="overview-card">
            <div class="overview-icon green">◈</div>
            <div class="overview-number">03</div>
            <div class="overview-label">Performance Metrics</div>
            <div class="overview-note">WT, TAT and RT</div>
        </div>
        """, unsafe_allow_html=True)

    # Algorithms

    st.markdown("### Scheduling Algorithms")

    algorithms_info = [
        ("01", "FCFS", "First Come First Served", "Standard"),
        ("02", "SJF", "Shortest Job First", "Non-Preemptive"),
        ("03", "SRTF", "Shortest Remaining Time First", "Preemptive"),
        ("04", "Round Robin", "Time-sharing scheduling", "Quantum-based"),
        ("05", "Priority", "Priority-based scheduling", "Non-Preemptive"),
        ("06", "Priority Preemptive", "Priority-based interruption", "Preemptive"),
        ("07", "Priority RR", "Priority with Round Robin", "Combined")
    ]

    for i in range(0, len(algorithms_info), 2):

        columns = st.columns(2)

        for j in range(2):

            if i + j < len(algorithms_info):

                number, name, description, category = algorithms_info[i + j]

                with columns[j]:

                    st.markdown(
                        f"""
                        <div class="algorithm-card">
                            <div class="algorithm-number">{number}</div>
                            <div class="algorithm-details">
                                <div class="algorithm-name">{name}</div>
                                <div class="algorithm-description">{description}</div>
                            </div>
                            <div class="algorithm-type">{category}</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

    st.markdown("")

    if st.button("Open Simulator  →", type="primary", key="dashboard_open"):
        st.session_state.page_navigation = "Simulator"
        st.rerun()


# ==========================================
# SIMULATOR PAGE
# ==========================================

elif page == "Simulator":

    st.markdown(
        '<div class="page-eyebrow">WORKSPACE / SIMULATION</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">CPU Simulator</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Configure your processes and explore CPU scheduling behavior.'
        '</div>',
        unsafe_allow_html=True
    )

    # --------------------------------------
    # ALGORITHM CONFIGURATION
    # --------------------------------------

    st.markdown("### 01 / Algorithm Configuration")

    config_col1, config_col2 = st.columns([3, 1])

    with config_col1:

        algorithm = st.selectbox(
            "Scheduling Algorithm",
            [
                "FCFS",
                "SJF (Non-Preemptive)",
                "SRTF (Preemptive)",
                "Round Robin (RR)",
                "Priority (Non-Preemptive)",
                "Priority (Preemptive)",
                "Priority with Round Robin"
            ],
            key="selected_algorithm"
        )

    with config_col2:

        if algorithm in [
            "Round Robin (RR)",
            "Priority with Round Robin"
        ]:

            quantum = st.number_input(
                "Time Quantum",
                min_value=1,
                value=2,
                step=1,
                key="time_quantum"
            )

        else:
            quantum = 2

            st.markdown(
                '<div class="config-info">'
                '<span>MODE</span><br>'
                '<strong>Standard</strong>'
                '</div>',
                unsafe_allow_html=True
            )

    has_priority = algorithm in [
        "Priority (Non-Preemptive)",
        "Priority (Preemptive)",
        "Priority with Round Robin"
    ]

    # --------------------------------------
    # PROCESS CONFIGURATION
    # --------------------------------------

    st.markdown("### 02 / Process Configuration")

    process_header_col1, process_header_col2 = st.columns([3, 1])

    with process_header_col1:
        st.caption("Define the arrival and execution requirements.")

    with process_header_col2:

        num_processes = st.number_input(
            "Processes",
            min_value=1,
            max_value=10,
            value=3,
            step=1,
            key="number_of_processes"
        )

    # Table Header

    if has_priority:

        header_cols = st.columns([1.1, 2, 2, 2])

        header_cols[0].markdown('<div class="table-header">PROCESS</div>',
                                unsafe_allow_html=True)
        header_cols[1].markdown('<div class="table-header">ARRIVAL TIME</div>',
                                unsafe_allow_html=True)
        header_cols[2].markdown('<div class="table-header">BURST TIME</div>',
                                unsafe_allow_html=True)
        header_cols[3].markdown('<div class="table-header">PRIORITY</div>',
                                unsafe_allow_html=True)

    else:

        header_cols = st.columns([1.1, 2, 2])

        header_cols[0].markdown('<div class="table-header">PROCESS</div>',
                                unsafe_allow_html=True)
        header_cols[1].markdown('<div class="table-header">ARRIVAL TIME</div>',
                                unsafe_allow_html=True)
        header_cols[2].markdown('<div class="table-header">BURST TIME</div>',
                                unsafe_allow_html=True)

    processes = []

    for i in range(int(num_processes)):

        st.markdown('<div class="process-row">', unsafe_allow_html=True)

        if has_priority:

            col1, col2, col3, col4 = st.columns([1.1, 2, 2, 2])

            with col1:
                st.markdown(
                    f'<div class="process-id">P{i + 1}</div>',
                    unsafe_allow_html=True
                )

            with col2:
                arrival_time = st.number_input(
                    f"Arrival time for P{i + 1}",
                    min_value=0,
                    value=0,
                    step=1,
                    key=f"arrival_{i}",
                    label_visibility="collapsed"
                )

            with col3:
                burst_time = st.number_input(
                    f"Burst time for P{i + 1}",
                    min_value=1,
                    value=1,
                    step=1,
                    key=f"burst_{i}",
                    label_visibility="collapsed"
                )

            with col4:
                priority = st.number_input(
                    f"Priority for P{i + 1}",
                    min_value=1,
                    value=1,
                    step=1,
                    key=f"priority_{i}",
                    label_visibility="collapsed"
                )

        else:

            col1, col2, col3 = st.columns([1.1, 2, 2])

            with col1:
                st.markdown(
                    f'<div class="process-id">P{i + 1}</div>',
                    unsafe_allow_html=True
                )

            with col2:
                arrival_time = st.number_input(
                    f"Arrival time for P{i + 1}",
                    min_value=0,
                    value=0,
                    step=1,
                    key=f"arrival_{i}",
                    label_visibility="collapsed"
                )

            with col3:
                burst_time = st.number_input(
                    f"Burst time for P{i + 1}",
                    min_value=1,
                    value=1,
                    step=1,
                    key=f"burst_{i}",
                    label_visibility="collapsed"
                )

            priority = 0

        st.markdown('</div>', unsafe_allow_html=True)

        processes.append(
            Process(
                f"P{i + 1}",
                arrival_time,
                burst_time,
                priority
            )
        )

    if has_priority:
        st.caption("Priority rule: A smaller number means a higher priority.")

    st.markdown("")

    # --------------------------------------
    # RUN SIMULATION
    # --------------------------------------

    run_col1, run_col2 = st.columns([1, 3])

    with run_col1:

        run_simulation = st.button(
            "▶  Run Simulation",
            type="primary",
            use_container_width=True
        )

    with run_col2:
        st.caption("Your results will appear below after execution.")

    if run_simulation:

        try:

            results, gantt_segments = run_scheduling_algorithm(
                algorithm,
                processes,
                quantum
            )

            st.session_state.last_simulation = {
                "algorithm": algorithm,
                "results": results,
                "gantt_segments": gantt_segments,
                "quantum": quantum
            }

            st.success("Simulation completed successfully!")

        except Exception as error:
            st.error(f"Simulation failed: {error}")

    # --------------------------------------
    # DISPLAY RESULTS
    # --------------------------------------

    simulation = st.session_state.last_simulation

    if simulation is not None:

        results = simulation["results"]
        gantt_segments = simulation["gantt_segments"]
        selected_algorithm = simulation["algorithm"]

        st.divider()

        st.markdown("### 03 / Simulation Results")

        data = []

        for process in results:

            data.append({
                "Process": process.pid,
                "Arrival Time": process.arrival_time,
                "Burst Time": process.burst_time,
                "Priority": process.priority,
                "Completion Time": process.completion_time,
                "Turnaround Time": process.turnaround_time,
                "Waiting Time": process.waiting_time,
                "Response Time": process.response_time
            })

        df = pd.DataFrame(data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # ----------------------------------
        # PERFORMANCE METRICS
        # ----------------------------------

        st.markdown("### 04 / Performance Overview")

        avg_wt = df["Waiting Time"].mean()
        avg_tat = df["Turnaround Time"].mean()
        avg_rt = df["Response Time"].mean()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Average Waiting Time",
                f"{avg_wt:.2f}"
            )

        with col2:
            st.metric(
                "Average Turnaround Time",
                f"{avg_tat:.2f}"
            )

        with col3:
            st.metric(
                "Average Response Time",
                f"{avg_rt:.2f}"
            )

        # ----------------------------------
        # GANTT CHART
        # ----------------------------------

        st.markdown("### 05 / Execution Timeline")

        st.caption(
            f"Algorithm: {selected_algorithm}"
        )

        fig = create_gantt_chart(
            gantt_segments,
            selected_algorithm
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "About":

    st.markdown(
        '<div class="page-eyebrow">INFORMATION</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="main-title">About CPU Arena</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Explore the idea behind our CPU Scheduling Simulator.'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero-card">
        <div class="hero-tag">ABOUT THE PROJECT</div>
        <h2>What is CPU Arena?</h2>
        <p>
            CPU Arena is an interactive CPU Scheduling Simulator.
            It demonstrates how operating systems schedule processes
            and allocate CPU execution time.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Project Objectives")

    objectives = [
        "Understand CPU scheduling algorithms.",
        "Simulate process execution.",
        "Visualize scheduling using Gantt Charts.",
        "Calculate Waiting Time, Turnaround Time and Response Time.",
        "Compare different scheduling strategies."
    ]

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.markdown("### Technologies Used")

    col1, col2, col3 = st.columns(3)

    col1.info("🐍 Python")
    col2.info("🎈 Streamlit")
    col3.info("📊 Plotly")

    st.markdown("### Performance Metrics")

    metrics = [
        (
            "Completion Time (CT)",
            "The time at which a process finishes execution."
        ),
        (
            "Turnaround Time (TAT)",
            "Total time from arrival until completion."
        ),
        (
            "Waiting Time (WT)",
            "Total time spent waiting in the ready queue."
        ),
        (
            "Response Time (RT)",
            "Time from arrival until the process first gets the CPU."
        )
    ]

    for name, description in metrics:

        st.markdown(
            f"""
            <div class="definition-card">
                <strong>{name}</strong>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.caption("CPU Arena | CPU Scheduling Simulator")
