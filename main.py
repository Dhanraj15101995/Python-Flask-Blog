from flask import Flask, render_template, request, flash, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from datetime import datetime
from datetime import date
from sqlalchemy import func, desc
import json
import os
import math
from flask_mail import Mail

with open('config.json', 'r') as c:
    params = json.load(c)["params"]

local_server = True
app = Flask(__name__)
app.secret_key = 'super-secret-key'
app.config['UPLOAD_FOLDER'] = params['upload_location']
app.config['PROFILE_FOLDER'] = params['profile_location']
app.config.update(
    MAIL_SERVER = 'smtp.gmail.com',
    MAIL_PORT = '465',
    MAIL_USE_SSL = True,
    MAIL_USERNAME = params['gmail-user'],
    MAIL_PASSWORD = params['gmail-password']
)
mail = Mail(app)
if(local_server):
    app.config["SQLALCHEMY_DATABASE_URI"] = params['local_url']
else:
    app.config["SQLALCHEMY_DATABASE_URI"] = params['prod_url']

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

@app.template_filter()
def date_format(value, format='%B %d, %Y'):
    """Date objects ya string ko diye gaye format mein badalta hai."""
    if value is None:
        return ""
    
    if isinstance(value, str):
        formats_to_try = [
            '%Y-%m-%d %H:%M:%S.%f', # For datetime.now() default output (with microseconds)
            '%Y-%m-%d %H:%M:%S',    # For datetime without microseconds
            '%Y-%m-%d'              # For date only
        ]
        
        parsed = None
        for fmt in formats_to_try:
            try:
                parsed = datetime.strptime(value, fmt)
                break
            except ValueError:
                continue
        
        if parsed:
            value = parsed
        else:
            return value 
        
    return value.strftime(format)

class Contacts(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone_num = db.Column(db.String(12), nullable=False)
    msg = db.Column(db.String(500), nullable=False)
    created_date = db.Column(db.DateTime, nullable=True)
    updated_date = db.Column(db.DateTime, nullable=True)

class Posts(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    sub_title = db.Column(db.String(120), nullable=False)
    slug = db.Column(db.String(50), nullable=False, unique=True)
    content = db.Column(db.String(500), nullable=False)
    img_file = db.Column(db.String(500), nullable=True)
    posted_by = db.Column(db.String(120), nullable=False)
    created_date = db.Column(db.DateTime, nullable=True)
    updated_date = db.Column(db.DateTime, nullable=True)

class Abouts(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    sub_title = db.Column(db.String(120), nullable=False)
    content = db.Column(db.String(500), nullable=False)
    img_file = db.Column(db.String(500), nullable=True)
    created_date = db.Column(db.DateTime, nullable=True)
    updated_date = db.Column(db.DateTime, nullable=True)

class Profiles(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=True)
    old_img_file = db.Column(db.String(500), nullable=True)
    new_img_file = db.Column(db.String(500), nullable=True)
    created_date = db.Column(db.DateTime, nullable=True)
    updated_date = db.Column(db.DateTime, nullable=True)

@app.route("/")
def home():
    posts = Posts.query.filter_by().all()
    last = math.ceil(len(posts)/int(params['no_of_posts']))  # math.ceil() - To find the greatest integer
    page = request.args.get('page')

    if(not str(page).isnumeric()):
        page = 1
    page = int(page)
    posts = posts[(page-1)*int(params['no_of_posts']): (page-1)*int(params['no_of_posts'])+ int(params['no_of_posts'])]
    if(page==1):
        prev = "#"
        next = "/?page=" + str(page + 1)
    elif(page==last):
        prev = "/?page=" + str(page - 1)
        next = "#"
    else:
        prev = "/?page=" + str(page - 1)
        next = "/?page=" + str(page + 1)
    
    return render_template('index.html', params=params, posts=posts, prev=prev, next=next, page=page, last=last)

@app.route("/about", methods=['GET'])
def about():
    about_entry = Abouts.query.filter_by().first()
    if about_entry is None:
        about_entry = {
            'title': 'About Us: Content Missing',
            'sub_title': 'Please populate the database.',
            'content': 'The Abouts table is currently empty. Please add a record in the database to display the content here.',
            'img_file': ''
        }
    return render_template('about.html', params=params, about=about_entry)

@app.route("/post")
def allpost():
    allpost = Posts.query.filter_by().all()
    last = math.ceil(len(allpost)/int(params['no_of_allposts']))  # math.ceil() - To find the greatest integer
    page = request.args.get('page')

    if(not str(page).isnumeric()):
        page = 1
    page = int(page)
    allpost = allpost[(page-1)*int(params['no_of_allposts']): (page-1)*int(params['no_of_allposts'])+ int(params['no_of_allposts'])]
    if(page==1):
        prev = "#"
        next = "post?page=" + str(page + 1)
    elif(page==last):
        prev = "post?page=" + str(page - 1)
        next = "#"
    else:
        prev = "post?page=" + str(page - 1)
        next = "post?page=" + str(page + 1)
    return render_template('allpost.html', params=params, allpost=allpost, prev=prev, next=next, page=page, last=last)

@app.route("/post/<string:post_slug>", methods=['GET'])
def post_route(post_slug):
        post = Posts.query.filter_by(slug = post_slug).first()
        if post is None:
            return redirect(url_for('home')) 
        return render_template('post.html', params=params, post=post)

@app.route("/contact", methods=['GET', 'POST'])
def contact():
    if(request.method=='POST'):
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        message = request.form.get('message') 
        entry = Contacts(name = name, email = email, phone_num = phone, msg = message, created_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f'))
        db.session.add(entry)
        db.session.commit()
        
        try:
            mail.send_message(
                subject='New message from ' + name + ' (' + email + ')',
                sender=email, 
                recipients=[params['gmail-user']],
                body = message + "\n\nContact Phone: " + phone + "\nContact Email: " + email
            )
            flash("Your message has been sent successfully!", "success")
        except Exception as e:
            print(f"Error sending email: {e}") 
            flash(f"Error sending email: Check your MAIL_USERNAME/MAIL_PASSWORD and server settings.", "error")

        return redirect(url_for('contact'))
    return render_template('contact.html', params=params)


# Admin Panel Code
# All pages to show profile name and profile image
@app.context_processor
def inject_profile():
    profile = Profiles.query.first()
    return dict(profile=profile)

# Dashboard  Route
@app.route("/Admin/dashboard", methods =['GET', 'POST'])
def dashboard():
    if ('user' in session and session['user'] == params['admin_user']):
        total_posts = Posts.query.count()
        total_contacts = Contacts.query.count()
        today = date.today()

        today_posts = Posts.query.filter(func.date(Posts.created_date) == today).count()
        today_contacts = Contacts.query.filter(func.date(Contacts.created_date) == today).count()
        return render_template('Admin/dashboard.html', params=params, total_posts=total_posts, total_contacts=total_contacts, today_posts=today_posts, today_contacts=today_contacts)
    
    if(request.method == "POST"):
        username = request.form.get('uname')
        userpass = request.form.get('pass')
        if(username == params['admin_user'] and userpass == params['admin_password']):
            session['user'] = username
            total_posts = Posts.query.count()
            total_contacts = Contacts.query.count()
            today = date.today()

            today_posts = Posts.query.filter(func.date(Posts.created_date) == today).count()
            today_contacts = Contacts.query.filter(func.date(Contacts.created_date) == today).count()
            return render_template('Admin/dashboard.html', params=params, total_posts=total_posts, total_contacts=total_contacts, today_posts=today_posts, today_contacts=today_contacts)
        else:
            error_msg = "Invalid Username or Password. Please try again."
            return render_template('Admin/login.html', params=params, error_message=error_msg)
    return render_template('Admin/login.html', params=params, error_message=None)

# All Posts Route
@app.route("/Admin/post", methods =['GET', 'POST'])
def adminpost():
    if ('user' in session and session['user'] == params['admin_user']):
        posts = Posts.query.filter_by().order_by(Posts.created_date.desc()).all()
        return render_template('Admin/post.html', params=params, posts=posts)

# Today Posts Route
@app.route("/Admin/today-post", methods=['GET', 'POST'])
def todaypost():
    if ('user' in session and session['user'] == params['admin_user']):
        today = date.today()

        today_posts = Posts.query.filter(func.date(Posts.created_date) == today).order_by(Posts.created_date.desc()).all()
        today_posts_count = len(today_posts)
        return render_template('Admin/today_post.html', params=params, today_posts=today_posts, today_posts_count=today_posts_count)

# All Contact Route
@app.route("/Admin/contact", methods =['GET', 'POST'])
def admincontact():
    if ('user' in session and session['user'] == params['admin_user']):
        contacts = Contacts.query.filter_by().order_by(Contacts.created_date.desc()).all()
        return render_template('Admin/contact.html', params=params, contacts=contacts)
    
# Today Contact Route
@app.route("/Admin/today-contact", methods=['GET', 'POST'])
def todaycontact():
    if ('user' in session and session['user'] == params['admin_user']):
        today = date.today()

        today_contact = Contacts.query.filter(func.date(Contacts.created_date) == today).order_by(Contacts.created_date.desc()).all()
        today_contact_count = len(today_contact)
        return render_template('Admin/today_contact.html', params=params, today_contact=today_contact, today_contact_count=today_contact_count)
    
# Check If file is exit or not
@app.template_filter('file_exists')
def file_exists_filter(filename):
    if not filename:
        return False
    file_path = os.path.join(app.root_path, 'static', 'assets', 'img', filename)
    return os.path.exists(file_path)

# Profile-specific file exists filter for Admin/img
@app.template_filter('profile_file_exists')
def profile_file_exists_filter(filename):
    if not filename:
        return False
    file_path = os.path.join(app.root_path, 'static', 'Admin', 'img', filename)
    return os.path.exists(file_path)

@app.route("/Admin/add", methods=['GET', 'POST'])
def add():
    if ('user' in session and session['user'] == params['admin_user']):
        if request.method == 'POST':
            box_title = request.form.get("title")
            box_sub_title = request.form.get("sub_title")
            box_slug = request.form.get("slug")
            box_content = request.form.get("content")
            box_img_file = request.form.get("img_file") 
            date = datetime.now()

            # --------- VALIDATION ---------
            if not box_title or not box_sub_title or not box_slug or not box_content or not box_img_file:
                flash("All fields are required. Please fill all fields!", "danger")
            
                return render_template('Admin/add.html', params=params, title=box_title, sub_title=box_sub_title, slug=box_slug, content=box_content, img_file=box_img_file)

            try:
                post = Posts(title=box_title, sub_title=box_sub_title, slug=box_slug, content=box_content, img_file=box_img_file, posted_by="Admin", created_date=date)
                db.session.add(post)
                db.session.commit()
                flash('Post Added Successfully..!', 'success')
            except Exception as e:
                db.session.rollback()
                flash(f"Something went wrong: {e}", 'danger')

            return redirect(url_for('add'))

        return render_template('Admin/add.html', params=params)

    return redirect(url_for('dashboard'))


# Edit Post Route
@app.route("/Admin/edit-post/<string:sno>", methods =['GET', 'POST'])
def editpost(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        if(request.method == 'POST'):
            box_title = request.form.get("title")
            box_sub_title = request.form.get("sub_title")
            box_slug = request.form.get("slug")
            box_content = request.form.get("content")
            box_img_file = request.form.get("img_file")
            updated_at = datetime.now()
            
            post = Posts.query.filter_by(sno=sno).first()
            post.title = box_title
            post.subtitle = box_sub_title
            post.slug = box_slug
            post.content = box_content
            post.img_file = box_img_file
            post.updated_date = updated_at
            db.session.commit()
            return redirect(url_for('adminpost'))
        post = Posts.query.filter_by(sno=sno).first()
        return render_template('Admin/edit_post.html', params=params,post=post)
    return redirect(url_for('dashboard'))

# Edit Today Post Route
@app.route("/Admin/edit-today-post/<string:sno>", methods =['GET', 'POST'])
def edittodaypost(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        if(request.method == 'POST'):
            box_title = request.form.get("title")
            box_sub_title = request.form.get("sub_title")
            box_slug = request.form.get("slug")
            box_content = request.form.get("content")
            box_img_file = request.form.get("img_file")
            updated_at = datetime.now()
            
            post = Posts.query.filter_by(sno=sno).first()
            post.title = box_title
            post.subtitle = box_sub_title
            post.slug = box_slug
            post.content = box_content
            post.img_file = box_img_file
            post.updated_date = updated_at
            db.session.commit()
            return redirect(url_for('todaypost'))
        post = Posts.query.filter_by(sno=sno).first()
        return render_template('Admin/edit_today_post.html', params=params,post=post)
    return redirect(url_for('dashboard'))

# Delete Post Route
@app.route("/Admin/delete-post/<string:sno>", methods =['GET', 'POST'])
def deletepost(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        post = Posts.query.filter_by(sno=sno).first()
        db.session.delete(post)
        db.session.commit()
        return redirect(url_for('adminpost'))
    return redirect(url_for('dashboard'))

# Delete Today Post Route
@app.route("/Admin/delete-today-post/<string:sno>", methods=['GET', 'POST'])
def deletetodaypost(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        post = Posts.query.filter_by(sno=sno).first()
        db.session.delete(post)
        db.session.commit()
        return redirect(url_for('todaypost'))
    return redirect(url_for('dashboard'))

# Edit Contact Route
@app.route("/Admin/edit-contact/<string:sno>", methods =['GET', 'POST'])
def editcontact(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        if(request.method == 'POST'):
            box_name = request.form.get("name")
            box_email = request.form.get("email")
            box_phone_num = request.form.get("phone_num")
            box_msg = request.form.get("msg")
            updated_at = datetime.now()
           
            contact = Contacts.query.filter_by(sno=sno).first()
            contact.name = box_name
            contact.email = box_email
            contact.phone_num = box_phone_num
            contact.msg = box_msg
            contact.updated_date = updated_at
            db.session.commit()
            return redirect(url_for('admincontact'))
        contact = Contacts.query.filter_by(sno=sno).first()
        return render_template('Admin/edit_contact.html', params=params,contact=contact)
    return redirect(url_for('dashboard'))

# Edit Today Contact Route
@app.route("/Admin/edit-today-contact/<string:sno>", methods =['GET', 'POST'])
def edittodaycontact(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        if(request.method == 'POST'):
            box_name = request.form.get("name")
            box_email = request.form.get("email")
            box_phone_num = request.form.get("phone_num")
            box_msg = request.form.get("msg")
            updated_at = datetime.now()
           
            today_contact = Contacts.query.filter_by(sno=sno).first()
            today_contact.name = box_name
            today_contact.email = box_email
            today_contact.phone_num = box_phone_num
            today_contact.msg = box_msg
            today_contact.updated_date = updated_at
            db.session.commit()
            return redirect(url_for('todaycontact'))
        today_contact = Contacts.query.filter_by(sno=sno).first()
        return render_template('Admin/edit_today_contact.html', params=params,today_contact=today_contact)
    return redirect(url_for('dashboard'))

# Delete Contact Route
@app.route("/Admin/delete-contact/<string:sno>", methods=['GET', 'POST'])
def deletecontact(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        post = Contacts.query.filter_by(sno=sno).first()
        db.session.delete(post)
        db.session.commit()
        return redirect(url_for('admincontact'))
    return redirect(url_for('dashboard'))

# Delete Today Contact Route
@app.route("/Admin/delete-today-contact/<string:sno>", methods=['GET', 'POST'])
def deletetodaycontact(sno):
    if ('user' in session and session['user'] == params['admin_user']):
        contact = Contacts.query.filter_by(sno=sno).first()
        db.session.delete(contact)
        db.session.commit()
        return redirect(url_for('todaycontact'))
    return redirect(url_for('dashboard'))

# Uploader Route
@app.route("/Admin/uploader", methods =['GET', 'POST'])
def uploader():
    if ('user' in session and session['user'] == params['admin_user']):
        if(request.method == 'POST'):
            f = request.files.get('img_file')
            if f and f.filename != '':
                try:
                    filename = secure_filename(f.filename)
                    if not filename:
                        flash("Invalid filename.", 'danger')
                        return redirect(url_for('uploader')) 
                        
                    f.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                    flash("File Uploaded Successfully..!", 'success')
                    return redirect(url_for('uploader')) 
                except Exception as e:
                    flash(f"File upload failed: {e}", 'danger')
                    return redirect(url_for('uploader'))
            else:
                flash("No file selected.", 'warning')
                return redirect(url_for('uploader'))
        
        return render_template('Admin/file_uploader.html', params=params)
    
    flash("You need to log in to access the file uploader.", 'danger')
    return redirect(url_for('dashboard'))

# Uploader profile
@app.route("/Admin/Profile", methods=['GET', 'POST'])
def profile():
    if 'user' not in session or session['user'] != params['admin_user']:
        return redirect(url_for('dashboard'))

    profile = Profiles.query.first()

    if request.method == 'POST':
        name = request.form.get("name")
        new_img = request.files.get("new_img_file")
        updated_at = datetime.now()

        if not profile:
            profile = Profiles(
                name=name,
                old_img_file=None,
                new_img_file=None,
                created_date=updated_at,
                updated_date=updated_at
            )
            db.session.add(profile)
            db.session.flush()

        else:
            profile.name = name
            profile.updated_date = updated_at

        if new_img and new_img.filename != "":
            filename = secure_filename(new_img.filename)
            if filename == "":
                flash("Invalid filename.", "danger")
                return redirect(url_for('profile'))
            
            if profile.new_img_file:
                profile.old_img_file = profile.new_img_file

            save_path = os.path.join(app.config['PROFILE_FOLDER'], filename)
            try:
                new_img.save(save_path)
                profile.new_img_file = filename
            except Exception as e:
                flash(f"Failed to save uploaded file: {e}", "danger")
                db.session.rollback()
                return redirect(url_for('profile'))
        try:
            db.session.commit()
            return redirect(url_for('dashboard'))
        except Exception as e:
            db.session.rollback()
            flash(f"Database error: {e}", "danger")

        return redirect(url_for('profile'))

    return render_template("Admin/profile.html", params=params, profile=profile)

# Logout Route
@app.route("/Admin/logout")
def logout():
    session.pop('user')
    return redirect('/Admin/dashboard')

if __name__ == '__main__':
    app.run(debug=True)