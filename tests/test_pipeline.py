import pandas as pd
import pytest
import re

#  Carrega o CSV uma vez por módulo e disponibiliza como fixture
@pytest.fixture(scope="module")
def df():
    return pd.read_csv("dados/exemplo.csv")

#  Verifica se as colunas do arquivo estão corretas
def test_schema_colunas(df):
    assert list(df.columns) == ['id', 'nome', 'email', 'idade'], "As colunas estão diferentes do esperado."

#  Garante que nenhum campo esteja nulo em nenhuma linha
def test_nenhum_campo_nulo(df):
    nulos = df.isnull().sum()
    assert nulos.sum() == 0, f"Existem campos nulos:\n{nulos[nulos > 0]}"

#  Verifica se os e-mails seguem o padrão válido usando expressão regular
def test_email_regex_valido(df):
    regex = r"[^@]+@[^@]+\\.[^@]+"  # e.g., nome@dominio.com
    for i, email in df['email'].dropna().items():
        assert re.match(regex, email), f"E-mail inválido na linha {i + 2}: {email}"

#  Verifica se todas as idades (quando informadas) são maiores que zero
def test_idade_maior_que_zero(df):
    assert (df['idade'].dropna() > 0).all(), "Existem idades menores ou iguais a zero."

#  Garante que a coluna idade é do tipo numérico
def test_idade_tipo_numerico(df):
    assert pd.api.types.is_numeric_dtype(df['idade']), "A coluna 'idade' não é numérica."

#  Verifica se todos os IDs são únicos (sem duplicatas)
def test_id_unico(df):
    assert df['id'].is_unique, "Existem IDs duplicados."

#  Verifica se o número total de registros é o esperado (6 linhas)
def test_qtd_linhas_esperada(df):
    assert len(df) == 6, f"A quantidade de registros esperada era 6, mas foram encontrados {len(df)}."

#  Garante que nenhum valor de idade exceda 120 anos
def test_idade_maxima_aceita(df):
    assert df['idade'].dropna().max() <= 120, "Existe idade acima de 120 anos."
