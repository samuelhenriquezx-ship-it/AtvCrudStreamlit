import streamlit as st

from modelos.comum import campos_aluno, listar_cursos


def Create(cursor, conexao):
    cursos = listar_cursos(cursor)

    with st.form("form_cadastro"):
        dados = campos_aluno(cursos, "novo")
        enviado = st.form_submit_button("Cadastrar Aluno")

    if enviado:
        if not dados[0]:
            st.warning("Informe o nome do aluno.")
            return
        cursor.execute(
            "INSERT INTO alunos (nome, profissao, nascimento, sexo, peso, altura, "
            "nacionalidade, cursopreferido) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
            dados)
        conexao.commit()
        st.success(f"Aluno {dados[0]} cadastrado com sucesso!")
