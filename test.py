from flask import Flask, render_template_string


app = Flask(__name__)


PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Hello Page</title>
    <style>
        :root {
            --bg: #f7efe4;
            --ink: #122028;
            --accent: #e85d3f;
            --accent-dark: #8f2d1d;
            --card: rgba(255, 250, 243, 0.82);
            --line: rgba(18, 32, 40, 0.12);
            --shadow: 0 24px 70px rgba(55, 38, 20, 0.18);
        }

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;
            font-family: Georgia, "Times New Roman", serif;
            color: var(--ink);
            background:
                radial-gradient(circle at top left, rgba(232, 93, 63, 0.24), transparent 32%),
                radial-gradient(circle at bottom right, rgba(18, 32, 40, 0.16), transparent 28%),
                linear-gradient(135deg, #fff8ef 0%, #f7efe4 42%, #efe1ce 100%);
            display: grid;
            place-items: center;
            overflow: hidden;
        }

        .orb {
            position: fixed;
            border-radius: 999px;
            filter: blur(8px);
            opacity: 0.7;
            animation: drift 11s ease-in-out infinite;
        }

        .orb-a {
            width: 220px;
            height: 220px;
            top: 6%;
            left: -4%;
            background: rgba(232, 93, 63, 0.24);
        }

        .orb-b {
            width: 300px;
            height: 300px;
            right: -7%;
            bottom: -4%;
            background: rgba(18, 32, 40, 0.14);
            animation-delay: -4s;
        }

        .frame {
            width: min(960px, calc(100vw - 32px));
            min-height: 560px;
            background: var(--card);
            backdrop-filter: blur(12px);
            border: 1px solid var(--line);
            border-radius: 28px;
            box-shadow: var(--shadow);
            display: grid;
            grid-template-columns: 1.2fr 0.8fr;
            overflow: hidden;
        }

        .hero {
            padding: 56px;
            position: relative;
        }

        .eyebrow {
            display: inline-block;
            padding: 8px 14px;
            border-radius: 999px;
            background: rgba(232, 93, 63, 0.12);
            color: var(--accent-dark);
            font-size: 0.82rem;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }

        h1 {
            margin: 22px 0 18px;
            font-size: clamp(3rem, 8vw, 6rem);
            line-height: 0.92;
            letter-spacing: -0.05em;
        }

        .lead {
            max-width: 34rem;
            font-size: 1.1rem;
            line-height: 1.7;
            color: rgba(18, 32, 40, 0.8);
        }

        .actions {
            display: flex;
            gap: 14px;
            margin-top: 28px;
            flex-wrap: wrap;
        }

        .button {
            text-decoration: none;
            padding: 14px 20px;
            border-radius: 999px;
            font-weight: 700;
            transition: transform 160ms ease, box-shadow 160ms ease;
        }

        .button:hover {
            transform: translateY(-2px);
        }

        .button-primary {
            color: white;
            background: linear-gradient(135deg, var(--accent), #ff8a4c);
            box-shadow: 0 14px 28px rgba(232, 93, 63, 0.22);
        }

        .button-secondary {
            color: var(--ink);
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.5);
        }

        .notes {
            display: grid;
            grid-template-rows: repeat(3, 1fr);
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.65), rgba(255, 255, 255, 0.38)),
                repeating-linear-gradient(
                    180deg,
                    transparent 0 42px,
                    rgba(18, 32, 40, 0.06) 42px 43px
                );
            border-left: 1px solid var(--line);
            padding: 28px;
            gap: 18px;
        }

        .note {
            align-self: center;
            padding: 18px;
            border-radius: 20px;
            border: 1px solid rgba(18, 32, 40, 0.08);
            background: rgba(255, 255, 255, 0.62);
            transform: rotate(var(--tilt));
        }

        .note strong {
            display: block;
            margin-bottom: 6px;
            font-size: 0.92rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--accent-dark);
        }

        .note p {
            margin: 0;
            line-height: 1.6;
        }

        @keyframes drift {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(22px); }
        }

        @media (max-width: 800px) {
            .frame {
                grid-template-columns: 1fr;
            }

            .hero {
                padding: 36px 26px;
            }

            .notes {
                border-left: 0;
                border-top: 1px solid var(--line);
            }
        }
    </style>
</head>
<body>
    <div class="orb orb-a"></div>
    <div class="orb orb-b"></div>

    <main class="frame">
        <section class="hero">
            <span class="eyebrow">Fresh Layout</span>
            <h1>Hello,<br>world.</h1>
            <p class="lead">
                A warm little landing page with a magazine-style split layout,
                soft paper tones, and just enough motion to feel alive.
            </p>
            <div class="actions">
                <a class="button button-primary" href="#">Say Hello</a>
                <a class="button button-secondary" href="#">Explore More</a>
            </div>
        </section>

        <aside class="notes">
            <article class="note" style="--tilt: -2deg;">
                <strong>Layout</strong>
                <p>Large editorial heading paired with a structured side column.</p>
            </article>
            <article class="note" style="--tilt: 1.5deg;">
                <strong>Mood</strong>
                <p>Warm gradients and glassy surfaces keep it playful without feeling generic.</p>
            </article>
            <article class="note" style="--tilt: -1deg;">
                <strong>Ready</strong>
                <p>This page is served directly by Flask, so you can extend it anytime.</p>
            </article>
        </aside>
    </main>
</body>
</html>
"""


@app.route("/")
def hello():
    return render_template_string(PAGE)


if __name__ == "__main__":
    app.run(debug=True)
