# app.py

from api import API

app = API()

# Function-based handlers (existing)
@app.route("/home")
def home(request, response):
    response.text = "Hello from the HOME page"

@app.route("/hello/{name}")
def greeting(request, response, name):
    response.text = f"Hello, {name}!"

# Class-based handler (new!)
@app.route("/books")
class BooksResource:
    def get(self, req, resp):
        resp.text = "List all books"
    
    def post(self, req, resp):
        resp.text = "Create a new book"

@app.route("/users/{id:d}")
class UserResource:
    def get(self, req, resp, id):
        resp.text = f"Get user {id}"
    
    def put(self, req, resp, id):
        resp.text = f"Update user {id}"
    
    def delete(self, req, resp, id):
        resp.text = f"Delete user {id}"

def sample_handler(req, resp):
    resp.text = "Django-style route registration"

app.add_route("/sample", sample_handler)

@app.route("/template")
def template_handler(req, resp):
    resp.body = app.template("index.html", context={
        "name": "PoridhiFrame", 
        "title": "Best Framework"
    }).encode()

def custom_exception_handler(request, response, exception_cls):
    response.text = f"Error occurred: {str(exception_cls)}"

app.add_exception_handler(custom_exception_handler)

@app.route("/exception")
def exception_throwing_handler(request, response):
    raise AssertionError("This handler should not be used.")