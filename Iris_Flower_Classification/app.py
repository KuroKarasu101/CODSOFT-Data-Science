# ============================================================
# Iris Flower Classification System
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
    with open("best_iris_model.pkl", "rb") as file:
        model = pickle.load(file)

    with open("scaler.pkl", "rb") as file:
        scaler = pickle.load(file)

    with open("feature_columns.pkl", "rb") as file:
        feature_columns = pickle.load(file)

    with open("label_encoder.pkl", "rb") as file:
        label_encoder = pickle.load(file)
    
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

window.title("Iris Flower Classification System")

window.geometry("650x500")

window.resizable(False, False)

window.configure(bg="#F4F6F7")

# ============================================================
# Application Title
# ============================================================

title = tk.Label(
    window,
    text="Iris Flower Classification System",
    font=("Segoe UI", 20, "bold"),
    bg="#F4F6F7",
    fg="#2C3E50"
)

title.pack(pady=20)

subtitle = tk.Label(
    window,
    text="Predict Iris Flower Species using Machine Learning",
    font=("Segoe UI", 11),
    bg="#F4F6F7",
    fg="#566573"
)

subtitle.pack()

# ============================================================
# Flower Measurement Frame
# ============================================================

input_frame = tk.LabelFrame(
    window,
    text="Flower Measurements",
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

sepal_length_var = tk.StringVar()

sepal_width_var = tk.StringVar()

petal_length_var = tk.StringVar()

petal_width_var = tk.StringVar()

# ============================================================
# Prediction Result
# ============================================================

result_var = tk.StringVar()
result_var.set("Predicted flower species will appear here.")

# Sepal Length

ttk.Label(
    input_frame,
    text="Sepal Length"
).grid(row=0,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=sepal_length_var,
    width=20
).grid(row=0,column=1)

# Sepal Width

ttk.Label(
    input_frame,
    text="Sepal Width"
).grid(row=1,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=sepal_width_var,
    width=20
).grid(row=1,column=1)

# Petal Length

ttk.Label(
    input_frame,
    text="Petal Length"
).grid(row=2,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=petal_length_var,
    width=20
).grid(row=2,column=1)

# Petal Width

ttk.Label(
    input_frame,
    text="Petal Width"
).grid(row=3,column=0,padx=10,pady=10,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=petal_width_var,
    width=20
).grid(row=3,column=1)

# ============================================================
# Predict Iris Species
# ============================================================

def predict_species():

    try:

        # Read User Inputs
        sepal_length = float(sepal_length_var.get())
        sepal_width = float(sepal_width_var.get())
        petal_length = float(petal_length_var.get())
        petal_width = float(petal_width_var.get())

        # Create Input DataFrame
        input_data = pd.DataFrame([[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]], columns=feature_columns)

        # Scale Input
        scaled_input = scaler.transform(input_data)

        # Predict Species
        prediction = model.predict(scaled_input)[0]

        # Convert Numerical Label Back to Species Name
        species = label_encoder.inverse_transform([prediction])[0]

        # Display Prediction
        result_var.set(f"🌸 Predicted Species: {species}")

    except ValueError:

        messagebox.showerror(
            "Input Error",
            "Please enter valid numerical values."
        )

    except Exception as e:

        messagebox.showerror(
            "Prediction Error",
            str(e)
        )

 # ============================================================
# Predict Button
# ============================================================

predict_button = tk.Button(
    window,
    text="Predict Iris Species",
    command=predict_species,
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