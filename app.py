from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Bienvenue sur Siwar Cloud</h1>
    <h2>Application GitHub déployée avec succès !</h2>
    <p>Proxmox - Terraform - Ansible - Flask</p>
    """

if __name__ == "__main__":
    app.run()
