import streamlit as st

from modelos.comum import selecionar_aluno


def Delete(cursor, conexao):
    id_aluno = selecionar_aluno(cursor, "Aluno a remover")
    if id_aluno is None:
        return

    with st.form(f"form_remocao_{id_aluno}"):
        confirmado = st.checkbox("Confirmo que desejo remover este aluno",
                                 key=f"confirma_{id_aluno}")
        enviado = st.form_submit_button("Remover Aluno")

    if enviado:
        if not confirmado:
            st.warning("Marque a confirmação antes de remover.")
            return
        cursor.execute("DELETE FROM alunos WHERE id = %s", (id_aluno,))
        conexao.commit()
        st.session_state['mensagem'] = "Aluno removido com sucesso!"
        st.rerun()
