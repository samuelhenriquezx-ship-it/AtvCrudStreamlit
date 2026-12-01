import streamlit as st

from modelos.comum import campos_aluno, listar_cursos, selecionar_aluno


def Update(cursor, conexao):
    id_aluno = selecionar_aluno(cursor, "Aluno a editar")
    if id_aluno is None:
        return

    cursor.execute(
        "SELECT nome, profissao, nascimento, sexo, peso, altura, nacionalidade, "
        "cursopreferido FROM alunos WHERE id = %s", (id_aluno,))
    atual = cursor.fetchone()
    cursos = listar_cursos(cursor)

    with st.form(f"form_edicao_{id_aluno}"):
        dados = campos_aluno(cursos, id_aluno, atual)
        enviado = st.form_submit_button("Salvar Alterações")

    if enviado:
        if not dados[0]:
            st.warning("Informe o nome do aluno.")
            return
        cursor.execute(
            "UPDATE alunos SET nome = %s, profissao = %s, nascimento = %s, sexo = %s, "
            "peso = %s, altura = %s, nacionalidade = %s, cursopreferido = %s "
            "WHERE id = %s", (*dados, id_aluno))
        conexao.commit()
        st.session_state['mensagem'] = "Cadastro do aluno atualizado com sucesso!"
        st.rerun()
