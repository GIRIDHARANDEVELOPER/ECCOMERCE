from django.urls import path
from hub import views

urlpatterns = [

    # AUTH
    path('', views.signupFun),
    path('signup/', views.signupFun),
    path('login/', views.loginFun),
    path('logout/', views.logoutFun),

    # HOME
    path('home/', views.hubFun),

    # PROFILE
    path('profile/', views.profileFun),

    # SEARCH
    path('search/', views.searchFun),

    # PRODUCTS LIST
    path('mobiles/', views.mobilesFun),
    path('laptops/', views.laptopsFun),
    path('headphones/', views.headphonesFun),

    # PRODUCT DETAILS

    path("iphone-details/", views.iphoneDetailsFun, name="iphone_details"),
    path('samsung-details/', views.samsungDetailsFun),
    path('oneplus-details/', views.oneplusDetailsFun),
    path('realme-details/', views.realmeDetailsFun),
    path('redmi-details/', views.redmiDetailsFun),

    path('asus-details/', views.asusDetailsFun),
    path('dell-details/', views.dellDetailsFun),
    path('hp-details/', views.hpDetailsFun),
    path('lenovo-details/', views.lenovoDetailsFun),

    path('boat-details/', views.boatDetailsFun),
    path('jbl-details/', views.jblDetailsFun),
    path('sony-details/', views.sonyDetailsFun),

    # CART
    path('addtocart/', views.addToCartFun),
    path('cart/', views.cartFun),
    path('removecart/<str:id>/', views.removeCartFun),


    # BUY NOW
    path('buynow/', views.buyNowFun),

    # ADDRESS / PAYMENT / SUCCESS
    path('address/', views.addressFun),
    path('payment/', views.paymentFun),
    path('success/', views.successFun),

]