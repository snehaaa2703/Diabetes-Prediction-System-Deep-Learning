from database.db import get_db_connection


def email_exists(email):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM users WHERE email=%s",
        (email,)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user


def register_user(full_name, email, password):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO users(full_name,email,password)
        VALUES(%s,%s,%s)
        """,
        (full_name, email, password)
    )

    conn.commit()

    cursor.close()
    conn.close()

def get_user_by_email(email):

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (email,)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user

def update_profile(email, full_name):

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET full_name=%s
        WHERE email=%s
        """,
        (
            full_name,
            email
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

def change_password(email, password):

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET password=%s
        WHERE email=%s
        """,
        (
            password,
            email
        )
    )

    conn.commit()

    cursor.close()
    conn.close()