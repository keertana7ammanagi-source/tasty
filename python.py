import pandas as pd

# Define the Health Rule Checker
class HealthRuleChecker:
    def __init__(self, high_temp_threshold=103.5, low_activity_pct_change=-15):
        # Define the thresholds for rule-based checks
        self.HIGH_TEMP = high_temp_threshold  # e.g., for cattle in Fahrenheit
        self.LOW_ACTIVITY = low_activity_pct_change # e.g., a 15% drop in activity

    def check_vitals(self, animal_vitals):
        """Analyzes a single animal's vitals using threshold logic."""

        # Initialize health metrics
        health_score = 100  # Start healthy
        alert_message = "Normal readings."
        alert_level = "Healthy"

        temp = animal_vitals.get('temperature', 0)
        activity_change = animal_vitals.get('activity_pct_change', 0)
        
        # --- Apply Rule-Based Checks (Threshold Logic) [cite: 39, 67] ---
        
        # Rule 1: Temperature Check
        if temp > self.HIGH_TEMP:
            health_score -= 30  # Major deduction
            alert_message = "Critically high temperature detected."
            alert_level = "Critical"
        elif temp > (self.HIGH_TEMP - 1.0):
            health_score -= 10  # Minor deduction
            if alert_level != "Critical":
                alert_message = "Elevated temperature. Needs attention."
                alert_level = "Attention"

        # Rule 2: Activity Check
        if activity_change < self.LOW_ACTIVITY:
            health_score -= 20  # Significant deduction
            if alert_level == "Healthy":
                 alert_message = f"Activity level decreased {abs(activity_change)}%."
                 alert_level = "Attention"
            elif alert_level == "Attention":
                 alert_message += f" & Major drop in activity."

        # Ensure score is not negative
        health_score = max(0, health_score)
        
        # --- Return Health Score and Alert [cite: 40, 43, 70] ---
        return {
            "health_score": health_score,
            "alert_level": alert_level,
            "alert_message": alert_message
        }

# --- Simulation of Data Input (From CSV/Simulator) --- [cite: 35, 36, 55]

# Sample Data (Mocking a row from a CSV input)
animal_1_data = {
    'animal_id': '214D',
    'temperature': 104.1,
    'activity_pct_change': -5, # 5% drop
    'feed_intake_change': 0
}

animal_2_data = {
    'animal_id': '305A',
    'temperature': 102.5,
    'activity_pct_change': -25, # 25% drop
    'feed_intake_change': -10
}

# --- Running the Simulation ---
checker = HealthRuleChecker()

# Process Animal 1 (High Temp, Low deduction for activity)
result_1 = checker.check_vitals(animal_1_data)
print(f"--- Processing Animal ID: {animal_1_data['animal_id']} ---")
print(f"Health Score: {result_1['health_score']}")
print(f"Alert Level: {result_1['alert_level']}")
print(f"Alert Message: {result_1['alert_message']}\n")

# Process Animal 2 (Normal Temp, Major deduction for activity)
result_2 = checker.check_vitals(animal_2_data)
print(f"--- Processing Animal ID: {animal_2_data['animal_id']} ---")
print(f"Health Score: {result_2['health_score']}")
print(f"Alert Level: {result_2['alert_level']}")
print(f"Alert Message: {result_2['alert_message']}")