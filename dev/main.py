import os
from datetime import date
from functools import wraps
from flask import Flask, render_template, redirect, url_for, flash, Response, jsonify, request, send_from_directory
import psycopg
import openpyxl
import pandas as pd
from sqlalchemy import create_engine, inspect
# from flask_login import login_user, LoginManager, current_user, logout_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import uuid
from openpyxl.styles import Font
from flask import send_file
import io
# from weasyprint import HTML
import boto3
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from dev.db.db_create import create_db, create_table
from dev.db.db_client import DBClient
from dev.db.db_connect import DBConnect
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')


def init_db():
    create_db()
    create_table()


db_connect = DBConnect()

@app.route("/api/products", methods=["GET"])
def get_products():
    search = request.args.get("search", "")

    cur = db_connect.cursor

    if search:
        cur.execute("""
            SELECT product_id, product_name, product_description, product_price, status
            FROM product
            WHERE product_name ILIKE %s
               OR product_description ILIKE %s
        """, (f"%{search}%", f"%{search}%"))
    else:
        cur.execute("""
            SELECT product_id, product_name, product_description, product_price, status
            FROM product
        """)

    rows = cur.fetchall()

    products = [
        {
            "id": r[0],
            "name": r[1],
            "description": r[2],
            "price": float(r[3]),
            "status": r[4]
        }
        for r in rows
    ]

    return jsonify(products)


@app.route("/api/cart", methods=["POST"])
def add_to_cart():

    data = request.get_json()

    product_id = data["productId"]
    quantity = data["quantity"]

    cur = db_connect.cursor

    # Check whether product already exists
    cur.execute(
        """
        SELECT quantity
        FROM cart_items
        WHERE product_id = %s
        """,
        (product_id,)
    )

    existing_item = cur.fetchone()

    if existing_item:

        cur.execute(
            """
            UPDATE cart_items
            SET quantity = quantity + %s
            WHERE product_id = %s
            """,
            (quantity, product_id)
        )

    else:

        cur.execute(
            """
            INSERT INTO cart_items(product_id, quantity)
            VALUES (%s, %s)
            """,
            (product_id, quantity)
        )

    db_connect.commit()

    # Get total items in cart
    cur.execute(
        """
        SELECT COALESCE(SUM(quantity), 0)
        FROM cart_items
        """
    )

    cart_count = cur.fetchone()[0]


    return jsonify({
        "success": True,
        "cartCount": cart_count
    })

from flask import jsonify


@app.route("/api/cart", methods=["GET"])
def get_cart():
    cur = db_connect.cursor

    cur.execute("""
        SELECT
            c.id,
            p.product_id,
            p.product_name,
            p.product_price,
            c.quantity
        FROM cart_items c
        JOIN product p
            ON c.product_id = p.product_id
    """)

    rows = cur.fetchall()

    cur.close()

    cart = []

    for row in rows:

        cart.append({
            "id": row[0],
            "productId": row[1],
            "name": row[2],
            "price": float(row[3]),
            "quantity": row[4]
        })

    return jsonify(cart)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/cart')
def cart():
    return render_template("cart.html")


if __name__ == "__main__":
    init_db()
    # app.run(debug=app.config.get("DEBUG", False), port=5002)
    app.run(host="0.0.0.0", port=5002, debug=app.config.get("DEBUG", False))
