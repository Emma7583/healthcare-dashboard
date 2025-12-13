# ============================================
# HEALTHCARE DASHBOARD FOR POLICY MAKERS
# Building Real Projects With Python
# By Emmanuel Owusu Adu
# ============================================

from flask import Flask, render_template, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("healthcare.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_database():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS disease_cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease TEXT NOT NULL,
            region TEXT NOT NULL,
            cases INTEGER NOT NULL,
            deaths INTEGER NOT NULL,
            recovered INTEGER NOT NULL,
            report_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vaccination_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            region TEXT NOT NULL,
            vaccine_type TEXT NOT NULL,
            doses_administered INTEGER NOT NULL,
            target_population INTEGER NOT NULL,
            report_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hospital_capacity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            region TEXT NOT NULL,
            hospital_name TEXT NOT NULL,
            total_beds INTEGER NOT NULL,
            occupied_beds INTEGER NOT NULL,
            available_beds INTEGER NOT NULL,
            report_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS health_alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alert_type TEXT NOT NULL,
            region TEXT NOT NULL,
            description TEXT NOT NULL,
            severity TEXT NOT NULL,
            alert_date TEXT NOT NULL
        )
    """)

    conn.commit()
    seed_data(cursor, conn)
    conn.close()

def seed_data(cursor, conn):
    cursor.execute("SELECT COUNT(*) FROM disease_cases")
    if cursor.fetchone()[0] > 0:
        return

    disease_data = [
        ("Malaria", "Greater Accra", 1245, 23, 1180, "2026-01-15"),
        ("Malaria", "Ashanti", 2341, 45, 2200, "2026-01-15"),
        ("Malaria", "Northern", 3102, 67, 2890, "2026-01-15"),
        ("Malaria", "Western", 876, 12, 830, "2026-01-15"),
        ("Malaria", "Eastern", 1567, 34, 1490, "2026-01-15"),
        ("Cholera", "Greater Accra", 234, 8, 210, "2026-01-15"),
        ("Cholera", "Ashanti", 156, 5, 140, "2026-01-15"),
        ("Cholera", "Northern", 445, 18, 390, "2026-01-15"),
        ("Cholera", "Western", 89, 2, 85, "2026-01-15"),
        ("Cholera", "Eastern", 178, 6, 160, "2026-01-15"),
        ("Tuberculosis", "Greater Accra", 567, 34, 490, "2026-01-15"),
        ("Tuberculosis", "Ashanti", 423, 28, 370, "2026-01-15"),
        ("Tuberculosis", "Northern", 312, 21, 270, "2026-01-15"),
        ("Tuberculosis", "Western", 198, 12, 175, "2026-01-15"),
        ("Tuberculosis", "Eastern", 289, 19, 250, "2026-01-15"),
        ("COVID-19", "Greater Accra", 892, 45, 820, "2026-01-15"),
        ("COVID-19", "Ashanti", 634, 32, 580, "2026-01-15"),
        ("COVID-19", "Northern", 423, 28, 380, "2026-01-15"),
        ("COVID-19", "Western", 312, 18, 280, "2026-01-15"),
        ("COVID-19", "Eastern", 445, 25, 400, "2026-01-15"),
    ]

    cursor.executemany("""
        INSERT INTO disease_cases (disease, region, cases, deaths, recovered, report_date)
        VALUES (?, ?, ?, ?, ?, ?)
    """, disease_data)

    vaccination_data = [
        ("Greater Accra", "COVID-19", 850000, 1200000, "2026-01-15"),
        ("Ashanti", "COVID-19", 720000, 1100000, "2026-01-15"),
        ("Northern", "COVID-19", 340000, 800000, "2026-01-15"),
        ("Western", "COVID-19", 290000, 600000, "2026-01-15"),
        ("Eastern", "COVID-19", 410000, 700000, "2026-01-15"),
        ("Greater Accra", "Malaria", 620000, 1200000, "2026-01-15"),
        ("Ashanti", "Malaria", 510000, 1100000, "2026-01-15"),
        ("Northern", "Malaria", 280000, 800000, "2026-01-15"),
        ("Western", "Malaria", 210000, 600000, "2026-01-15"),
        ("Eastern", "Malaria", 330000, 700000, "2026-01-15"),
    ]

    cursor.executemany("""
        INSERT INTO vaccination_data (region, vaccine_type, doses_administered, target_population, report_date)
        VALUES (?, ?, ?, ?, ?)
    """, vaccination_data)

    hospital_data = [
        ("Greater Accra", "Korle Bu Teaching Hospital", 2000, 1750, 250, "2026-01-15"),
        ("Greater Accra", "Ridge Hospital", 500, 420, 80, "2026-01-15"),
        ("Ashanti", "Komfo Anokye Teaching Hospital", 1200, 1050, 150, "2026-01-15"),
        ("Ashanti", "Manhyia District Hospital", 300, 245, 55, "2026-01-15"),
        ("Northern", "Tamale Teaching Hospital", 600, 540, 60, "2026-01-15"),
        ("Western", "Effia Nkwanta Regional Hospital", 400, 320, 80, "2026-01-15"),
        ("Eastern", "Koforidua Regional Hospital", 350, 290, 60, "2026-01-15"),
    ]

    cursor.executemany("""
        INSERT INTO hospital_capacity (region, hospital_name, total_beds, occupied_beds, available_beds, report_date)
        VALUES (?, ?, ?, ?, ?, ?)
    """, hospital_data)

    alert_data = [
        ("Outbreak", "Northern", "Malaria cases exceeding seasonal average by 40% in Northern Region", "High", "2026-01-14"),
        ("Capacity", "Greater Accra", "Korle Bu Teaching Hospital at 87.5% bed capacity", "Medium", "2026-01-15"),
        ("Vaccination", "Northern", "COVID-19 vaccination coverage below 50% target in Northern Region", "High", "2026-01-13"),
        ("Outbreak", "Greater Accra", "Cholera cases reported in Accra Metropolitan area", "Medium", "2026-01-12"),
        ("Capacity", "Ashanti", "Komfo Anokye Teaching Hospital at 87.5% bed capacity", "Medium", "2026-01-15"),
    ]

    cursor.executemany("""
        INSERT INTO health_alerts (alert_type, region, description, severity, alert_date)
        VALUES (?, ?, ?, ?, ?)
    """, alert_data)

    conn.commit()


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/summary")
def get_summary():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(cases) as total_cases, SUM(deaths) as total_deaths, SUM(recovered) as total_recovered FROM disease_cases")
    totals = cursor.fetchone()

    cursor.execute("SELECT COUNT(*) as total_hospitals, SUM(total_beds) as total_beds, SUM(available_beds) as available_beds FROM hospital_capacity")
    hospitals = cursor.fetchone()

    cursor.execute("SELECT COUNT(*) as total_alerts FROM health_alerts")
    alerts = cursor.fetchone()

    conn.close()

    return jsonify({
        "total_cases": totals["total_cases"],
        "total_deaths": totals["total_deaths"],
        "total_recovered": totals["total_recovered"],
        "total_hospitals": hospitals["total_hospitals"],
        "total_beds": hospitals["total_beds"],
        "available_beds": hospitals["available_beds"],
        "total_alerts": alerts["total_alerts"]
    })


@app.route("/api/disease-cases")
def get_disease_cases():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT disease, SUM(cases) as total_cases, SUM(deaths) as total_deaths, SUM(recovered) as total_recovered
        FROM disease_cases
        GROUP BY disease
        ORDER BY total_cases DESC
    """)
    data = cursor.fetchall()
    conn.close()

    return jsonify([dict(row) for row in data])


@app.route("/api/cases-by-region")
def get_cases_by_region():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT region, SUM(cases) as total_cases
        FROM disease_cases
        GROUP BY region
        ORDER BY total_cases DESC
    """)
    data = cursor.fetchall()
    conn.close()

    return jsonify([dict(row) for row in data])


@app.route("/api/vaccination")
def get_vaccination():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT region, vaccine_type,
               SUM(doses_administered) as doses_administered,
               SUM(target_population) as target_population,
               ROUND(CAST(SUM(doses_administered) AS FLOAT) / SUM(target_population) * 100, 1) as coverage_percentage
        FROM vaccination_data
        GROUP BY region, vaccine_type
        ORDER BY region
    """)
    data = cursor.fetchall()
    conn.close()

    return jsonify([dict(row) for row in data])


@app.route("/api/hospital-capacity")
def get_hospital_capacity():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT hospital_name, region, total_beds, occupied_beds, available_beds,
               ROUND(CAST(occupied_beds AS FLOAT) / total_beds * 100, 1) as occupancy_rate
        FROM hospital_capacity
        ORDER BY occupancy_rate DESC
    """)
    data = cursor.fetchall()
    conn.close()

    return jsonify([dict(row) for row in data])


@app.route("/api/alerts")
def get_alerts():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM health_alerts
        ORDER BY alert_date DESC
    """)
    data = cursor.fetchall()
    conn.close()

    return jsonify([dict(row) for row in data])


if __name__ == "__main__":
    create_database()
    print("Healthcare Dashboard starting...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    app.run(debug=True)
