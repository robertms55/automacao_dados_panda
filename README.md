# Fábrica de Testes - Pipeline de Dados

Este projeto contém testes automatizados para validar dados contidos em um arquivo `.csv`.

## Como usar

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Execute os testes:
```bash
pytest --tb=short -v --html=report.html
```

## Validações realizadas:
- Schema de colunas
- Campos obrigatórios
- Tipos de dados
- Unicidade de ID
- Expressões regulares para e-mail
- Intervalos válidos para idade

## Resultados
- Será gerado ao final da execução do script um relatorio em HTLM com os resulstados dos tests.