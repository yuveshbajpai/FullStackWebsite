from flask import Flask,request,jsonify,render_template
#render_template
#static{variable}

app = Flask(__name__)

@app.route("/")

def home_page():
   return render_template('index.html', first_name='Yuvesh')

@app.route("/about")
def about_page():
    return render_template('about.html')

@app.route("/contacts")
def contact_page():
    return render_template('contacts.html')


@app.route("/registration")
def form():
    return render_template('registration.html')

@app.post("/create-account")
def create_account():
    first_name=request.form.get('first_name')
    last_name =request.form.get('last_name')
    return render_template('accounts.html' , first_name=first_name , last_name=last_name)

if __name__=="__main__":
   app.run(debug=True)