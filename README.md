# eta20252-test-automation

Projeto de automação de testes end-to-end para o site de demonstração [Sauce Demo](https://www.saucedemo.com/), desenvolvido em **Python** com **pytest**. Os testes utilizam **Selenium WebDriver** com o padrão **Page Object Model (POM)** e incluem também um exemplo com **Playwright**.

## Tecnologias

- [Python](https://www.python.org/) 3.11
- [pytest](https://docs.pytest.org/) `9.0.3`
- [Selenium WebDriver](https://www.selenium.dev/) `4.43.0`
- [Playwright](https://playwright.dev/python/) `1.60.0` (via `pytest-playwright`)

## Estrutura do projeto

```
eta20252-test-automation/
├── pages/                  # Page Objects (padrão POM)
│   ├── BasePage.py         # Classe base: criação do driver e ações comuns
│   ├── LoginPage.py        # Página de login
│   ├── ProductsPage.py     # Listagem de produtos, filtros e carrinho
│   ├── CartPage.py         # Carrinho de compras
│   ├── CheckoutPage.py     # Checkout e validações do formulário
│   └── MenuPage.py         # Menu lateral e logout
└── tests/                  # Casos de teste
    ├── conftest.py         # Fixtures compartilhadas e opção --selected_browser
    ├── pytest.ini          # Configuração de descoberta de testes
    ├── test_1.py           # Erro de login com campos vazios
    ├── test_2.py           # Login com sucesso (Selenium)
    ├── test_2_pw.py        # Login com sucesso (Playwright)
    ├── test_3.py           # Logout via menu
    ├── test_4.py           # Adicionar produto ao carrinho
    ├── test_5.py           # Mensagem de erro no checkout
    └── test_7.py           # Ordenação de produtos por preço (menor → maior)
```

## Cenários de teste

| Arquivo        | Cenário |
|----------------|---------|
| `test_1.py`    | Ao clicar em *Login* sem preencher os campos, exibe a mensagem de erro de usuário obrigatório |
| `test_2.py`    | Login com credenciais válidas redireciona para a página de produtos (Selenium) |
| `test_2_pw.py` | Login com credenciais válidas redireciona para a página de produtos (Playwright) |
| `test_3.py`    | Logout pelo menu lateral retorna à página inicial |
| `test_4.py`    | Adicionar um produto ao carrinho atualiza o badge e reflete o item no carrinho |
| `test_5.py`    | Continuar o checkout sem preencher o nome exibe a mensagem de erro |
| `test_7.py`    | Filtro *Price (low to high)* ordena os produtos corretamente |

## Pré-requisitos

- Python 3.11+
- Navegador Google Chrome instalado (padrão). Firefox e Edge também são suportados.
- Selenium 4.6+ gerencia os drivers automaticamente via Selenium Manager — não é necessário instalar o ChromeDriver manualmente.

## Instalação

1. Clone o repositório e entre no diretório:

   ```bash
   git clone <url-do-repositorio>
   cd eta20252-test-automation
   ```

2. Crie e ative um ambiente virtual:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate      # macOS / Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Instale as dependências:

   ```bash
   pip install pytest selenium playwright pytest-playwright pytest-base-url
   ```

4. (Somente para os testes com Playwright) instale os navegadores do Playwright:

   ```bash
   playwright install
   ```

## Como executar os testes

Executar toda a suíte:

```bash
pytest tests/
```

Executar um arquivo específico:

```bash
pytest tests/test_2.py
```

Executar com saída detalhada:

```bash
pytest tests/ -v
```

### Escolhendo o navegador (Selenium)

Os testes com Selenium rodam no Chrome por padrão. Use a opção `--selected_browser` para trocar de navegador:

```bash
pytest tests/ --selected_browser=firefox
pytest tests/ --selected_browser=edge
```

## Padrão Page Object Model

Cada página do site é representada por uma classe em `pages/`, encapsulando seletores e ações. Todas herdam de `BasePage`, que centraliza a criação do WebDriver e ações comuns (abrir o carrinho, verificar título e URL, fechar o navegador). Os fixtures em `tests/conftest.py` preparam o estado inicial de cada teste — abertura do navegador, login e adição de produto ao carrinho — reaproveitando os Page Objects.
