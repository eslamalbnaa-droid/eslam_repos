from django.shortcuts import render
from datetime import datetime


# بيانات الدراجات
bikes = [

    {
        "name": "Yamaha R1",
        "company": "YAMAHA",
        "price": 25000,
        "year": 2024,
        "available": True,
        "description": "دراجة رياضية قوية وسريعة",

        "colors": [

            {
                "name": "أزرق",
                "image": "bikes/yamaha_blue.jpg"
            },

            {
                "name": "أسود",
                "image": "bikes/yamaha_black.jpg"
            },

            {
                "name": "أحمر",
                "image": "bikes/yamaha_red.jpg"
            }

        ]
    },


    {
        "name": "Honda CBR600RR",
        "company": "HONDA",
        "price": 18000,
        "year": 2023,
        "available": False,
        "description": "دراجة يابانية للسباقات",

        "colors": [

            {
                "name": "أحمر",
                "image": "bikes/honda_red.jpg"
            },

            {
                "name": "أسود",
                "image": "bikes/honda_black.jpg"
            }

        ]
    },


    {
        "name": "Kawasaki Ninja ZX6R",
        "company": "KAWASAKI",
        "price": 22000,
        "year": 2025,
        "available": True,
        "description": "تصميم رياضي وأداء عالي",

        "colors": [

            {
                "name": "أخضر",
                "image": "bikes/kawasaki_green.jpg"
            },

            {
                "name": "أسود",
                "image": "bikes/kawasaki_black.jpg"
            }

        ]
    },


    {
        "name": "BMW S1000RR",
        "company": "BMW",
        "price": 32000,
        "year": 2025,
        "available": True,
        "description": "دراجة فاخرة عالية الأداء",

        "colors": [

            {
                "name": "أبيض",
                "image": "bikes/bmw_white.jpg"
            },

            {
                "name": "رمادي",
                "image": "bikes/bmw_gray.jpg"
            }

        ]
    }

]



def home(request):

    context = {

        "title": "عالم الدراجات النارية",

        "owner": "إسلام",

        "city": "إب",

        "today": datetime.now(),

        "bikes": bikes

    }

    return render(request, "pages/index.html", context)




def bikes_page(request):

    context = {

        "title": "الدراجات النارية",

        "today": datetime.now(),

        "bikes": bikes

    }

    return render(request, "pages/bikes.html", context)




def offers(request):

    context = {

        "title": "العروض الخاصة",

        "discount": 15,

        "today": datetime.now(),

        "bikes": bikes

    }

    return render(request, "pages/offers.html", context)




def contact(request):

    context = {

        "title": "تواصل معنا",
        "CITY":"إب",
        "today": datetime.now()

    }

    return render(request, "pages/contact.html", context)