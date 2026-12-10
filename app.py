
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="fr">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>NovaCloud | Deployment Successful</title>

        <style>

            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: "Segoe UI", Arial, sans-serif;
                background: #0f172a;
                color: #f8fafc;
                min-height: 100vh;
                display: flex;
                flex-direction: column;
            }

            header {
                display: flex;
                align-items: center;
                justify-content: space-between;
                padding: 25px 7%;
                border-bottom: 1px solid #334155;
            }

            .brand {
                display: flex;
                align-items: center;
                gap: 14px;
            }

            .logo {
                width: 45px;
                height: 45px;
                background: #2563eb;
                border-radius: 9px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-weight: bold;
                font-size: 19px;
            }

            .brand h1 {
                font-size: 25px;
                letter-spacing: -1px;
            }

            .platform {
                color: #94a3b8;
                font-size: 12px;
                letter-spacing: 2px;
            }

            main {
                width: 90%;
                max-width: 1000px;
                margin: auto;
                padding: 60px 0;
            }

            .hero {
                text-align: center;
                padding: 35px 20px;
            }

            .success-icon {
                width: 75px;
                height: 75px;
                border: 3px solid #22c55e;
                border-radius: 50%;
                color: #22c55e;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 38px;
                margin: 0 auto 25px;
            }

            .hero h2 {
                font-size: 42px;
                letter-spacing: -1.5px;
                margin-bottom: 18px;
            }

            .hero p {
                color: #94a3b8;
                font-size: 17px;
                line-height: 1.8;
            }

            .status {
                display: inline-flex;
                align-items: center;
                gap: 10px;
                margin-top: 25px;
                padding: 10px 20px;
                background: #052e16;
                color: #86efac;
                border: 1px solid #166534;
                border-radius: 6px;
                font-size: 12px;
                font-weight: 600;
            }

            .status-dot {
                width: 9px;
                height: 9px;
                border-radius: 50%;
                background: #22c55e;
            }

            .section-title {
                font-size: 14px;
                color: #94a3b8;
                letter-spacing: 2px;
                margin: 45px 0 20px;
                text-align: center;
            }

            .technologies {
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 18px;
            }

            .card {
                background: #1e293b;
                border: 1px solid #334155;
                border-radius: 10px;
                padding: 25px;
                transition: 0.2s;
            }

            .card:hover {
                border-color: #3b82f6;
                transform: translateY(-3px);
            }

            .card-icon {
                width: 45px;
                height: 45px;
                background: #172554;
                color: #60a5fa;
                border-radius: 8px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-weight: bold;
                font-size: 13px;
                margin-bottom: 18px;
            }

            .card h3 {
                font-size: 19px;
                margin-bottom: 10px;
            }

            .card p {
                font-size: 13px;
                line-height: 1.7;
                color: #94a3b8;
            }

            .information {
                margin-top: 30px;
                padding: 22px;
                background: #111827;
                border: 1px solid #334155;
                border-radius: 10px;
            }

            .info-row {
                display: flex;
                justify-content: space-between;
                gap: 15px;
                padding: 13px 0;
                border-bottom: 1px solid #334155;
                font-size: 14px;
            }

            .info-row:last-child {
                border-bottom: none;
            }

            .info-label {
                color: #94a3b8;
            }

            .info-value {
                font-weight: 600;
            }

            .green {
                color: #4ade80;
            }

            footer {
                text-align: center;
                padding: 25px;
                border-top: 1px solid #334155;
                color: #94a3b8;
                font-size: 12px;
            }

            footer p {
                margin-top: 8px;
            }

            @media (max-width: 800px) {

                .technologies {
                    grid-template-columns: repeat(2, 1fr);
                }

                .hero h2 {
                    font-size: 32px;
                }

                .platform {
                    display: none;
                }

            }

            @media (max-width: 480px) {

                .technologies {
                    grid-template-columns: 1fr;
                }

                .hero h2 {
                    font-size: 26px;
                }

                .hero p {
                    font-size: 14px;
                }

                main {
                    padding: 25px 0;
                }

            }

        </style>

    </head>

    <body>

        <header>

            <div class="brand">

                <div class="logo">NC</div>

                <h1>NovaCloud</h1>

            </div>

            <span class="platform">
                PRIVATE PAAS PLATFORM
            </span>

        </header>

        <main>

            <section class="hero">

                <div class="success-icon">
                    &#10003;
                </div>

                <h2>Deployment successful.</h2>

                <p>
                    Votre application Flask est accessible
                    sur la plateforme NovaCloud.
                    <br>
                    From code to cloud.
                </p>

                <div class="status">

                    <span class="status-dot"></span>

                    APPLICATION OPERATIONNELLE

                </div>

            </section>

            <h2 class="section-title">
                TECHNOLOGIES DE LA PLATEFORME
            </h2>

            <section class="technologies">

                <div class="card">

                    <div class="card-icon">PVE</div>

                    <h3>Proxmox</h3>

                    <p>
                        Infrastructure cloud et gestion
                        des conteneurs LXC.
                    </p>

                </div>

                <div class="card">

                    <div class="card-icon">TF</div>

                    <h3>Terraform</h3>

                    <p>
                        Provisionnement de
                        l'infrastructure as Code.
                    </p>

                </div>

                <div class="card">

                    <div class="card-icon">ANS</div>

                    <h3>Ansible</h3>

                    <p>
                        Automatisation de la configuration
                        et du déploiement.
                    </p>

                </div>

                <div class="card">

                    <div class="card-icon">PY</div>

                    <h3>Flask</h3>

                    <p>
                        Framework Python pour
                        les applications web.
                    </p>

                </div>

            </section>

            <section class="information">

                <div class="info-row">

                    <span class="info-label">
                        Plateforme
                    </span>

                    <span class="info-value">
                        NovaCloud PaaS
                    </span>

                </div>

                <div class="info-row">

                    <span class="info-label">
                        Framework
                    </span>

                    <span class="info-value">
                        Flask / Python
                    </span>

                </div>

                <div class="info-row">

                    <span class="info-label">
                        Source du projet
                    </span>

                    <span class="info-value">
                        GitHub
                    </span>

                </div>

                <div class="info-row">

                    <span class="info-label">
                        Statut HTTP de cette page
                    </span>

                    <span class="info-value green">
                        200 OK
                    </span>

                </div>

            </section>

        </main>

        <footer>

            NovaCloud &copy; 2026 — Private PaaS Platform

            <p>
                Proxmox | Terraform | Ansible | Flask | GitHub
            </p>

        </footer>

    </body>

    </html>
    """


if __name__ == "__main__":
    app.run()

