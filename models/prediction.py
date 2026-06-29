from database.db import get_db_connection


def save_prediction(
    user_email,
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
):

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO predictions(
        user_email,
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        age,
        prediction,
        confidence
        )

        VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,

        (
            user_email,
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
    )

    conn.commit()

    cursor.close()

    conn.close()


def get_prediction_history(user_email):

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
    """
    SELECT *
    FROM predictions
    WHERE user_email=%s
    ORDER BY created_at DESC
    """,
    (user_email,)
)

    predictions = cursor.fetchall()

    cursor.close()
    conn.close()

    return predictions

def get_dashboard_statistics(user_email):

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    # Total Predictions
    cursor.execute(
        """
        SELECT COUNT(*) AS total
        FROM predictions
        WHERE user_email=%s
        """,
        (user_email,)
    )

    total = cursor.fetchone()["total"]

    # High Risk
    cursor.execute(
        """
        SELECT COUNT(*) AS high
        FROM predictions
        WHERE user_email=%s
        AND prediction='High Risk'
        """,
        (user_email,)
    )

    high = cursor.fetchone()["high"]

    # Low Risk
    cursor.execute(
        """
        SELECT COUNT(*) AS low
        FROM predictions
        WHERE user_email=%s
        AND prediction='Low Risk'
        """,
        (user_email,)
    )

    low = cursor.fetchone()["low"]

    cursor.close()
    conn.close()

    return total, high, low

def get_recent_predictions(user_email):

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
    """
    SELECT
        glucose,
        bmi,
        age,
        prediction,
        confidence,
        created_at
    FROM predictions
    WHERE user_email=%s
    ORDER BY created_at DESC
    LIMIT 5
    """,
    (user_email,)
)
    predictions = cursor.fetchall()

    cursor.close()
    conn.close()

    return predictions