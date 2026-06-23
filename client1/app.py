from flask import Flask, request, redirect
import requests

API_URL = "http://127.0.0.1:5000/"

app = Flask(__name__)

menu = """
<style>
    .menu li{
        display: block;
        float: left;
        padding: 0 1em;
    }
    .menu {
        padding: 1em;
    }
    .menu + * {
        clear: left;
    }
</style>
<ul class="menu">
    <li><a href="/authors">Authors</a></li>
    <li><a href="/publishers">Publishers</a></li>
    <li><a href="/admin/authors">Author Management</a></li>
</ul>
<hr>
"""

@app.get("/authors")
def authors():
    response = requests.get(API_URL + "author")
    if response.status_code != 200:
        return "Gagal mengambil data", 500
    authors = response.json()
    return f"""
    <title>Authors</title>
    {menu}
    <h1>Authors</h1>
    <hr>
    <ul>
    """ + ''.join([
        f"<li><a href='author/{author['id']}'>{author['name']}</a></li>"
        for author in authors
    ]) + "</ul>"

@app.get("/author/<id>")
def author(id):
    response = requests.get(API_URL + "author/" + id)
    if response.status_code != 200:
        return "Gagal mengambil data", 500
    author = response.json()
    css = "dt{float:left;width:100px}dd:before{content:':';padding:0 1em}"
    return f"""
    <title>Author Detail</title>
    <style>{css}</style>
    {menu}
    <h1>{author['name']}</h1>
    <hr>
    <dl>
        <dt>Name</dt><dd>{author['name']}</dd>
    </dl>
    """

@app.get("/publishers")
def publishers():
    response = requests.get(API_URL + "publisher")
    if response.status_code != 200:
        return "Gagal mengambil data", 500
    publishers = response.json()
    return f"""
    <title>Publishers</title>
    {menu}
    <h1>Publishers</h1>
    <hr>
    <table border="1">
    <tr>
        <th>Name</th>
        <th>City</th>
        <th>&nbsp;</th>
    </tr>
    """ + ''.join([
        f"""
        <tr>
            <td>{publisher['name']}</td>
            <td>{publisher['city']}</td>
            <th><a href="publisher/{publisher['id']}">Lihat</a></th>
        </tr>
        """
        for publisher in publishers
    ]) + "</table>"

@app.get("/publisher/<id>")
def publisher(id):
    response = requests.get(API_URL + "publisher/" + id)
    if response.status_code != 200:
        return "Gagal mengambil data", 500
    publisher = response.json()
    css = "dt{float:left;width:100px}dd:before{content:':';padding:0 1em}"
    return f"""
    <title>Publisher Detail</title>
    <style>{css}</style>
    {menu}
    <h1>{publisher['name']}</h1>
    <hr>
    <dl>
        <dt>Name</dt><dd>{publisher['name']}</dd>
        <dt>City</dt><dd>{publisher['city']}</dd>
    </dl>
    """

@app.get("/admin/authors")
def admin_authors():
    response = requests.get(API_URL + "author")
    if response.status_code != 200:
        return "Gagal mengambil data", 500
    authors = response.json()
    return f"""
    <title>Author Management</title>
    {menu}
    <h1>Author Management</h1>
    <hr>
    <a href="/add/author">Add Author</a>
    <table border="1">
    <tr>
        <th>Name</th>
        <th>&nbsp;</th>
    </tr>
    """ + ''.join([
        f"""
        <tr>
            <td>{author['name']}</td>
            <td>
                <a href="/edit/author/{author['id']}">Edit</a>
                <a href="/delete/author/{author['id']}">Delete</a>
            </td>
        </tr>
        """
        for author in authors
    ]) + "</table>"

@app.route("/add/author", methods=["GET", "POST"])
def add_author():
    if request.method == "GET":
        return f"""
        <title>Add Author</title>
        {menu}
        <h1>Add Author</h1>
        <hr>
        <form method="POST">
            <p>
                Name<br>
                <input type="text" name="name">
            </p>
            <hr>
            <button type="submit">Simpan</button>
        </form>
        """
    else:
        name = request.form["name"]
        response = requests.post(API_URL + "author", json={
            "name": name
        })
        if response.status_code != 201:
            return "Gagal menambah data", 500
        return redirect("/admin/authors")

@app.route("/delete/author/<id>", methods=["GET", "POST"])
def delete_author(id):
    if request.method == "GET":
        response = requests.get(API_URL + "author/" + id)
        if response.status_code != 200:
            return "Gagal mengambil data", 500
        author = response.json()
        css = "dt{float:left;width:100px}dd:before{content:':';padding:0 1em}"
        return f"""
        <title>Delete Author</title>
        <style>{css}</style>
        {menu}
        <h1>{author['name']}</h1>
        <hr>
        <dl>
            <dt>Name</dt><dd>{author['name']}</dd>
        </dl>
        <form method="POST">
            <p>Apakah Anda benar-benar mau menghapus author ini?</p>
            <hr>
            <button type="submit">Delete</button>
        </form>
        """
    else:
        response = requests.delete(API_URL + "author/" + id)
        if response.status_code != 200:
            return "Gagal menghapus data", 500
        return redirect("/admin/authors")

@app.route("/edit/author/<id>", methods=["GET", "POST"])
def edit_author(id):
    if request.method == "GET":
        response = requests.get(API_URL + "author/" + id)
        if response.status_code != 200:
            return "Gagal mengambil data", 500
        author = response.json()
        return f"""
        <title>Edit Author</title>
        {menu}
        <h1>{author['name']}</h1>
        <form method="POST">
            <p>
                Name<br>
                <input type="text" name="name" value="{author['name']}">
            </p>
            <hr>
            <button type="submit">Save</button>
        </form>
        """
    else:
        name = request.form["name"]
        response = requests.put(API_URL + "author/" + id, json={
            "name": name
        })
        if response.status_code != 200:
            return "Gagal mengedit data", 500
        return redirect("/admin/authors")

if __name__ == "__main__":
    app.run(debug=True, port=5001)