import pandas as pd
import streamlit as st

COLUNAS = ["ID", "Nome", "Profissão", "Nascimento", "Sexo", "Peso (kg)",
           "Altura (m)", "Nacionalidade", "Curso Preferido"]


def Read(cursor, conexao):
    st.markdown("#### Relatório de Alunos Matriculados")
    cursor.execute(
        "SELECT a.id, a.nome, a.profissao, a.nascimento, a.sexo, a.peso, a.altura, "
        "a.nacionalidade, c.nome FROM alunos a "
        "LEFT JOIN cursos c ON c.idcurso = a.cursopreferido ORDER BY a.id")
    resultado = cursor.fetchall()

    if not resultado:
        st.info("Nenhum aluno cadastrado.")
        return

    df = pd.DataFrame(resultado, columns=COLUNAS)
    # Data no padrão brasileiro (DD/MM/AAAA), apenas na exibição
    df["Nascimento"] = df["Nascimento"].map(
        lambda d: d.strftime("%d/%m/%Y") if pd.notna(d) else "")
    df[["Peso (kg)", "Altura (m)"]] = df[["Peso (kg)", "Altura (m)"]].astype(float)

    st.dataframe(df, hide_index=True,
                 column_config={
                     "Peso (kg)": st.column_config.NumberColumn(format="%.2f"),
                     "Altura (m)": st.column_config.NumberColumn(format="%.2f"),
                 })
    st.caption(f"Total de alunos: {len(df)}")
