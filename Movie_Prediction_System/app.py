# ============================================================
# Movie Rating Prediction System
# ============================================================
import tkinter as tk  # noqa: E402
from tkinter import ttk, messagebox  # noqa: E402
import pandas as pd  # noqa: E402
import pickle  # noqa: E402

# ============================================================
# Load Saved Files
# ============================================================

try:
    with open("best_movie_model.pkl", "rb") as file:
        model = pickle.load(file)

    with open("scaler.pkl", "rb") as file:
        scaler = pickle.load(file)

    with open("feature_columns.pkl", "rb") as file:
        feature_columns = pickle.load(file)

    with open("label_encoders.pkl", "rb") as file:
        label_encoders = pickle.load(file)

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

window.title("Movie Rating Prediction System")

window.geometry("700x700")

window.resizable(False, False)

window.configure(bg="#F4F6F7")

# ============================================================
# Application Title
# ============================================================

title = tk.Label(
    window,
    text="Movie Rating Prediction System",
    font=("Segoe UI", 20, "bold"),
    bg="#F4F6F7",
    fg="#2C3E50"
)

title.pack(pady=20)

subtitle = tk.Label(
    window,
    text="Predict IMDb Movie Ratings using Machine Learning",
    font=("Segoe UI", 11),
    bg="#F4F6F7",
    fg="#566573"
)

subtitle.pack()

# ============================================================
# Movie Information Frame
# ============================================================

input_frame = tk.LabelFrame(
    window,
    text="Movie Information",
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

year_var = tk.StringVar()

duration_var = tk.StringVar()

votes_var = tk.StringVar()

genre_var = tk.StringVar()

director_var = tk.StringVar()

actor1_var = tk.StringVar()

actor2_var = tk.StringVar()

actor3_var = tk.StringVar()

# ============================================================
# Prediction Result
# ============================================================

result_var = tk.StringVar()
result_var.set("Predicted IMDb Rating will appear here.")

# Year

ttk.Label(
    input_frame,
    text="Year"
).grid(row=0,column=0,padx=10,pady=8,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=year_var,
    width=25
).grid(row=0,column=1)

# Duration

ttk.Label(
    input_frame,
    text="Duration (Minutes)"
).grid(row=1,column=0,padx=10,pady=8,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=duration_var,
    width=25
).grid(row=1,column=1)

# Votes

ttk.Label(
    input_frame,
    text="Votes"
).grid(row=2,column=0,padx=10,pady=8,sticky="w")

ttk.Entry(
    input_frame,
    textvariable=votes_var,
    width=25
).grid(row=2,column=1)

# Genre

ttk.Label(
    input_frame,
    text="Genre"
).grid(row=3,column=0,padx=10,pady=8,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=genre_var,
    values=sorted(label_encoders["Genre"].classes_),
    state="readonly",
    width=23
).grid(row=3, column=1)

# Director

ttk.Label(
    input_frame,
    text="Director"
).grid(row=4,column=0,padx=10,pady=8,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=director_var,
    values=sorted(label_encoders["Director"].classes_),
    state="readonly",
    width=23
).grid(row=4, column=1)
# Actor 1

ttk.Label(
    input_frame,
    text="Actor 1"
).grid(row=5,column=0,padx=10,pady=8,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=actor1_var,
    values=sorted(label_encoders["Actor 1"].classes_),
    state="readonly",
    width=23
).grid(row=5, column=1)

# Actor 2

ttk.Label(
    input_frame,
    text="Actor 2"
).grid(row=6,column=0,padx=10,pady=8,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=actor2_var,
    values=sorted(label_encoders["Actor 2"].classes_),
    state="readonly",
    width=23
).grid(row=6, column=1)

# Actor 3

ttk.Label(
    input_frame,
    text="Actor 3"
).grid(row=7,column=0,padx=10,pady=8,sticky="w")

ttk.Combobox(
    input_frame,
    textvariable=actor3_var,
    values=sorted(label_encoders["Actor 3"].classes_),
    state="readonly",
    width=23
).grid(row=7, column=1)


# ============================================================
# Predict Movie Rating
# ============================================================

def predict_rating():

    try:

        # Read Numerical Inputs
        year = float(year_var.get())
        duration = float(duration_var.get())
        votes = float(votes_var.get())

        # Encode Categorical Inputs
        genre = label_encoders["Genre"].transform(
            [genre_var.get()]
        )[0]

        director = label_encoders["Director"].transform(
            [director_var.get()]
        )[0]

        actor1 = label_encoders["Actor 1"].transform(
            [actor1_var.get()]
        )[0]

        actor2 = label_encoders["Actor 2"].transform(
            [actor2_var.get()]
        )[0]

        actor3 = label_encoders["Actor 3"].transform(
            [actor3_var.get()]
        )[0]

        # Create Input DataFrame
        input_data = pd.DataFrame([[
            year,
            duration,
            votes,
            genre,
            director,
            actor1,
            actor2,
            actor3
        ]], columns=feature_columns)

        # Scale Input
        scaled_input = scaler.transform(input_data)

        # Predict Rating
        prediction = model.predict(scaled_input)[0]

        # Display Prediction
        result_var.set(
            f"⭐ Predicted IMDb Rating: {prediction:.2f} / 10"
        )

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
    text="Predict Rating",
    command=predict_rating,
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