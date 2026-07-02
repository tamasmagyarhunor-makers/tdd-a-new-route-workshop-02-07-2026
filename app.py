import os
from flask import Flask, request, render_template
from lib.database_connection import get_flask_database_connection
from lib.car_repository import CarRepository
from lib.toy_repository import ToyRepository

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==


# == Example Code Below ==

# GET /emoji
# Returns a smiley face in HTML
# Try it:
#   ; open http://localhost:5001/emoji
@app.route('/emoji', methods=['GET'])
def get_emoji():
    # We use `render_template` to send the user the file `emoji.html`
    # But first, it gets processed to look for placeholders like {{ emoji }}
    # These placeholders are replaced with the values we pass in as arguments
    return render_template('emoji.html', emoji=':)')

@app.route('/cars', methods=['GET'])
def get_cars():
    conn = get_flask_database_connection(app)
    car_repo = CarRepository(conn)

    cars = car_repo.all()
    message = "Hunors car store"

    return render_template('cars/index.html', cars=cars, message=message)

@app.route('/api/cars', methods=['GET'])
def get_cars_api():
    conn = get_flask_database_connection(app)
    car_repo = CarRepository(conn)

    cars = car_repo.all()

    return [car.__dict__ for car in cars]

@app.route('/api/toys', methods=['GET'])
def get_toys_api():
    conn = get_flask_database_connection(app)
    toy_repo = ToyRepository(conn)

    toys = toy_repo.all()

    # return render_template("toys/index.html", toys=toys)
    return [toy.__dict__ for toy in toys], 200

# This imports some more example routes for you to see how they work
# You can delete these lines if you don't need them.
from example_routes import apply_example_routes
apply_example_routes(app)

# == End Example Code ==

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
