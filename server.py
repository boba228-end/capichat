from flask import Flask,render_template,request
from db import db
from models import User
app = Flask("capichat")

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///qwerty.db"
db.init_app(app)
with app.app_context():
    db.create_all()

@app.route("/register",methods = ['GET','POST'])
def register():
    if request.method == 'GET':
        return(render_template("register.html"))
    if request.method == 'POST':
        login = request.form.get("login")
        passwod1 = request.form.get("password1")
        passwod2 = request.form.get("password2")
        if not login:
            return(render_template("register.html",eror = "введите логин"))
        if not passwod1:
            return(render_template("register.html",eror = "введите пароль"))
        if not passwod2:
            return(render_template("register.html",eror = "подтвердите пароль"))
        if passwod2 != passwod1:
            return(render_template("register.html",eror = "пароли не совпадают"))
@app.route("/login",methods = ['GET'])
def login():
    return(render_template("login.html"))
