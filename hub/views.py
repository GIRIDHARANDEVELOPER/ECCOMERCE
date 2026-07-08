from django.shortcuts import render, redirect
import pymongo
import re

# MongoDB Connection
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["electrohub"]

# Collections (IMPORTANT: use SAME naming everywhere)
usersCollection = db["users"]
productsCollection = db["products"]
cartCollection = db["cart"]
addressCollection = db["address"]
paymentCollection = db["payments"]


def signupFun(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirmPassword = request.POST.get("confirmPassword")

        # Empty validation
        if not username or not email or not password or not confirmPassword:
            return render(request, "signup.html", {"msg": "All fields are required."})

        # Email validation
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(pattern, email):
            return render(request, "signup.html", {"msg": "Invalid Email Address."})

        # Password length
        if len(password) < 6:
            return render(request, "signup.html", {"msg": "Password must be at least 6 characters."})

        # Confirm password
        if password != confirmPassword:
            return render(request, "signup.html", {"msg": "Password and Confirm Password do not match."})

        # Check existing user
        user = usersCollection.find_one({"email": email})

        if user:
            return render(request, "signup.html", {"msg": "Email already exists."})

        # Save user (FIXED HERE)
        usersCollection.insert_one({
            "username": username,
            "email": email,
            "password": password
        })

        return redirect("/login/")

    return render(request, "signup.html")
def loginFun(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        # Empty Validation
        if email == "" or password == "":
            return render(request, "login.html", {
                "msg": "Please enter Email and Password."
            })

        # Check User
        user = usersCollection.find_one({
            "email": email,
            "password": password
        })

        if user:

            # Store Session
            request.session["email"] = user["email"]
            request.session["username"] = user["username"]

            return redirect("/home/")

        else:
            return render(request, "login.html", {
                "msg": "Invalid Email or Password."
            })

    return render(request, "login.html")
def hubFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    return render(request, "index.html", {
        "username": request.session["username"]
    })
def profileFun(request):

    if "email" not in request.session:
        return redirect("/login/")

    email = request.session["email"]

    if request.method == "POST":

        username = request.POST.get("username")
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        result = usersCollection.update_one(
            {"email": email},
            {
                "$set": {
                    "username": username,
                    "phone": phone,
                    "address": address
                }
            }
        )

        print("Matched:", result.matched_count)
        print("Modified:", result.modified_count)

        return redirect("/profile/")

    user = usersCollection.find_one({"email": email})

    return render(request, "profile.html", {
        "user": user
    })
def logoutFun(request):

    # Remove Session
    request.session.flush()

    # Go to Login Page
    return redirect("/login/")
def searchFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    search = ""

    if request.method == "POST":
        search = request.POST.get("search")

    products = list(usersCollection.find({
        "$or": [
            {"name": {"$regex": search, "$options": "i"}},
            {"brand": {"$regex": search, "$options": "i"}},
            {"category": {"$regex": search, "$options": "i"}}
        ]
    }))

    return render(request, "search.html", {
        "products": products,
        "search": search
    })
def mobilesFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    mobiles = list(usersCollection.find({
        "category": "Mobile"
    }))

    return render(request, "mobiles.html", {
        "mobiles": mobiles
    })
def laptopsFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    laptops = list(usersCollection.find({
        "category": "Laptop"
    }))

    return render(request, "laptops.html", {
        "laptops": laptops
    })
def headphonesFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    headphones = list(usersCollection.find({
        "category": "Headphone"
    }))

    return render(request, "headphones.html", {
        "headphones": headphones
    })
# ===========================
# MOBILE DETAILS
# ===========================

def iphoneDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "iphone-details.html")


def samsungDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "samsung-details.html")


def oneplusDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "oneplus-details.html")


def realmeDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "realme-details.html")


def redmiDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "redmi-details.html")


# ===========================
# LAPTOP DETAILS
# ===========================

def asusDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "asus-details.html")


def dellDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "dell-details.html")


def hpDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "hp-details.html")


def lenovoDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "lenovo-details.html")


# ===========================
# HEADPHONE DETAILS
# ===========================

def boatDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "boat-details.html")


def jblDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "jbl-details.html")


def sonyDetailsFun(request):
    if "email" not in request.session:
        return redirect("/login/")
    return render(request, "sony-details.html")
# ===========================
# CART PAGE
# ===========================

def cartFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    cartCollection = db["cart"]

    email = request.session["email"]

    cartItems = list(cartCollection.find({
        "email": email
    }))

    total = 0

    for item in cartItems:
        total += int(item["price"])

    return render(request, "cart.html", {
        "cartItems": cartItems,
        "total": total
    })

# ===========================
# ADD TO CART
# ===========================

def addToCartFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    if request.method == "POST":

        cartCollection = db["cart"]

        productName = request.POST.get("productName")
        brand = request.POST.get("brand")
        price = request.POST.get("price")
        image = request.POST.get("image")

        email = request.session["email"]

        cartCollection.insert_one({

            "email": email,
            "productName": productName,
            "brand": brand,
            "price": price,
            "image": image

        })

        return redirect("/cart/")

    return redirect("/home/")
# ===========================
# REMOVE FROM CART
# ===========================

from bson import ObjectId

def removeCartFun(request, id):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    cartCollection = db["cart"]

    cartCollection.delete_one({
        "_id": ObjectId(id)
    })

    return redirect("/cart/")
def buyNowFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    if request.method == "POST":

        buyCollection = db["buyNow"]

        buyCollection.delete_many({
            "email": request.session["email"]
        })

        buyCollection.insert_one({

            "email": request.session["email"],
            "productName": request.POST.get("productName"),
            "brand": request.POST.get("brand"),
            "price": request.POST.get("price"),
            "image": request.POST.get("image")

        })

        return redirect("/address/")

    return redirect("/home/")
# ===========================
# ADDRESS PAGE
# ===========================

def addressFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    addressCollection = db["address"]

    if request.method == "POST":

        name = request.POST.get("name")
        mobile = request.POST.get("mobile")
        pincode = request.POST.get("pincode")
        address = request.POST.get("address")
        city = request.POST.get("city")
        state = request.POST.get("state")

        # Basic validation
        if name == "" or mobile == "" or pincode == "" or address == "":
            return render(request, "address.html", {
                "msg": "All fields are required"
            })

        addressCollection.insert_one({

            "email": request.session["email"],
            "name": name,
            "mobile": mobile,
            "pincode": pincode,
            "address": address,
            "city": city,
            "state": state

        })

        return redirect("/payment/")

    return render(request, "address.html")
# ===========================
# PAYMENT PAGE
# ===========================

def paymentFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    paymentCollection = db["payments"]

    if request.method == "POST":

        cardName = request.POST.get("cardName")
        cardNumber = request.POST.get("cardNumber")
        expiry = request.POST.get("expiry")
        cvv = request.POST.get("cvv")

        # Basic validation
        if cardName == "" or cardNumber == "" or expiry == "" or cvv == "":
            return render(request, "payment.html", {
                "msg": "All fields are required"
            })

        # Save payment (demo purpose)
        paymentCollection.insert_one({
            "email": request.session["email"],
            "cardName": cardName,
            "cardNumber": cardNumber,
            "expiry": expiry,
            "cvv": cvv
        })

        return redirect("/success/")

    return render(request, "payment.html")
# ===========================
# SUCCESS PAGE
# ===========================

def successFun(request):

    # Check Login Session
    if "email" not in request.session:
        return redirect("/login/")

    cartCollection = db["cart"]

    # Optional: clear cart after order success
    cartCollection.delete_many({
        "email": request.session["email"]
    })

    return render(request, "success.html")
