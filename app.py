import os
from flask import Flask, request

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==
# @app.route('/', methods=['GET'])
# def index():
#     return 'Some response data'

@app.route('/hello', methods=['GET'])
def hello():
    name = request.args['name']
    return f"Hello {name}!"

@app.route('/goodbye', methods=['POST'])
def goodbye():
    name = request.form['name']
    return f"Goodbye {name}!"

@app.route('/submit', methods=['POST'])
def name_and_message():
    name = request.form['name']
    message = request.form['message']
    return f'Thanks {name}, you sent this message: "{message}"'

@app.route('/wave', methods=['GET'])
def wave():
    name = request.args['name']
    return f"I am waving at {name}"


@app.route('/count_vowels', methods=['POST'])
def vowel_counter():
    text = request.form['text']
    vowel_count = 0
    for char in text:
        if char.lower() in "aeiou":
            vowel_count += 1
    return f'There are {vowel_count} vowels in "{text}"'

@app.route('/sort-names', methods=['POST'])
def name_sorter():
    if 'names' not in request.form:
        return 'Please provide a list of names', 400
    names = request.form['names']
    names_list = names.split(",")
    names_list.sort()
    return ','.join(names_list)

@app.route('/names', methods=['GET'])
def name_add_and_sort():
    names = ['Alice', 'Julia', 'Karim']
    new_names = request.args['add'].split(",")
    names.extend(new_names)
    names = sorted(names)
    return ', '.join(names)


# == Example Code Below ==

# GET /emoji
# Returns a emojiy face
# Try it:
#   ; curl http://127.0.0.1:5001/emoji
@app.route('/emoji', methods=['GET'])
def get_emoji():
    return ":)"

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

