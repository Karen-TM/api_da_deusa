# Importa Flask para criar o backend e jsonify para retornar JSON
from flask import Flask, render_template_string, jsonify
# Importa random para escolher frases aleatórias
import random

# Cria a aplicação Flask
app = Flask(__name__)

# ----------------------------
# Base de dados de afirmações
# Cada tema tem sua lista de frases com emojis
# ----------------------------
affirmations = {
    "beleza": [
        "Eu sou linda, radiante e cheia de confiança. 💖",
        "Minha beleza interior e exterior brilha sempre. ✨",
        "Meus sorrisos iluminam tudo ao meu redor. 💕"
    ],
    "poder": [
        "Sou disciplinada e consistente com meus sonhos. 💫",
        "Minha energia cria oportunidades perfeitas. 💎",
        "Nada pode me abalar, meu poder é inabalável. ⚡"
    ],
    "calma": [
        "Minha respiração me traz paz e clareza. 🌸",
        "Existe força no meu silêncio e sabedoria na minha calma. 🌿",
        "Sou serena, centrada e naturalmente poderosa. 💜"
    ]
}

# ----------------------------
# HTML do site usando render_template_string
# Mantemos tudo no mesmo arquivo, sem precisar de .html externo
# ----------------------------
HTML_PAGE = r"""<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>API da Deusa ✨</title>
    <style>
        /* ----------------------------
        Estilo geral do site
        ---------------------------- */
        body { 
            font-family: 'Arial', sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            text-align: center;
            overflow: hidden;
            margin: 0;
            padding: 0;
            /* Fundo rosa pastel padrão */
            background: #00CED1;
            transition: background 0.5s; /* animação de troca de cor */
        }

        /* Título principal com brilhos */
        h1 {
            font-size: 3em;
            color: #D2B48C;
            text-shadow: 0 0 10px #fff, 0 0 20px #ffb6c1;
            margin-bottom: 20px;
        }

        /* Parágrafo das frases */
        p {
            font-size: 1.5em;
            color: #C8A2C8;
            margin-bottom: 40px;
            text-shadow: 0 0 5px #fff;
        }

        /* Botões para gerar frases por tema */
        button {
            padding: 15px 30px;
            font-size: 1.2em;
            border: none;
            border-radius: 15px;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 0 10px #fff;
            margin: 5px;
        }

        /* Cores específicas por tema */
        .beleza { background-color: #ffb6c1; }
        .beleza:hover { background-color: #ff9ecf; }
        .poder { background-color: #ff9f79; }
        .poder:hover { background-color: #ff7b50; }
        .calma { background-color: #b19cd9; }
        .calma:hover { background-color: #9a81c1; }

        /* Bolhas animadas */
        .bubble {
            position: absolute;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.5);
            animation: rise 10s infinite;
            pointer-events: none;
        }
        @keyframes rise {
            0% { transform: translateY(100vh) scale(0.5); opacity: 0; }
            50% { opacity: 1; }
            100% { transform: translateY(-10vh) scale(1); opacity: 0; }
        }
    </style>
</head>
<body>
    <!-- Título -->
    <h1>✨ Você é uma Deusa ✨ 💖</h1>
    <!-- Parágrafo que vai receber a frase -->
    <p id="affirmation">Clique em um botão para receber sua afirmação! 💕</p>
    <!-- Botões de tema -->
    <button class="beleza" onclick="generateAffirmation('beleza')">Beleza ✨</button>
    <button class="poder" onclick="generateAffirmation('poder')">Poder ⚡</button>
    <button class="calma" onclick="generateAffirmation('calma')">Calma 🌿</button>

    <script>
        // ----------------------------
        // Função para requisitar uma frase do backend
        // ----------------------------
        async function generateAffirmation(theme) {
            // Chama a rota /quote/<tema> usando fetch
            const response = await fetch('/quote/' + theme);
            const data = await response.json();
            // Atualiza o texto do parágrafo com a frase recebida
            document.getElementById('affirmation').textContent = data.afirmacao;

            // Troca a cor do fundo de acordo com o tema
            if(theme === 'beleza') document.body.style.background = '#ffd6e8';
            if(theme === 'poder') document.body.style.background = '#ffdab3';
            if(theme === 'calma') document.body.style.background = '#d3c0f9';
        }

        // ----------------------------
        // Função para criar bolhas animadas
        // ----------------------------
        function createBubble() {
            const bubble = document.createElement('div');
            bubble.classList.add('bubble');
            const size = Math.random() * 50 + 20 + 'px';
            bubble.style.width = size;
            bubble.style.height = size;
            bubble.style.left = Math.random() * 100 + 'vw';
            bubble.style.animationDuration = (Math.random() * 5 + 5) + 's';
            document.body.appendChild(bubble);
            setTimeout(() => { bubble.remove(); }, 10000);
        }

        // Cria bolhas a cada 0.5 segundos
        setInterval(createBubble, 500);
    </script>
</body>
</html>
"""

# ----------------------------
# Rota principal do site
# Retorna o HTML com todos os botões e animações
# ----------------------------
@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

# ----------------------------
# Rota para gerar frase aleatória por tema
# Recebe o tema na URL: /quote/beleza ou /quote/poder
# ----------------------------
@app.route('/quote/<theme>')
def get_quote(theme):
    # Verifica se o tema existe
    if theme not in affirmations:
        return jsonify({"afirmacao": "Tema não encontrado! 💖"})
    # Retorna uma frase aleatória do tema escolhido
    return jsonify({"afirmacao": random.choice(affirmations[theme])})

# ----------------------------
# Inicia o servidor Flask
# ----------------------------
if __name__ == '__main__':
    app.run(debug=True)


