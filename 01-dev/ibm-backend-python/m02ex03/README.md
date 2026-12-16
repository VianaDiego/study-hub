# Building and Deploying a Web App using Flask
This is the repository for Building and web deploying applications using Flask.

Conectando conceitos de
- HTML
- JS
- Packages e modules
- Python
- Flask

### Entendendo como todas as partes se conectam
Basicamente:
- O arquivo 'server.py' centraliza as chamadas, e redireciona através dos 'routers'.
- O diretório 'maths' foi criado com um único modulo 'mathematics.py' + arquivo '__init__.py' pra centralizar e transformar em um package.
- No module 'mathematics.py' estão definidas as funções para realizar os cálculos.
- No diretório 'templates', o arquivo 'index.html' é a estrutura HTML (página principal) que vai ser usada pelo 'server.py'.
- No diretório 'static', o arquivo 'mywebscript.js' além de fazer os itens do HTML funcionar, vai requisitar ao 'server.py' as funções para calcular.
