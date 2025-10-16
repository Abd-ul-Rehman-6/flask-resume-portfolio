from flask import Blueprint, request, render_template, redirect, url_for
from models import db, Introduction, Education, Certification, Project, Skill, Experience, Testimonial, BlogArticle, Achievement, Contact

# ✅ Blueprint ka name simple "resume" rakho — taake url_for easy chale
resume_bp = Blueprint("resume", __name__)

@resume_bp.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # --- Introduction ---
        name = request.form.get("name")
        summary = request.form.get("summary")
        ambitions = request.form.get("ambitions")
        if name:
            intro = Introduction(name=name, summary=summary, ambitions=ambitions)
            db.session.add(intro)

        # --- Education ---
        degree = request.form.get("degree")
        institution = request.form.get("institution")
        year = request.form.get("year")
        if degree:
            edu = Education(degree=degree, institution=institution, year=year)
            db.session.add(edu)

        # --- Certification ---
        title = request.form.get("cert_title")
        issuer = request.form.get("cert_issuer")
        cert_year = request.form.get("cert_year")
        if title:
            cert = Certification(title=title, issuer=issuer, year=cert_year)
            db.session.add(cert)

        # --- Project ---
        proj_title = request.form.get("proj_title")
        proj_desc = request.form.get("proj_description")
        proj_role = request.form.get("proj_role")
        proj_tech = request.form.get("proj_tech")
        proj_outcome = request.form.get("proj_outcome")
        if proj_title:
            project = Project(
                title=proj_title,
                description=proj_desc,
                role=proj_role,
                tech_used=proj_tech,
                outcome=proj_outcome
            )
            db.session.add(project)

        # --- Skill ---
        skill_name = request.form.get("skill_name")
        if skill_name:
            skill = Skill(name=skill_name)
            db.session.add(skill)

        # --- Experience ---
        company = request.form.get("exp_company")
        position = request.form.get("exp_position")
        duration = request.form.get("exp_duration")
        responsibilities = request.form.get("exp_responsibilities")
        if company:
            exp = Experience(
                company=company,
                position=position,
                duration=duration,
                responsibilities=responsibilities
            )
            db.session.add(exp)

        # --- Testimonial ---
        test_name = request.form.get("test_name")
        test_message = request.form.get("test_message")
        if test_name:
            test = Testimonial(name=test_name, message=test_message)
            db.session.add(test)

        # --- Blog Article ---
        blog_title = request.form.get("blog_title")
        blog_url = request.form.get("blog_url")
        if blog_title:
            blog = BlogArticle(title=blog_title, url=blog_url)
            db.session.add(blog)

        # --- Achievement ---
        ach_title = request.form.get("ach_title")
        ach_desc = request.form.get("ach_desc")
        if ach_title:
            ach = Achievement(title=ach_title, description=ach_desc)
            db.session.add(ach)

        # --- Contact ---
        email = request.form.get("contact_email")
        phone = request.form.get("contact_phone")
        linkedin = request.form.get("contact_linkedin")
        contact = Contact.query.first()
        if not contact:
            contact = Contact(email=email, phone=phone, linkedin=linkedin)
            db.session.add(contact)
        else:
            contact.email = email
            contact.phone = phone
            contact.linkedin = linkedin

       
        db.session.commit()

        
        return redirect(url_for("resume.preview"))

    
    return render_template("index.html")


@resume_bp.route("/preview")
def preview():
    
    data = {
        "introduction": Introduction.query.all(),
        "education": Education.query.all(),
        "certifications": Certification.query.all(),
        "projects": Project.query.all(),
        "skills": Skill.query.all(),
        "experience": Experience.query.all(),
        "testimonials": Testimonial.query.all(),
        "blog_articles": BlogArticle.query.all(),
        "achievements": Achievement.query.all(),
        "contacts": Contact.query.all()
    }
    
    return render_template("preview.html", data=data)
