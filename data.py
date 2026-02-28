PERMANENT_TEST_USER = {
    "email": "kuritest@samplemail.com",
    "password": "qaz123wsx"
}

INVALID_REGISTER_DATA = {
    "without_email": {
        "email": "",
        "password": "password123",
        "name": "TestUser"
    },
    "without_password": {
        "email": "test@example.com",
        "password": "",
        "name": "TestUser"
    },
    "without_name": {
        "email": "test@example.com",
        "password": "password123",
        "name": ""
    }
}

INGREDIENTS = {
    "buns": [
        {
            "_id": "61c0c5a71d1f82001bdaaa6d",
            "name": "Флюоресцентная булка R2-D3",
            "type": "bun",
            "price": 988
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa6c",
            "name": "Краторная булка N-200i",
            "type": "bun",
            "price": 1255
        }
    ],
    "mains": [
        {
            "_id": "61c0c5a71d1f82001bdaaa6f",
            "name": "Мясо бессмертных моллюсков Protostomia",
            "type": "main",
            "price": 1337
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa70",
            "name": "Говяжий метеорит (отбивная)",
            "type": "main",
            "price": 3000
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa71",
            "name": "Биокотлета из марсианской Магнолии",
            "type": "main",
            "price": 424
        }
    ],
    "sauces": [
        {
            "_id": "61c0c5a71d1f82001bdaaa72",
            "name": "Соус Spicy-X",
            "type": "sauce",
            "price": 90
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa73",
            "name": "Соус фирменный Space Sauce",
            "type": "sauce",
            "price": 80
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa74",
            "name": "Соус традиционный галактический",
            "type": "sauce",
            "price": 15
        }
    ]
}

VALID_INGREDIENT_HASHES = [
    "61c0c5a71d1f82001bdaaa6d",
    "61c0c5a71d1f82001bdaaa6f",
    "61c0c5a71d1f82001bdaaa72"
]

INVALID_INGREDIENT_HASH = "61c0c5a71d1f82001bdaaaaa"