from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
import mysql.connector
from mysql.connector import Error
from werkzeug.security import generate_password_hash, check_password_hash
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"

# =====================================================
# DATABASE CONNECTION
# =====================================================

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="ra1158",
            database="my_job_portal_db1"
        )

        print("Connection object:", conn)

        if conn.is_connected():
            print("✅ Database Connected")
            return conn
        else:
            print("❌ Not connected")
            return None

    except Error as e:
        print("❌ Database Error:", e)
        return None

# =====================================================
# AUTH HELPERS
# =====================================================

def admin_required():
    if "admin" not in session:
        return False
    return True

def login_required():
    if "user_id" not in session:
        return False
    return True

# =====================================================
# USER AUTHENTICATION
# =====================================================

@app.route("/")
def index():
    return redirect(url_for("user_login"))

# ---------------- Login ----------------
@app.route("/user_login", methods=["GET", "POST"])
def user_login():
    if request.method == "POST":
        email = request.form.get("email", "").lower().strip()
        password = request.form.get("password", "").strip()

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE LOWER(email)=%s", (email,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['name']
            session['email'] = user['email']
            flash("Login successful!", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid email or password", "danger")

    return render_template("user_login.html")

# ---------------- Registration ----------------
@app.route("/user_registration", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").lower().strip()
        password = request.form.get("password", "").strip()
        confirm_password = request.form.get("confirmPassword", "").strip()

        if not all([name, email, password, confirm_password]):
            flash("All fields are required", "danger")
            return render_template("user_registration.html")

        if password != confirm_password:
            flash("Passwords do not match", "danger")
            return render_template("user_registration.html")

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT id FROM users WHERE LOWER(email)=%s", (email,))
        if cursor.fetchone():
            conn.close()
            flash("Email already registered", "danger")
            return render_template("user_registration.html")

        hashed_password = generate_password_hash(password)
        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
            (name, email, hashed_password)
        )
        conn.commit()
        conn.close()

        flash("Registration successful! Please login.", "success")
        return redirect(url_for("user_login"))

    return render_template("user_registration.html")

# ---------------- Home ----------------
@app.route("/home")
def home():
    if 'username' not in session:
        return redirect(url_for("user_login"))
    return render_template("home.html", username=session['username'])

# ---------------- Dashboard ----------------
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT interviews.*, jobs.title
        FROM interviews
        JOIN applications ON interviews.application_id = applications.id
        JOIN jobs ON applications.job_id = jobs.id
        WHERE applications.user_id = %s
        ORDER BY interview_date ASC
    """, (user_id,))

    interviews = cursor.fetchall()
    conn.close()

    return render_template("home.html", interviews=interviews)

@app.route('/forget_password')
def forget_password():
    return render_template('forget_password.html')

# ---------------- Run App ----------------

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/career')
def careers():
    return render_template('career.html')

@app.route('/faq')
def faqs():
    return render_template('faq.html')

@app.route('/search', methods=['GET'])
def search1():
    query = request.args.get('q')
    return render_template('search.html', query=query)

@app.route('/software_job')
def software():
    return render_template('software_job.html')

@app.route('/python')
def python1():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Python Developer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("python.html", job_data=job_data)

@app.route('/java')
def java1():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Java Developer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("java.html", job_data=job_data)


@app.route('/frontendview')
def frontendview1():
     conn = get_db_connection()
     cursor = conn.cursor(dictionary=True)
     cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Frontend Developer",))
     job_data = cursor.fetchone()
     conn.close()
     return render_template("frontendview.html", job_data=job_data)

@app.route('/software')
def job():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Software Engineer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("software.html", job_data=job_data)

@app.route('/dataanalyst')
def data():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Data Analyst",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("dataanalyst.html", job_data=job_data)

    
@app.route('/it_network')
def it():
     return render_template('it_network.html')
    
@app.route('/networkengineer')
def network():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Network Engineer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("networkengineer.html", job_data=job_data)

@app.route('/system')
def system():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("System Administrator",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("system.html", job_data=job_data)

@app.route('/itsupport')
def itsupport():
     conn = get_db_connection()
     cursor = conn.cursor(dictionary=True)
     cursor.execute("SELECT * FROM jobs WHERE title = %s", ("IT Support Engineer",))
     job_data = cursor.fetchone()
     conn.close()
     return render_template("itsupport.html", job_data=job_data)

@app.route('/cyber')
def cyber():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Cyber Security Analyst",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("cyber.html", job_data=job_data)

@app.route('/cloud')
def cloud():
     conn = get_db_connection()
     cursor = conn.cursor(dictionary=True)
     cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Cloud Engineer",))
     job_data = cursor.fetchone()
     conn.close()
     return render_template("cloud.html", job_data=job_data)

@app.route('/marketingjob')
def marketingjob():
    return render_template('marketingjob.html')
    
@app.route('/digital')
def digital_marketer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Digital Marketer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("digital.html", job_data=job_data)


@app.route('/seo')
def seo_executive():
   conn = get_db_connection()
   cursor = conn.cursor(dictionary=True)
   cursor.execute("SELECT * FROM jobs WHERE title = %s", ("SEO Executive",))
   job_data = cursor.fetchone()
   conn.close()
   return render_template("seo.html", job_data=job_data)

@app.route('/socialmedia')
def social_media_manager():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Social Media Manager",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("socialmedia.html", job_data=job_data)
    
@app.route('/marketing')
def marketing_executive():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Marketing Executive",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("marketing.html", job_data=job_data)
    
@app.route('/content')
def content_marketer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Content Marketer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("content.html", job_data=job_data)
   
@app.route('/medicaljob')
def medical():
    return render_template('medicaljob.html')

@app.route('/doctor')
def doctor():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Doctor / Physician",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("doctor.html", job_data=job_data)

@app.route('/nurse')
def nurse():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Nurse",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("nurse.html", job_data=job_data)

@app.route('/pharmacist')
def pharmacist():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Pharmacist",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("pharmacist.html", job_data=job_data)

@app.route('/lab')
def lab_technician():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Lab Technician",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("lab.html", job_data=job_data)

@app.route('/medicalassist')
def medical_assistant():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Medical Assistant",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("medicalassist.html", job_data=job_data)

@app.route('/mediajob')
def mediajob():
    return render_template('mediajob.html')

@app.route('/content1')
def content_creator():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Content Creator",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("content_create.html", job_data=job_data)
    

@app.route('/video')
def video_editor():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Video Editor",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("video.html", job_data=job_data)
    
@app.route('/social_influncer')
def social_influencer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Social Media Influencer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("social_influncer.html", job_data=job_data)
    
@app.route('/photographer')
def photographer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Photographer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("photographer.html", job_data=job_data)
    
@app.route('/animation')
def animation():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Animator",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("animation.html", job_data=job_data)

@app.route('/designjob')
def design():
    return render_template('designjob.html')

@app.route('/ulux')
def uiux_designer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("UI/UX Designer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("ulux.html", job_data=job_data)

@app.route('/graphic')
def graphic_designer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Graphic Designer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("graphic.html", job_data=job_data)

@app.route('/product')
def product_designer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Product Designer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("product.html", job_data=job_data)

@app.route('/visual')
def visual_designer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Visual Designer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("visual.html", job_data=job_data)

@app.route('/interactive')
def interactive_designer():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Interaction Designer",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("interactive.html", job_data=job_data)

@app.route('/financejob')
def financejob():
    return render_template('financejob.html')

@app.route('/accounted')
def accountant():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Accountant",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("accounted.html", job_data=job_data)

@app.route('/financialassistant')
def financial_analyst():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Financial Analyst",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("financialassistant.html", job_data=job_data)

    
@app.route('/banking')
def banking_executive():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Banking Executive",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("bank.html", job_data=job_data)
    
@app.route('/account')
def accounts_executive():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Accounts Executive",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("accountexcutive.html", job_data=job_data)

@app.route('/tax')
def tax_consultant():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs WHERE title = %s", ("Tax Consultant",))
    job_data = cursor.fetchone()
    conn.close()
    return render_template("tax.html", job_data=job_data)


    

@app.route('/interview_mistackes')
def interview_mistackes():
    return render_template('interview_mistackes.html')

@app.route('/perfect_resume')
def perfect_resume():
    return render_template('perfect_resume.html')

@app.route('/build_confident')
def build_confident():
    return render_template('build_confident.html')

@app.route('/skill')
def skill():
    return render_template('skill.html')

@app.route('/remote')
def remote():
    return render_template('remote.html')

@app.route('/interview_prep')
def interview_prep():
    return render_template('interview_prep.html')

@app.route('/raises')
def raises ():
    return render_template('raises.html')

@app.route('/time_management')
def time_management ():
    return render_template('time_management.html')

@app.route('/communication')
def communication ():
    return render_template('communication.html')

@app.route('/interview_prep1')
def interview_prep1 ():
    return render_template('interview_prep.html')



@app.route('/network')
def networking ():
    return render_template('network.html')

@app.route('/work')
def work ():
    return render_template('work balance.html')

@app.route('/career_growth')
def career_growth ():
    return render_template('career growth.html')

@app.route('/communication1')
def communication1 ():
    return render_template('communication.html')

@app.route('/profile')
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE id=%s", (user_id,))
    user = cursor.fetchone()

    conn.close()

    return render_template('my_profile.html', user=user)

@app.route('/update_profile', methods=['POST'])
def update_profile():

    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE users 
        SET name=%s, email=%s, phone=%s 
        WHERE id=%s
    """, (name, email, phone, user_id))

    conn.commit()
    conn.close()

    return redirect(url_for('profile'))

@app.route('/resume_writing', methods=['GET','POST'])
def resume_writing():
    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        phone = request.form['phone']
        education = request.form['education']
        skills = request.form['skills']
        experience = request.form['experience']

        return render_template('resume_preview.html',
                               fullname=fullname,
                               email=email,
                               phone=phone,
                               education=education,
                               skills=skills,
                               experience=experience)

    return render_template('resume_write.html')

@app.route('/logout')
def logout1():
    session.clear()
    return redirect(url_for('user_login'))











# ----------ADMIN DASHBOARD------------

@app.route("/apply/<int:job_id>", methods=["GET", "POST"])
def apply_job(job_id):

    if "user_id" not in session:
        return redirect(url_for("user_login"))

    if request.method == "POST":
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO applications (user_id, job_id, status) VALUES (%s,%s,'Pending')",
            (session["user_id"], job_id)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    return render_template("applyjob.html", job_id=job_id)


@app.route("/admin/schedule/<int:app_id>", methods=["GET", "POST"])
def schedule(app_id):

    conn = get_db_connection()

    if conn is None:
        return "Database connection failed"

    cursor = conn.cursor(dictionary=True)

    # ================= POST =================
    if request.method == "POST":

        interview_date = request.form["interview_date"]
        interview_time = request.form["interview_time"]
        mode = request.form["mode"]
        location = request.form["location"]

        cursor.execute("""
            INSERT INTO interviews
            (application_id, interview_date, interview_time, mode, location)
            VALUES (%s, %s, %s, %s, %s)
        """, (app_id, interview_date, interview_time, mode, location))

        cursor.execute("""
            UPDATE applications
            SET status = 'Interview Scheduled'
            WHERE id = %s
        """, (app_id,))

        conn.commit()

        cursor.close()
        conn.close()

        flash("Interview Scheduled Successfully!")
        return redirect(url_for("admin_applications"))

    # ================= GET =================
    cursor.execute("SELECT * FROM applications WHERE id = %s", (app_id,))
    application = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("schedule_interview.html", application=application)
# =====================================================
# ADMIN SECTION
# =====================================================

@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    print("Inside admin_login")

    if request.method == "POST":
        print("POST request received")

        username = request.form.get("username")
        password = request.form.get("password")

        print("Username:", username)
        print("Password:", password)

        if username == "admin" and password == "admin123":
            print("Login success")
            session["admin"] = True
            print("Session set:", session.get("admin"))
            return redirect(url_for("admin_dashboard"))
        else:
            print("Login failed")
            flash("Invalid admin credentials")

    return render_template('admin_login.html')

@app.route("/admin/dashboard")
def admin_dashboard():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Counts for cards
    cursor.execute("SELECT COUNT(*) AS count FROM jobs")
    jobs_count = cursor.fetchone()['count']

    cursor.execute("SELECT COUNT(*) AS count FROM applications")
    apps_count = cursor.fetchone()['count']

    cursor.execute("SELECT COUNT(*) AS count FROM users")
    users_count = cursor.fetchone()['count']

    cursor.execute("SELECT COUNT(*) AS count FROM admins")
    admins_count = cursor.fetchone()['count']

    # Fetch distinct categories for Add Job links
    cursor.execute("SELECT DISTINCT category FROM jobs")
    categories = cursor.fetchall()  

    conn.close()

    return render_template(
        "admin_dashboard.html",
        jobs=jobs_count,
        apps=apps_count,
        users=users_count,
        admins=admins_count,
        categories=categories
    )
@app.route("/admin/jobs")
def manage_jobs():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM jobs")
    jobs = cursor.fetchall()
    conn.close()
    return render_template("manage.html", jobs=jobs)

@app.route("/admin/applications")
def admin_applications():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
    SELECT applications.id,
           users.name AS user_name,
           users.email AS email,
           jobs.title AS job_title,
           applications.status
    FROM applications
    JOIN users ON applications.user_id = users.id
    JOIN jobs ON applications.job_id = jobs.id
    """)

    applications = cursor.fetchall()
    conn.close()

    return render_template("applications.html",
                           applications=applications)


@app.route("/admin/add-job", methods=["GET", "POST"])
def add_job():
    if request.method == "POST":
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO jobs (title, company, location, status) VALUES (%s, %s, %s, %s)",
            (request.form["title"],
             request.form["company"],
             request.form["location"],
             request.form["status"])
        )
        conn.commit()
        conn.close()
        flash("✅ Job added successfully!")  # <-- flash message
        return redirect(url_for("admin_dashboard"))  # redirect to same page

    return render_template("add_job.html")


@app.route("/delete_job/<int:job_id>", methods=["POST"])
def delete_job(job_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM jobs WHERE id = %s", (job_id,))
    conn.commit()

    cursor.close()
    conn.close()

    flash("Job deleted successfully!", "success")
    return redirect(url_for("manage_jobs"))

@app.route("/admin/edit-job/<int:job_id>", methods=["GET", "POST"])
def edit_job(job_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        cursor.execute("""
            UPDATE jobs 
            SET title=%s, company=%s, location=%s, status=%s
            WHERE id=%s
        """, (
            request.form["title"],
            request.form["company"],
            request.form["location"],
            request.form["status"],
            job_id
        ))
        conn.commit()
        conn.close()
        return redirect(url_for("manage_jobs"))   # ✅ MUST RETURN

    cursor.execute("SELECT * FROM jobs WHERE id=%s", (job_id,))
    job = cursor.fetchone()
    conn.close()

    return render_template("edit_job.html", job=job)   # ✅ MUST RETURN

@app.route("/admin/update-status/<int:app_id>", methods=["POST"])
def update_status(app_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    new_status = request.form["status"]

    cursor.execute("""
        UPDATE applications
        SET status=%s
        WHERE id=%s
    """, (new_status, app_id))

    conn.commit()
    conn.close()

    return redirect(url_for("admin_applications"))

@app.route('/admin/view_job/<int:job_id>')
def admin_view_job(job_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM jobs WHERE id = %s", (job_id,))
    job = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("view_job.html", job=job)

@app.route("/interviews")
def user_interviews():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("user_login"))

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
    SELECT interviews.interview_date,
           interviews.interview_time,
           interviews.mode,
           interviews.link,
           jobs.title AS job_title,
           jobs.company AS company
    FROM interviews
    JOIN applications ON interviews.application_id = applications.id
    JOIN jobs ON applications.job_id = jobs.id
    WHERE applications.user_id = %s
""", (user_id,))

    interviews = cursor.fetchall()
    db.close()

    return render_template("my-interviews.html",interviews=interviews)


@app.route('/my_applications')
def my_applications():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT applications.id,
               jobs.title AS job_title,
               jobs.company,
               applications.status
        FROM applications
        JOIN jobs ON applications.job_id = jobs.id
        WHERE applications.user_id = %s
        ORDER BY applications.id DESC
    """, (user_id,))

    applications = cursor.fetchall()
    conn.close()

    return render_template('my applications.html', applications=applications)

@app.route('/delete_application/<int:app_id>')
def delete_application(app_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    # Only delete if status is safe
    cursor.execute("""
        DELETE FROM applications
        WHERE id = %s AND status IN ('Pending','Under Review','Rejected')
    """, (app_id,))

    conn.commit()
    conn.close()

    return redirect(url_for('my_applications'))



@app.route("/admin/users")
def admin_users():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    db.close()
    return render_template("admin_users.html", users=users)


@app.route("/admin/profile", methods=["GET"])
def admin_profile():
    db = get_db_connection()
    cur = db.cursor(dictionary=True)
    
    # Get admin from session, fallback to id=1 for testing
    admin_id = session.get("admin_id", 1)
    
    cur.execute("SELECT * FROM admins WHERE id=%s", (admin_id,))
    admin = cur.fetchone()
    cur.close()
    db.close()
    
    if not admin:
        flash("Admin not found!")
        return redirect(url_for("admin_login"))

    return render_template("admin_profile.html", admin=admin)



@app.route("/admin/update_profile", methods=["POST"])
def update_admin_profile():
    db = get_db_connection()
    cursor = db.cursor()
    
    admin_id = request.form.get("admin_id")
    name = request.form.get("admin_name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    security_question = request.form.get("security_question")
    security_answer = request.form.get("security_answer")
    password = request.form.get("password")

    # Only update password if provided
    if password:
        cursor.execute("""
            UPDATE admins
            SET name=%s, email=%s, phone=%s, security_question=%s, security_answer=%s, password=%s
            WHERE id=%s
        """, (name, email, phone, security_question, security_answer, password, admin_id))
    else:
        cursor.execute("""
            UPDATE admins
            SET name=%s, email=%s, phone=%s, security_question=%s, security_answer=%s
            WHERE id=%s
        """, (name, email, phone, security_question, security_answer, admin_id))
    
    db.commit()
    cursor.close()
    db.close()
    
    flash("Profile updated successfully", "success")
    return redirect(url_for("admin_profile"))





# =====================================================
# OFFER LETTER
# =====================================================

@app.route("/offer/<int:app_id>")
def offer_letter(app_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT users.name, jobs.title, jobs.company
        FROM applications
        JOIN users ON applications.user_id = users.id
        JOIN jobs ON applications.job_id = jobs.id
        WHERE applications.id=%s
    """, (app_id,))
    data = cursor.fetchone()
    conn.close()

    file_name = f"offer_{app_id}.pdf"
    doc = SimpleDocTemplate(file_name, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    content = f"""
    OFFER LETTER

    Dear {data['name']},

    We are pleased to offer you the position of
    {data['title']} at {data['company']}.

    HR Team
    """
    elements.append(Paragraph(content, styles["Normal"]))
    doc.build(elements)

    return send_file(file_name, as_attachment=True)





# =====================================================
# LOGOUT
# =====================================================

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("user_login"))

@app.route("/admin/logout")
def admin_logout():
    session.pop("admin_id", None)
    flash("Logged out successfully!")
    return redirect(url_for("admin_login"))



# =====================================================

if __name__ == "__main__":
    app.run(debug=True)