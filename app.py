from flask import Flask, redirect, render_template, request, jsonify, url_for

from database import create_tables, add_intern,get_all_interns,get_intern_by_id,update_intern,delete_intern,mark_attendance,assign_mentor
from validators import validate_intern

app = Flask(__name__)

create_tables()
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    try:

        name = data["name"]
        email = data["email"]
        domain = data["domain"]
        duration = data["duration"]
        validate_intern(name, email, duration)

        intern_id = add_intern(
            name,
            email,
            domain,
            duration
        )

        return jsonify({
            "message": "Intern registered successfully.",
            "intern_id": intern_id
        }), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400
    
@app.route("/interns", methods=["GET"])
def get_interns():

    interns = get_all_interns()

    intern_list = []

    for intern in interns:

        intern_list.append({
            "intern_id": intern[0],
            "name": intern[1],
            "email": intern[2],
            "domain": intern[3]
        })

    return jsonify(intern_list), 200

@app.route("/intern/<int:intern_id>", methods=["PUT"])
def update_intern_details(intern_id):

    data = request.get_json()

    try:
        name = data["name"]
        email = data["email"]
        domain = data["domain"]

        validate_intern(name, email, 6)

        update_intern(
            intern_id,
            name,
            email,
            domain
        )

        return jsonify({
            "message": "Intern updated successfully."
        }), 200

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400
    
@app.route("/intern/<int:intern_id>", methods=["DELETE"])
def delete_intern_details(intern_id):

    try:

        delete_intern(intern_id)

        return jsonify({
            "message": "Intern deleted successfully."
        }), 200

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400
    
@app.route("/attendance", methods=["POST"])
def attendance():

    data = request.get_json()

    try:

        intern_id = data["intern_id"]
        date = data["date"]
        status = data["status"]

        mark_attendance(
            intern_id,
            date,
            status
        )

        return jsonify({
            "message": "Attendance marked successfully."
        }), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400

@app.route("/assign-mentor", methods=["POST"])
def assign_mentor_route():

    data = request.get_json()

    try:

        intern_id = data["intern_id"]
        mentor_id = data["mentor_id"]

        assign_mentor(
            intern_id,
            mentor_id
        )

        return jsonify({
            "message": "Mentor assigned successfully."
        }), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400
    
@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        domain = request.form["domain"]
        duration = request.form["duration"]

        validate_intern(name, email, duration)

        add_intern(
            name,
            email,
            domain,
            duration
        )

        return redirect(url_for("view"))

    return render_template("add_intern.html")

@app.route("/view")
def view():

    interns = get_all_interns()

    return render_template(
        "view_interns.html",
        interns=interns
    )

@app.route("/edit/<int:intern_id>", methods=["GET", "POST"])
def edit(intern_id):

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        domain = request.form["domain"]

        update_intern(
            intern_id,
            name,
            email,
            domain
        )

        return redirect(url_for("view"))

    intern = get_intern_by_id(intern_id)

    return render_template(
        "edit_intern.html",
        intern=intern
    )

@app.route("/delete/<int:intern_id>")
def delete(intern_id):

    delete_intern(intern_id)

    return redirect(url_for("view"))

if __name__ == "__main__":
    app.run(debug=True)