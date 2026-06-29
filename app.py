from flask import Flask, render_template, request, redirect, flash, session, url_for

from werkzeug.security import generate_password_hash, check_password_hash

from ai.predict import predict_diabetes

from models.admin import (
    get_admin,
    get_all_users,
    get_all_predictions,
    dashboard_statistics,
    delete_user,
    delete_prediction
)

from models.user import (
    register_user,
    email_exists,
    get_user_by_email,
    update_profile,
    change_password
)

from models.prediction import (
    save_prediction,
    get_prediction_history,
    get_dashboard_statistics,
    get_recent_predictions
)

app = Flask(
    __name__,
    template_folder="app/templates",
    static_folder="app/static"
)

app.secret_key = "your_secret_key_here"

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        admin = get_admin(username)

        if admin and check_password_hash(admin["password"], password):

            session["admin"] = admin["username"]

            flash("Admin Login Successful!", "success")

            return redirect("/admin/dashboard")

        flash("Invalid Username or Password!", "danger")

        return redirect("/admin/login")

    return render_template("admin/login.html")

@app.route("/admin/dashboard")
def admin_dashboard():

    if "admin" not in session:

        return redirect("/admin/login")

    total_users, total_predictions, high_risk, low_risk = dashboard_statistics()

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_predictions=total_predictions,
        high_risk=high_risk,
        low_risk=low_risk
    )

@app.route("/admin/users")
def admin_users():

    if "admin" not in session:
        return redirect("/admin/login")

    users = get_all_users()

    return render_template(
        "admin/users.html",
        users=users
    )


@app.route("/admin/predictions")
def admin_predictions():

    if "admin" not in session:
        return redirect("/admin/login")

    predictions = get_all_predictions()

    return render_template(
        "admin/predictions.html",
        predictions=predictions
    )


@app.route("/admin/delete-user/<int:user_id>")
def admin_delete_user(user_id):

    if "admin" not in session:
        return redirect("/admin/login")

    delete_user(user_id)

    return redirect("/admin/users")


@app.route("/admin/delete-prediction/<int:prediction_id>")
def admin_delete_prediction(prediction_id):

    if "admin" not in session:
        return redirect("/admin/login")

    delete_prediction(prediction_id)

    return redirect("/admin/predictions")


# Home

@app.route("/")
def home():
    return render_template("home.html")



# Register

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        password = request.form["password"]

        if email_exists(email):

            flash("Email already exists!", "danger")
            return redirect("/register")

        hashed_password = generate_password_hash(password)

        register_user(
            full_name,
            email,
            hashed_password
        )

        flash("Registration Successful!", "success")

        return redirect("/login")

    return render_template("register.html")



# Login

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = get_user_by_email(email)

        if user and check_password_hash(user["password"], password):

            session["user_email"] = user["email"]
            session["user_name"] = user["full_name"]

            flash("Login Successful!", "success")

            return redirect("/dashboard")

        flash("Invalid Email or Password!", "danger")

        return redirect("/login")

    return render_template("login.html")



# Dashboard

@app.route("/dashboard")
def dashboard():

    if "user_email" not in session:
        return redirect("/login")

    total, high, low = get_dashboard_statistics(
        session["user_email"]
    )

    recent_predictions = get_recent_predictions(
        session["user_email"]
    )

    return render_template(
        "dashboard.html",
        user_name=session["user_name"],
        total=total,
        high=high,
        low=low,
        recent_predictions=recent_predictions
    )



# Prediction

@app.route("/prediction", methods=["GET", "POST"])
def prediction():

    if "user_email" not in session:
        return redirect("/login")

    if request.method == "POST":

        pregnancies = int(request.form["pregnancies"])
        glucose = int(request.form["glucose"])
        blood_pressure = int(request.form["blood_pressure"])
        skin_thickness = int(request.form["skin_thickness"])
        insulin = int(request.form["insulin"])
        bmi = float(request.form["bmi"])
        dpf = float(request.form["dpf"])
        age = int(request.form["age"])

        data = [
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            dpf,
            age
        ]

        prediction, confidence = predict_diabetes(data)

        save_prediction(
            session["user_email"],
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            dpf,
            age,
            prediction,
            confidence
        )

        return render_template(
            "prediction.html",
            user_name=session["user_name"],
            prediction=prediction,
            confidence=confidence
        )

    return render_template(
        "prediction.html",
        user_name=session["user_name"]
    )



# Prediction History

@app.route("/history")
def history():

    if "user_email" not in session:
        return redirect("/login")

    predictions = get_prediction_history(
        session["user_email"]
    )

    return render_template(
        "history.html",
        user_name=session["user_name"],
        predictions=predictions
    )


@app.route("/profile", methods=["GET", "POST"])
def profile():

    if "user_email" not in session:
        return redirect("/login")

    user = get_user_by_email(
        session["user_email"]
    )

    if request.method == "POST":

        full_name = request.form["full_name"]

        update_profile(
            session["user_email"],
            full_name
        )

        session["user_name"] = full_name

        flash(
            "Profile Updated Successfully!",
            "success"
        )

        return redirect("/profile")

    return render_template(
        "profile.html",
        user=user
    )

@app.route("/change-password", methods=["GET", "POST"])
def change_password_page():

    if "user_email" not in session:
        return redirect("/login")

    if request.method == "POST":

        current_password = request.form["current_password"]
        new_password = request.form["new_password"]
        confirm_password = request.form["confirm_password"]

        user = get_user_by_email(session["user_email"])

        if not check_password_hash(
            user["password"],
            current_password
        ):

            flash("Current Password is incorrect.", "danger")

            return redirect("/change-password")

        if new_password != confirm_password:

            flash("Passwords do not match.", "danger")

            return redirect("/change-password")

        hashed_password = generate_password_hash(new_password)

        change_password(
            session["user_email"],
            hashed_password
        )

        flash(
            "Password Changed Successfully!",
            "success"
        )

        return redirect("/profile")

    return render_template(
        "change_password.html"
    )


# Logout

@app.route("/logout")
def logout():

    session.clear()

    flash("Logged out successfully.", "success")

    return redirect("/login")



# Run App

if __name__ == "__main__":
    app.run(debug=True)