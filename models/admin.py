from database.db import get_db_connection


def get_admin(username):

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM admin WHERE username=%s",
        (username,)
    )

    admin = cursor.fetchone()

    cursor.close()
    conn.close()

    return admin


def get_all_users():

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT
            id,
            full_name,
            email
        FROM users
        ORDER BY id DESC
        """
    )

    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return users


def get_all_predictions():

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM predictions
        ORDER BY created_at DESC
        """
    )

    predictions = cursor.fetchall()

    cursor.close()
    conn.close()

    return predictions


def dashboard_statistics():

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM predictions")
    total_predictions = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM predictions WHERE prediction='High Risk'"
    )
    high_risk = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM predictions WHERE prediction='Low Risk'"
    )
    low_risk = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return (
        total_users,
        total_predictions,
        high_risk,
        low_risk
    )

def delete_user(user_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM users WHERE id=%s",
        (user_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()


def delete_prediction(prediction_id):

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM predictions WHERE id=%s",
        (prediction_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()