import streamlit as st

def space_tourism_break_even(
        flights_per_year,
        seats_per_vehicle,
        vehicle_cost,
        crew_size,
        visitor_stay_days,
        capex,
        amortization_years_list=[10, 20]
    ):
    """
    Computes break-even ticket prices considering visitor stay duration.
    """
    # Constants (all in $M)
    crew_salary_per_year = 0.25
    training_ground_support = 50
    resupply_cost_per_launch = 67
    cargo_launches_per_year = 3
    mothership_ops_cost = 500

    # Base operator cost (annual, excluding amortization)
    crew_cost = crew_size * crew_salary_per_year + training_ground_support
    resupply_cost = cargo_launches_per_year * resupply_cost_per_launch
    operator_cost_no_amort = crew_cost + resupply_cost + mothership_ops_cost

    # Max number of visitor rotations per year (based on stay duration)
    max_rotations = int(365 / visitor_stay_days)
    # Total tourists per year = flights * seats * rotations, but no overlapping batches
    tourists_per_year = flights_per_year * seats_per_vehicle
    if max_rotations * seats_per_vehicle < tourists_per_year:
        tourists_per_year = max_rotations * seats_per_vehicle

    # Transport cost per visitor
    transport_per_visitor = vehicle_cost / seats_per_vehicle

    # Break-even (no amortization)
    overhead_per_visitor = operator_cost_no_amort / tourists_per_year
    ticket_no_amort = overhead_per_visitor + transport_per_visitor

    # Results dictionary
    results = {
        "Visitor Stay (days)": visitor_stay_days,
        "Tourists per Year": tourists_per_year,
        "Ticket (No Amortization)": round(ticket_no_amort, 2)
    }

    # Break-even with amortization
    for years in amortization_years_list:
        annual_capex = capex / years
        operator_with_amort = operator_cost_no_amort + annual_capex
        overhead_with_amort = operator_with_amort / tourists_per_year
        ticket_with_amort = overhead_with_amort + transport_per_visitor
        results[f"Ticket (Amort {years} yrs)"] = round(ticket_with_amort, 2)

    return results

# ---------------- Streamlit UI ----------------
st.title("🚀 Space Tourism Break-even Calculator (Crew Dragon + Starship Potential)")

st.sidebar.header("Visitor & Mothership Inputs")
visitor_stay_days = st.sidebar.number_input("Visitor Stay Duration (days)", min_value=15, max_value=180, value=30)
crew_size = st.sidebar.number_input("Mothership Crew Size", min_value=5, max_value=100, value=15)
capex = st.sidebar.number_input("Mothership Capex ($M)", min_value=1000, max_value=20000, value=10000)

st.sidebar.header("Crew Dragon Parameters (Current)")
cd_flights = st.sidebar.number_input("Crew Dragon Flights/Year", min_value=1, max_value=10, value=6)
cd_seats = st.sidebar.number_input("Crew Dragon Seats per Flight", min_value=1, max_value=7, value=4)
cd_cost = st.sidebar.number_input("Crew Dragon Cost per Flight ($M)", min_value=50, max_value=500, value=220)

st.sidebar.header("Starship Parameters (Future)")
ss_flights = st.sidebar.number_input("Starship Flights/Year", min_value=1, max_value=20, value=6)
ss_seats = st.sidebar.number_input("Starship Seats per Flight", min_value=10, max_value=100, value=20)
ss_cost = st.sidebar.number_input("Starship Cost per Flight ($M)", min_value=50, max_value=500, value=50)

# Fixed assumptions
amortization_years_list = [10, 20]

# Run calculations
results_cd = space_tourism_break_even(cd_flights, cd_seats, cd_cost, crew_size, visitor_stay_days, capex, amortization_years_list)
results_ss = space_tourism_break_even(ss_flights, ss_seats, ss_cost, crew_size, visitor_stay_days, capex, amortization_years_list)

# Display results
st.subheader("Current Scenario: Crew Dragon")
for k, v in results_cd.items():
    st.write(f"**{k}:** {v}")

st.subheader("Future Scenario: Starship Potential")
for k, v in results_ss.items():
    st.write(f"**{k}:** {v}")
