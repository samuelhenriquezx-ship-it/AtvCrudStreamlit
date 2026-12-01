"""Funções usadas por mais de um módulo."""
from datetime import date

import streamlit as st

SEXOS = {'M': 'Masculino', 'F': 'Feminino'}


def listar_cursos(cursor):
    cursor.execute("SELECT idcurso, nome FROM cursos ORDER BY nome")
    return dict(cursor.fetchall())


def selecionar_aluno(cursor, rotulo):
    """Mostra a lista de alunos e devolve o id escolhido (ou None)."""
    cursor.execute("SELECT id, nome FROM alunos ORDER BY nome")
    alunos = dict(cursor.fetchall())
    if not alunos:
        st.info("Nenhum aluno cadastrado.")
        return None
    return st.selectbox(rotulo, list(alunos),
                        format_func=lambda i: f"{alunos[i]} (ID {i})")


def campos_aluno(cursos, chave, atual=None):
    """Desenha os campos do formulário e devolve os valores na ordem das colunas."""
    nome0, prof0, nasc0, sexo0, peso0, alt0, nac0, curso0 = atual or (
        '', '', None, None, None, None, 'Brasil', None)

    nome = st.text_input("Nome", value=nome0, max_chars=30, key=f"nome_{chave}")
    profissao = st.text_input("Profissão", value=prof0 or '', max_chars=20,
                              key=f"prof_{chave}")
    nascimento = st.date_input("Nascimento", value=nasc0, format="DD/MM/YYYY",
                               min_value=date(1900, 1, 1), max_value=date.today(),
                               key=f"nasc_{chave}")
    opcoes_sexo = [None, *SEXOS]
    sexo = st.selectbox("Sexo", opcoes_sexo, index=opcoes_sexo.index(sexo0),
                        format_func=lambda s: SEXOS.get(s, "Não informado"),
                        key=f"sexo_{chave}")
    peso = st.number_input("Peso (kg)", min_value=0.0, max_value=999.99,
                           value=None if peso0 is None else float(peso0),
                           step=0.1, format="%.2f", key=f"peso_{chave}")
    altura = st.number_input("Altura (m)", min_value=0.0, max_value=9.99,
                             value=None if alt0 is None else float(alt0),
                             step=0.01, format="%.2f", key=f"alt_{chave}")
    nacionalidade = st.text_input("Nacionalidade", value=nac0 or '', max_chars=20,
                                  key=f"nac_{chave}")
    opcoes_curso = [None, *cursos]
    curso = st.selectbox("Curso preferido", opcoes_curso,
                         index=opcoes_curso.index(curso0),
                         format_func=lambda c: cursos.get(c, "Nenhum"),
                         key=f"curso_{chave}")

    return (nome.strip(), profissao.strip() or None, nascimento, sexo, peso,
            altura, nacionalidade.strip() or None, curso)
