from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'hospital-management-secret-key-2024'

# Auto-create DB if not exist
def init_db():
    conn = sqlite3.connect('patients.db')
    
    # First, check if table exists
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='patients'")
    table_exists = cursor.fetchone() is not None
    
    if not table_exists:
        # Create new table with all columns
        conn.execute('''CREATE TABLE patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            problem TEXT NOT NULL,
            admission_date TEXT,
            status TEXT DEFAULT 'Active',
            phone TEXT,
            address TEXT,
            doctor TEXT
        )''')
        print("Created new patients table with all columns")
    else:
        # Table exists, check and add missing columns
        cursor.execute("PRAGMA table_info(patients)")
        columns = [column[1] for column in cursor.fetchall()]
        
        # Add missing columns
        if 'problem' not in columns:
            conn.execute("ALTER TABLE patients ADD COLUMN problem TEXT")
            print("Added problem column to existing table")
        
        if 'admission_date' not in columns:
            conn.execute("ALTER TABLE patients ADD COLUMN admission_date TEXT")
            print("Added admission_date column to existing table")
        
        if 'status' not in columns:
            conn.execute("ALTER TABLE patients ADD COLUMN status TEXT DEFAULT 'Active'")
            print("Added status column to existing table")
            
        if 'phone' not in columns:
            conn.execute("ALTER TABLE patients ADD COLUMN phone TEXT")
            print("Added phone column to existing table")
            
        if 'address' not in columns:
            conn.execute("ALTER TABLE patients ADD COLUMN address TEXT")
            print("Added address column to existing table")
            
        if 'doctor' not in columns:
            conn.execute("ALTER TABLE patients ADD COLUMN doctor TEXT")
            print("Added doctor column to existing table")
    
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect('patients.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    try:
        patients = conn.execute("SELECT * FROM patients ORDER BY admission_date DESC").fetchall()
    except sqlite3.OperationalError:
        # If admission_date column doesn't exist, order by id
        patients = conn.execute("SELECT * FROM patients ORDER BY id DESC").fetchall()
    conn.close()
    return render_template('index.html', patients=patients)

@app.route('/add', methods=['POST'])
def add():
    try:
        name = request.form['name']
        age = int(request.form['age'])
        problem = request.form['problem']
        phone = request.form.get('phone', '')
        address = request.form.get('address', '')
        doctor = request.form.get('doctor', '')
        
        if not name or not problem or age <= 0:
            flash('Please fill all required fields correctly!', 'error')
            return redirect('/')
        
        conn = get_db_connection()
        try:
            conn.execute("INSERT INTO patients (name, age, problem, admission_date, phone, address, doctor) VALUES (?, ?, ?, ?, ?, ?, ?)", 
                        (name, age, problem, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), phone, address, doctor))
        except sqlite3.OperationalError as e:
            # Handle missing columns gracefully
            if 'phone' in str(e) or 'address' in str(e) or 'doctor' in str(e):
                conn.execute("INSERT INTO patients (name, age, problem, admission_date) VALUES (?, ?, ?, ?)", 
                            (name, age, problem, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
            elif 'problem' in str(e):
                conn.execute("INSERT INTO patients (name, age) VALUES (?, ?)", (name, age))
            elif 'admission_date' in str(e):
                conn.execute("INSERT INTO patients (name, age, problem) VALUES (?, ?, ?)", (name, age, problem))
            else:
                raise e
        conn.commit()
        conn.close()
        flash('Patient added successfully!', 'success')
    except ValueError:
        flash('Invalid age value!', 'error')
    except Exception as e:
        flash(f'Error adding patient: {str(e)}', 'error')
    
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    try:
        conn = get_db_connection()
        conn.execute("DELETE FROM patients WHERE id = ?", (id,))
        conn.commit()
        conn.close()
        flash('Patient deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting patient: {str(e)}', 'error')
    
    return redirect('/')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db_connection()
    
    if request.method == 'POST':
        try:
            name = request.form['name']
            age = int(request.form['age'])
            problem = request.form.get('problem', '')
            status = request.form.get('status', 'Active')
            phone = request.form.get('phone', '')
            address = request.form.get('address', '')
            doctor = request.form.get('doctor', '')
            
            if not name or age <= 0:
                flash('Please fill all required fields correctly!', 'error')
                return redirect(f'/edit/{id}')
            
            try:
                conn.execute("UPDATE patients SET name = ?, age = ?, problem = ?, status = ?, phone = ?, address = ?, doctor = ? WHERE id = ?", 
                            (name, age, problem, status, phone, address, doctor, id))
            except sqlite3.OperationalError as e:
                # Handle missing columns gracefully
                if 'phone' in str(e) or 'address' in str(e) or 'doctor' in str(e):
                    conn.execute("UPDATE patients SET name = ?, age = ?, problem = ?, status = ? WHERE id = ?", 
                                (name, age, problem, status, id))
                elif 'problem' in str(e) and 'status' in str(e):
                    conn.execute("UPDATE patients SET name = ?, age = ? WHERE id = ?", (name, age, id))
                elif 'problem' in str(e):
                    conn.execute("UPDATE patients SET name = ?, age = ?, status = ? WHERE id = ?", (name, age, status, id))
                elif 'status' in str(e):
                    conn.execute("UPDATE patients SET name = ?, age = ?, problem = ? WHERE id = ?", (name, age, problem, id))
                else:
                    raise e
            conn.commit()
            flash('Patient updated successfully!', 'success')
            return redirect('/')
        except ValueError:
            flash('Invalid age value!', 'error')
        except Exception as e:
            flash(f'Error updating patient: {str(e)}', 'error')
    
    patient = conn.execute("SELECT * FROM patients WHERE id = ?", (id,)).fetchone()
    conn.close()
    
    if patient is None:
        flash('Patient not found!', 'error')
        return redirect('/')
    
    return render_template('edit.html', patient=patient)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    if query:
        conn = get_db_connection()
        try:
            patients = conn.execute("SELECT * FROM patients WHERE name LIKE ? OR problem LIKE ? OR doctor LIKE ? ORDER BY admission_date DESC", 
                                   (f'%{query}%', f'%{query}%', f'%{query}%')).fetchall()
        except sqlite3.OperationalError:
            # If admission_date or problem column doesn't exist, order by id and search only name
            try:
                patients = conn.execute("SELECT * FROM patients WHERE name LIKE ? ORDER BY id DESC", 
                                       (f'%{query}%',)).fetchall()
            except sqlite3.OperationalError:
                patients = conn.execute("SELECT * FROM patients ORDER BY id DESC").fetchall()
        conn.close()
    else:
        patients = []
    
    return render_template('search.html', patients=patients, query=query)

@app.route('/reports')
def reports():
    conn = get_db_connection()
    
    # Get statistics
    total_patients = conn.execute("SELECT COUNT(*) FROM patients").fetchone()[0]
    active_patients = conn.execute("SELECT COUNT(*) FROM patients WHERE status = 'Active'").fetchone()[0]
    discharged_patients = conn.execute("SELECT COUNT(*) FROM patients WHERE status = 'Discharged'").fetchone()[0]
    
    # Get recent patients
    recent_patients = conn.execute("SELECT * FROM patients ORDER BY admission_date DESC LIMIT 10").fetchall()
    
    # Get patients by age group
    age_groups = conn.execute("""
        SELECT 
            CASE 
                WHEN age < 18 THEN 'Children (0-17)'
                WHEN age BETWEEN 18 AND 30 THEN 'Young Adults (18-30)'
                WHEN age BETWEEN 31 AND 50 THEN 'Adults (31-50)'
                WHEN age BETWEEN 51 AND 70 THEN 'Seniors (51-70)'
                ELSE 'Elderly (70+)'
            END as age_group,
            COUNT(*) as count
        FROM patients 
        GROUP BY age_group
        ORDER BY count DESC
    """).fetchall()
    
    conn.close()
    
    return render_template('reports.html', 
                         total_patients=total_patients,
                         active_patients=active_patients,
                         discharged_patients=discharged_patients,
                         recent_patients=recent_patients,
                         age_groups=age_groups)

@app.route('/export_patients')
def export_patients():
    conn = get_db_connection()
    patients = conn.execute("SELECT * FROM patients ORDER BY admission_date DESC").fetchall()
    conn.close()
    
    # Create CSV content
    csv_content = "ID,Name,Age,Problem,Admission Date,Status,Phone,Address,Doctor\n"
    for patient in patients:
        csv_content += f"{patient['id']},{patient['name']},{patient['age']},{patient['problem'] or 'N/A'},{patient['admission_date'] or 'N/A'},{patient['status'] or 'Active'},{patient.get('phone', 'N/A')},{patient.get('address', 'N/A')},{patient.get('doctor', 'N/A')}\n"
    
    return csv_content, 200, {'Content-Type': 'text/csv', 'Content-Disposition': 'attachment; filename=patients_report.csv'}

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
