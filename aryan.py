import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

st.title("🛒 Supermarket Checkout Queue Simulator")

st.write("This model simulates a supermarket checkout system using queuing theory.")

# Sidebar Inputs
st.sidebar.header("⚙️ Simulation Settings")

num_customers = st.sidebar.slider("Number of Customers", 10, 200, 50)
num_cashiers = st.sidebar.slider("Number of Cashiers", 1, 10, 3)
arrival_rate = st.sidebar.slider("Customer Arrival Rate (per minute)", 1, 20, 5)
service_rate = st.sidebar.slider("Service Rate per Cashier (customers per minute)", 1, 20, 6)

# Simulation
arrival_times = np.cumsum(np.random.exponential(1/arrival_rate, num_customers))
service_times = np.random.exponential(1/service_rate, num_customers)

cashier_available_time = [0] * num_cashiers

start_times = []
end_times = []
wait_times = []

for i in range(num_customers):
    arrival = arrival_times[i]
    
    # Find the earliest available cashier
    next_cashier = np.argmin(cashier_available_time)
    
    start_time = max(arrival, cashier_available_time[next_cashier])
    end_time = start_time + service_times[i]
    
    cashier_available_time[next_cashier] = end_time
    
    wait_time = start_time - arrival
    
    start_times.append(start_time)
    end_times.append(end_time)
    wait_times.append(wait_time)

# Results
df = pd.DataFrame({
    "Arrival Time": arrival_times,
    "Start Time": start_times,
    "End Time": end_times,
    "Wait Time": wait_times
})

st.subheader("📊 Simulation Data")
st.dataframe(df)

avg_wait = np.mean(wait_times)
max_wait = np.max(wait_times)

st.subheader("📈 Performance Metrics")
st.write(f"Average Wait Time: {avg_wait:.2f} minutes")
st.write(f"Maximum Wait Time: {max_wait:.2f} minutes")

# Plot
st.subheader("📉 Wait Time Graph")

plt.figure()
plt.plot(wait_times)
plt.xlabel("Customer Number")
plt.ylabel("Wait Time")
plt.title("Customer Wait Time Trend")

st.pyplot(plt)

# Insights
st.subheader("💡 Insights")

if avg_wait > 5:
    st.warning("⚠️ High waiting time! Consider adding more cashiers.")
else:
    st.success("✅ System is efficient with low waiting time.")

st.write("Use sliders to test peak hours and optimize cashier count.")
