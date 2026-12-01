import mysql.connector
import streamlit as st

from modelos.create import Create
from modelos.delete import Delete
from modelos.read import Read
from modelos.update import Update


def conectar():
    return mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='',
        database='cadastro'
    )


def main():
    st.title("Sistema de Cadastro de Alunos")

    menu = ['Cadastrar Novo Aluno', 'Consultar Alunos',
            'Editar Cadastro', 'Remover Aluno', 'Sair']
    choice = st.sidebar.selectbox("Escolha uma opção", menu)

    if choice == 'Sair':
        st.write("Programa encerrado.")
        st.stop()

    try:
        conexao = conectar()
    except mysql.connector.Error as erro:
        st.error(f"Não foi possível conectar ao banco de dados: {erro}")
        st.stop()

    cursor = conexao.cursor()
    try:
        # Mensagem guardada antes de recarregar a página
        if 'mensagem' in st.session_state:
            st.success(st.session_state.pop('mensagem'))

        st.subheader(choice)
        if choice == 'Cadastrar Novo Aluno':
            Create(cursor, conexao)
        elif choice == 'Consultar Alunos':
            Read(cursor, conexao)
        elif choice == 'Editar Cadastro':
            if st.radio("Deseja ver a lista antes de editar?", ('Sim', 'Não')) == 'Sim':
                Read(cursor, conexao)
            Update(cursor, conexao)
        elif choice == 'Remover Aluno':
            Delete(cursor, conexao)
    finally:
        cursor.close()
        conexao.close()


if __name__ == '__main__':
    main()
