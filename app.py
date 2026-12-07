import subprocess

def run(cmd):
    return subprocess.call(cmd, shell=True)

def get_user(db, name):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return db.execute(query)
