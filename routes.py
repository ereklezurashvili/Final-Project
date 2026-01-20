from flask import Flask, render_template, redirect,flash,request
from flask import session, url_for
from sqlalchemy.testing.pickleable import User
from flask_login import login_user,logout_user,login_required
from forms import registerform, loginform,productform
from flask_sqlalchemy import SQLAlchemy
from models import Product,User
from ext import app,db
import os


def get_cart():
    return session.setdefault("cart", {})


@app.route("/add/<int:product_id>")
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)

    cart = get_cart()
    pid = str(product.id)

    cart[pid] = cart.get(pid, 0) + 1

    session.modified = True
    return redirect("/cart")

@app.route("/cart")
def view_cart():
    cart = get_cart()

    products = Product.query.filter(
        Product.id.in_(map(int, cart.keys()))
    ).all()

    cart_items = []
    total = 0

    for product in products:
        qty = cart[str(product.id)]
        subtotal = product.price * qty
        total += subtotal

        cart_items.append({
            "product": product,
            "qty": qty,
            "subtotal": subtotal
        })

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )


@app.route("/remove/<int:product_id>")
def remove_from_cart(product_id):
    cart = get_cart()
    cart.pop(str(product_id), None)
    session.modified = True
    return redirect("/cart")

@app.route("/clear-cart")
def clear_cart():
    session.pop("cart", None)
    return redirect("/cart")

#kalata=========================================zemot

@app.route("/")
def home():
    products=Product.query.all()
    return render_template("PcTech.html",products=products)



@app.route("/login" , methods=['GET', 'POST'])
def login():
    form=loginform()

    user=User.query.filter(User.username==form.username.data).first()
    if user!=None:
        if user.check_password(form.password.data):
            login_user(user)
            flash("ავტორიზაცია წარმატებით შესრულდა", "success")
            return redirect("/")
        else:
            flash("მომხმარებლის სახელი ან პაროლი არასწორია", "danger")

    return render_template("login.html",form=form)


@app.route("/logout")
def logout():
    logout_user()
    flash("გამოსვლა წარმატებით შესრულდა", "success")
    return redirect("/")


@app.route("/register", methods=['GET', 'POST'])
def register():
    form = registerform()
    if form.validate_on_submit():
        new_user=User(username=form.username.data, password=form.password.data)

        db.session.add(new_user)
        db.session.commit()
        flash("რეგისტრაცია წარმატებით შესრულდა", "success")
        return redirect("/login")
    return render_template("register.html", form=form)


@app.route("/delete_product/<int:product_id>")
def delete_product(product_id):
    product=Product.query.get(product_id)
    db.session.delete(product)
    db.session.commit()
    flash("პროდუქტი წარმატებით წაიშალა", "success")
    return redirect("/")

@app.route("/create_product", methods=['GET', 'POST'])
@login_required
def create_product():
    product_form=productform()
    if(product_form.validate_on_submit()):
        new_product=Product(name=product_form.name.data, price=product_form.price.data, img=product_form.img.data,category=product_form.category.data)
        db.session.add(new_product)
        db.session.commit()
        flash("პროდუქტი წარმატებით დაემატა", "success")


    return render_template("create_product.html", form=product_form)
