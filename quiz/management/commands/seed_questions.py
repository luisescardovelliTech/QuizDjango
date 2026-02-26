from django.core.management.base import BaseCommand
from quiz.models import Question


class Command(BaseCommand):
    help = 'Popula o banco com perguntas do quiz'

    def handle(self, *args, **options):
        self.stdout.write('Criando perguntas...')

        # =====================================================
        # PERGUNTAS PYTHON BÁSICO (if/else/elif/for/while)
        # 18 perguntas para permitir rotação ao resetar
        # =====================================================
        python_questions = [
            {
                'title': 'Verificar Par ou Ímpar',
                'description': 'Escreva um código Python que receba um número na variável "num" (já definida) e imprima "Par" se o número for par, ou "Ímpar" se for ímpar.',
                'code_template': 'num = 7\n# Escreva seu código abaixo\n',
                'expected_output': 'if|else|num % 2|print',
                'difficulty': 1,
            },
            {
                'title': 'Classificar Idade',
                'description': 'Escreva um código que classifique uma pessoa pela idade (variável "idade" já definida):\n- Menor que 12: "Criança"\n- Entre 12 e 17: "Adolescente"\n- Entre 18 e 59: "Adulto"\n- 60 ou mais: "Idoso"',
                'code_template': 'idade = 25\n# Escreva seu código abaixo\n',
                'expected_output': 'if|elif|else|print',
                'difficulty': 1,
            },
            {
                'title': 'Calculadora Simples',
                'description': 'Escreva um código que receba dois números (a e b) e uma operação (op). Use if/elif/else para:\n- "+": soma\n- "-": subtração\n- "*": multiplicação\n- "/": divisão (verificar divisão por zero)',
                'code_template': 'a = 10\nb = 5\nop = "+"\n# Escreva seu código abaixo\n',
                'expected_output': 'if|elif|else|print',
                'difficulty': 2,
            },
            {
                'title': 'Verificar Triângulo',
                'description': 'Dados três lados (a, b, c), verifique se eles podem formar um triângulo (cada lado deve ser menor que a soma dos outros dois). Se sim, imprima "Triângulo válido", senão "Triângulo inválido".',
                'code_template': 'a = 3\nb = 4\nc = 5\n# Escreva seu código abaixo\n',
                'expected_output': 'if|else|print',
                'difficulty': 2,
            },
            {
                'title': 'Nota do Aluno',
                'description': 'Escreva um código que converta uma nota numérica (0-100) para conceito:\n- 90-100: "A"\n- 80-89: "B"\n- 70-79: "C"\n- 60-69: "D"\n- Abaixo de 60: "F"',
                'code_template': 'nota = 85\n# Escreva seu código abaixo\n',
                'expected_output': 'if|elif|else|print',
                'difficulty': 1,
            },
            {
                'title': 'Soma de Lista',
                'description': 'Escreva um código usando um loop "for" que some todos os números de uma lista e imprima o resultado. NÃO use a função sum().',
                'code_template': 'numeros = [10, 20, 30, 40, 50]\ntotal = 0\n# Escreva seu código abaixo\n',
                'expected_output': 'for|in|total|print',
                'difficulty': 1,
            },
            {
                'title': 'Tabuada',
                'description': 'Escreva um código usando "for" que imprima a tabuada do número 7 (de 1 a 10). Formato: "7 x 1 = 7".',
                'code_template': '# Escreva seu código abaixo\n',
                'expected_output': 'for|range|print',
                'difficulty': 1,
            },
            {
                'title': 'Contar Vogais',
                'description': 'Escreva um código usando "for" que conte o número de vogais em uma string e imprima o resultado.',
                'code_template': 'texto = "Python e muito legal"\ncontador = 0\n# Escreva seu código abaixo\n',
                'expected_output': 'for|in|if|print',
                'difficulty': 2,
            },
            {
                'title': 'Números Pares com For',
                'description': 'Escreva um código usando "for" e "range" que imprima todos os números pares de 0 a 20 (inclusive).',
                'code_template': '# Escreva seu código abaixo\n',
                'expected_output': 'for|range|print',
                'difficulty': 1,
            },
            {
                'title': 'Fatorial com For',
                'description': 'Escreva um código usando "for" que calcule o fatorial de um número n e imprima o resultado. (Ex: 5! = 120)',
                'code_template': 'n = 5\nfatorial = 1\n# Escreva seu código abaixo\n',
                'expected_output': 'for|range|fatorial|print',
                'difficulty': 2,
            },
            {
                'title': 'Contagem Regressiva',
                'description': 'Escreva um código usando "while" que faça uma contagem regressiva de 10 até 1, e ao final imprima "Lançar!".',
                'code_template': '# Escreva seu código abaixo\n',
                'expected_output': 'while|print',
                'difficulty': 1,
            },
            {
                'title': 'Soma até 100',
                'description': 'Escreva um código usando "while" que some números de 1 em 1 até que a soma ultrapasse 100. Imprima o último número adicionado e a soma final.',
                'code_template': 'soma = 0\nnum = 0\n# Escreva seu código abaixo\n',
                'expected_output': 'while|soma|print',
                'difficulty': 2,
            },
            {
                'title': 'Adivinhar Número (while True)',
                'description': 'Escreva um código usando "while True" que simule um jogo de adivinhação. Use uma lista de tentativas. Para cada tentativa, verifique se é igual ao número secreto. Se sim, imprima "Acertou!" e saia do loop com break.',
                'code_template': 'secreto = 7\ntentativas = [3, 5, 7]\nindice = 0\n# Escreva seu código abaixo\n',
                'expected_output': 'while True|if|break|print',
                'difficulty': 2,
            },
            {
                'title': 'Menu com While True',
                'description': 'Escreva um código usando "while True" que simule um menu com opções:\n1. Olá\n2. Tchau\n3. Sair\nUse uma lista de escolhas para simular a entrada. Quando a opção for 3, use break para sair.',
                'code_template': 'escolhas = [1, 2, 3]\nindice = 0\n# Escreva seu código abaixo\n',
                'expected_output': 'while True|if|elif|break|print',
                'difficulty': 2,
            },
            {
                'title': 'Fibonacci com While',
                'description': 'Escreva um código usando "while" que imprima os números da sequência de Fibonacci menores que 100.',
                'code_template': 'a = 0\nb = 1\n# Escreva seu código abaixo\n',
                'expected_output': 'while|print',
                'difficulty': 3,
            },
            {
                'title': 'Divisões Sucessivas',
                'description': 'Escreva um código usando "while" que divida um número por 2 repetidamente até que ele seja menor que 1. Imprima cada valor.',
                'code_template': 'num = 64\n# Escreva seu código abaixo\n',
                'expected_output': 'while|num|print',
                'difficulty': 2,
            },
            {
                'title': 'Validar Senha (while True)',
                'description': 'Escreva um código usando "while True" que verifique senhas de uma lista. Se a senha for "python123", imprima "Acesso permitido" e saia com break. Senão, imprima "Senha incorreta".',
                'code_template': 'senhas = ["abc", "123", "python123"]\nindice = 0\n# Escreva seu código abaixo\n',
                'expected_output': 'while True|if|break|print',
                'difficulty': 2,
            },
            {
                'title': 'Maior e Menor de Lista',
                'description': 'Escreva um código usando "for" que encontre o maior e o menor número de uma lista. NÃO use min() e max().',
                'code_template': 'numeros = [34, 12, 89, 3, 56, 78, 1]\n# Escreva seu código abaixo\n',
                'expected_output': 'for|if|print',
                'difficulty': 2,
            },
        ]

        for q_data in python_questions:
            Question.objects.update_or_create(
                title=q_data['title'],
                defaults={
                    'category': 'python',
                    'question_type': 'code',
                    'description': q_data['description'],
                    'code_template': q_data['code_template'],
                    'expected_output': q_data['expected_output'],
                    'difficulty': q_data['difficulty'],
                }
            )
            self.stdout.write(f"  ✓ Python: {q_data['title']}")

        # =====================================================
        # PERGUNTAS SCRAPY (CÓDIGO - Editor)
        # 10 variações para permitir rotação
        # =====================================================
        scrapy_questions = [
            # --- PERGUNTA 1: Percorrendo lista com for ---
            {
                'title': 'Scrapy: Percorrendo Lista com For',
                'description': 'Dado o HTML abaixo, implemente o método parse() utilizando um for para percorrer todos os <li> dentro da <ul> e retornar cada produto.\n\nHTML:\n<ul>\n  <li>Notebook</li>\n  <li>Mouse</li>\n  <li>Teclado</li>\n</ul>\n\nO retorno deve ser no formato: {"produto": "Notebook"}, {"produto": "Mouse"}, etc.',
                'code_template': 'def parse(self, response):\n    # escreva seu código aqui\n',
                'expected_output': 'for|css|li|yield|produto',
                'difficulty': 1,
            },
            {
                'title': 'Scrapy: Percorrendo Itens de Menu',
                'description': 'Dado o HTML abaixo, implemente o método parse() utilizando um for para percorrer todos os <a> dentro da <nav> e retornar o texto de cada link.\n\nHTML:\n<nav>\n  <a href="/home">Home</a>\n  <a href="/sobre">Sobre</a>\n  <a href="/contato">Contato</a>\n</nav>\n\nO retorno deve ser: {"menu": "Home"}, {"menu": "Sobre"}, etc.',
                'code_template': 'def parse(self, response):\n    # escreva seu código aqui\n',
                'expected_output': 'for|css|a|yield|menu',
                'difficulty': 1,
            },
            # --- PERGUNTA 2: Extraindo título e preço ---
            {
                'title': 'Scrapy: Extraindo Título e Preço',
                'description': 'Dado o HTML abaixo, utilize um for para percorrer cada div.item e retornar nome e preço.\n\nHTML:\n<div class="item">\n  <h2>Camisa</h2>\n  <span class="preco">R$ 59,90</span>\n</div>\n<div class="item">\n  <h2>Calça</h2>\n  <span class="preco">R$ 120,00</span>\n</div>\n\nO retorno deve ser: {"nome": "Camisa", "preco": "R$ 59,90"}, etc.',
                'code_template': 'def parse(self, response):\n    # escreva seu código aqui\n',
                'expected_output': 'for|css|div.item|h2|preco|yield',
                'difficulty': 2,
            },
            {
                'title': 'Scrapy: Extraindo Nome e Estoque',
                'description': 'Dado o HTML abaixo, utilize um for para percorrer cada div.produto e retornar nome e quantidade em estoque.\n\nHTML:\n<div class="produto">\n  <h3>Monitor</h3>\n  <span class="estoque">15 unidades</span>\n</div>\n<div class="produto">\n  <h3>Teclado</h3>\n  <span class="estoque">42 unidades</span>\n</div>\n\nO retorno deve ser: {"nome": "Monitor", "estoque": "15 unidades"}, etc.',
                'code_template': 'def parse(self, response):\n    # escreva seu código aqui\n',
                'expected_output': 'for|css|div.produto|h3|estoque|yield',
                'difficulty': 2,
            },
            # --- PERGUNTA 3: Seguindo links ---
            {
                'title': 'Scrapy: Seguindo Links de Categorias',
                'description': 'Dado o HTML abaixo, percorra todos os links dentro da <nav> e utilize response.follow() para acessar cada categoria.\n\nHTML:\n<nav>\n  <a href="/tecnologia">Tecnologia</a>\n  <a href="/esportes">Esportes</a>\n</nav>\n\nUse response.follow() com callback=self.parse_category',
                'code_template': 'def parse(self, response):\n    # escreva seu código aqui\n',
                'expected_output': 'for|css|a|response.follow|callback',
                'difficulty': 2,
            },
            {
                'title': 'Scrapy: Seguindo Links de Paginação',
                'description': 'Dado o HTML abaixo, implemente o método parse() para seguir o link da próxima página usando response.follow().\n\nHTML:\n<div class="paginacao">\n  <a href="/page/2" class="next">Próxima</a>\n</div>\n\nVerifique se o link existe antes de seguir.',
                'code_template': 'def parse(self, response):\n    # extraia os dados da página atual...\n\n    # siga para a próxima página\n',
                'expected_output': 'css|next|response.follow|callback|if',
                'difficulty': 2,
            },
            # --- PERGUNTA 4: .get() e .getall() ---
            {
                'title': 'Scrapy: Usando .get() e .getall()',
                'description': 'Dado o HTML abaixo, escreva duas linhas de código:\n- Uma usando .get() para pegar o primeiro item\n- Outra usando .getall() para pegar todos os itens\n\nHTML:\n<ul class="tags">\n  <li>Produto em promoção</li>\n  <li>Frete grátis</li>\n  <li>Novo</li>\n</ul>\n\nDepois, explique na prática (em comentário) qual a diferença entre .get() e .getall().',
                'code_template': 'def parse(self, response):\n    # Use .get() aqui\n\n    # Use .getall() aqui\n\n    # Explique a diferença em comentário\n',
                'expected_output': '.get()|.getall()|css',
                'difficulty': 1,
            },
            {
                'title': 'Scrapy: Diferença entre .get() e .getall()',
                'description': 'Dado o HTML abaixo, demonstre a diferença entre .get() e .getall():\n\nHTML:\n<div class="precos">\n  <span>R$ 10,00</span>\n  <span>R$ 20,00</span>\n  <span>R$ 30,00</span>\n</div>\n\nEscreva o código para:\n1. Pegar apenas o primeiro preço com .get()\n2. Pegar todos os preços com .getall()\n3. Explique a diferença em um comentário.',
                'code_template': 'def parse(self, response):\n    # .get() - primeiro preço\n\n    # .getall() - todos os preços\n\n    # Explique a diferença\n',
                'expected_output': '.get()|.getall()|css',
                'difficulty': 1,
            },
            # --- PERGUNTA 5: XPath vs CSS ---
            {
                'title': 'Scrapy: XPath vs CSS Selector',
                'description': 'Dado o HTML abaixo, escreva o código usando CSS Selector e XPath para extrair o nome do produto. Depois explique a diferença.\n\nHTML:\n<div class="produto">\n  <h2>Notebook Gamer</h2>\n  <span class="preco">R$ 4.500,00</span>\n</div>\n\n1. Extraia o nome usando CSS Selector\n2. Extraia o nome usando XPath\n3. Explique a principal diferença entre XPath e CSS no Scrapy (em comentário)',
                'code_template': 'def parse(self, response):\n    # CSS Selector aqui\n\n    # XPath aqui\n\n    # Explique a diferença\n',
                'expected_output': 'css|xpath|h2|get',
                'difficulty': 2,
            },
            {
                'title': 'Scrapy: Seletores CSS e XPath',
                'description': 'Dado o HTML abaixo, extraia o preço do produto usando CSS Selector e XPath. Explique quando usar cada um.\n\nHTML:\n<div class="card">\n  <h3>Mouse Gamer</h3>\n  <p class="valor">R$ 250,00</p>\n</div>\n\n1. Extraia o preço com CSS Selector\n2. Extraia o preço com XPath\n3. Explique em comentário quando é melhor usar XPath vs CSS',
                'code_template': 'def parse(self, response):\n    # CSS Selector aqui\n\n    # XPath aqui\n\n    # Quando usar cada um?\n',
                'expected_output': 'css|xpath|valor|get',
                'difficulty': 2,
            },
        ]

        for q_data in scrapy_questions:
            Question.objects.update_or_create(
                title=q_data['title'],
                defaults={
                    'category': 'scrapy',
                    'question_type': 'code',
                    'description': q_data['description'],
                    'code_template': q_data['code_template'],
                    'expected_output': q_data['expected_output'],
                    'difficulty': q_data['difficulty'],
                }
            )
            self.stdout.write(f"  ✓ Scrapy: {q_data['title']}")

        total_python = Question.objects.filter(category='python').count()
        total_scrapy = Question.objects.filter(category='scrapy').count()
        self.stdout.write(self.style.SUCCESS(
            f'\n✅ Total: {total_python} perguntas Python + {total_scrapy} perguntas Scrapy'
        ))
