# ============================================================
# Titanic Survival Prediction System
# ============================================================
print("APP STARTED")
import tkinter as tk  # noqa: E402
from tkinter import ttk, messagebox  # noqa: E402
import pandas as pd  # noqa: E402
import pickle  # noqa: E402

# ============================================================
# Load Saved Files
# ============================================================

try:
    with open("best_titanic_model.pkl", "rb") as file:
        model = pickle.load(file)

    with open("scaler.pkl", "rb") as file:
        scaler = pickle.load(file)

    with open("feature_columns.pkl", "rb") as file:
        feature_columns = pickle.load(file)

    with open("label_encoders.pkl", "rb") as file:
        encoders = pickle.load(file)

    print("All model files loaded successfully!")

except Exception as e:
    print("\nERROR LOADING FILES\n")
    print(e)
    raise
# ============================================================
# Main Window
# ============================================================

window = tk.Tk()
print("Window Created")

window.title("Titanic Survival Prediction System")

window.geometry("700x650")

window.resizable(False, False)

window.configure(bg="#F4F6F7")

# ============================================================
# Application Title
# ============================================================

title = tk.Label(
    window,
    text="Titanic Survival Prediction System",
    font=("Segoe UI", 20, "bold"),
    bg="#F4F6F7",
    fg="#2C3E50"
)

title.pack(pady=20)

subtitle = tk.Label(
    window,
    text="Predict Passenger Survival using Machine Learning",
    font=("Segoe UI", 11),
    bg="#F4F6F7",
    fg="#566573"
)

subtitle.pack()

# ============================================================
# Passenger Information Frame
# ============================================================

input_frame = tk.LabelFrame(
    window,
    text="Passenger Information",
    padx=20,
    pady=20,
    font=("Segoe UI",10,"bold"),
    bg="#F4F6F7"
)

input_frame.pack(
    padx=20,
    pady=20,
    fill="x"
)

# ============================================================
# Tkinter Variables
# ============================================================

pclass_var = tk.StringVar()

sex_var = tk.StringVar()

age_var = tk.StringVar()

sibsp_var = tk.StringVar()

parch_var = tk.StringVar()

fare_var = tk.StringVar()

embarked_var = tk.StringVar()

title_var = tk.StringVar()

# ============================================================
# Prediction Result
# ============================================================

result_var = tk.StringVar()
result_var.set("Prediction will appear here.")

# Passenger Class

ttk.Label(input_frame,text="Passenger Class").grid(row=0,column=0,padx=10,pady=10,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=pclass_var,
    values=[1,2,3],
    state="readonly",
    width=18
).grid(row=0,column=1)


# Gender

ttk.Label(input_frame,text="Gender").grid(row=1,column=0,padx=10,pady=10,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=sex_var,
    values=["female","male"],
    state="readonly",
    width=18
).grid(row=1,column=1)


# Age

ttk.Label(input_frame,text="Age").grid(row=2,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=age_var,
    width=20
).grid(row=2,column=1)


# Siblings / Spouse

ttk.Label(input_frame,text="Siblings / Spouse").grid(row=3,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=sibsp_var,
    width=20
).grid(row=3,column=1)


# Parents / Children

ttk.Label(input_frame,text="Parents / Children").grid(row=4,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=parch_var,
    width=20
).grid(row=4,column=1)


# Fare

ttk.Label(input_frame,text="Fare").grid(row=5,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=fare_var,
    width=20
).grid(row=5,column=1)


# Embarked

ttk.Label(input_frame,text="Embarked").grid(row=6,column=0,padx=10,pady=10,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=embarked_var,
    values=["C","Q","S"],
    state="readonly",
    width=18
).grid(row=6,column=1)


# Title

ttk.Label(input_frame,text="Title").grid(row=7,column=0,padx=10,pady=10,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=title_var,
    values=["Master","Miss","Mr","Mrs","Rare"],
    state="readonly",
    width=18
).grid(row=7,column=1)

# ============================================================
# Predict Survival
# ============================================================

def predict_survival():
    try:

        # Read Inputs
        pclass = int(pclass_var.get())
        sex = encoders["sex"].transform([sex_var.get()])[0]
        age = float(age_var.get())
        sibsp = int(sibsp_var.get())
        parch = int(parch_var.get())
        fare = float(fare_var.get())
        embarked = encoders["embarked"].transform([embarked_var.get()])[0]
        title = encoders["title"].transform([title_var.get()])[0]

        # Feature Engineering
        family_size = sibsp + parch + 1
        is_alone = 1 if family_size == 1 else 0

        # Create DataFrame
        input_data = pd.DataFrame([[
            pclass,
            sex,
            age,
            sibsp,
            parch,
            fare,
            embarked,
            family_size,
            is_alone,
            title
        ]], columns=feature_columns)

        # Scale
        scaled_input = scaler.transform(input_data)

        # Predict
        prediction = model.predict(scaled_input)[0]

        if prediction == 1:
            result_var.set("🟢 Prediction: SURVIVED")
        else:
            result_var.set("🔴 Prediction: DID NOT SURVIVE")

    except Exception as e:
        messagebox.showerror("Input Error", str(e))

 # ============================================================
# Predict Button
# ============================================================

predict_button = tk.Button(
    window,
    text="Predict Survival",
    command=predict_survival,
    font=("Segoe UI",12,"bold"),
    bg="#2E86C1",
    fg="white",
    padx=20,
    pady=8
)

predict_button.pack(pady=15)
# ============================================================
# Prediction Result
# ============================================================

result_label = tk.Label(
    window,
    textvariable=result_var,
    font=("Segoe UI",14,"bold"),
    bg="#F4F6F7"
)

result_label.pack(pady=10)       
print("Starting Mainloop")
window.mainloop()