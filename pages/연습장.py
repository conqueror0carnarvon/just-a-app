import streamlit as st
import numpy as np

st.set_page_config(page_title="틱택토 게임", page_icon="🎮", layout="centered")

st.title("🎮 틱택토 게임 (Tic-Tac-Toe)")

# 세션 상태 초기화
if "board" not in st.session_state:
    st.session_state.board = np.full((3, 3), "")
    st.session_state.current_player = "X"
    st.session_state.winner = None

def check_winner(board):
    # 가로/세로 검사
    for i in range(3):
        if board[i,0] == board[i,1] == board[i,2] != "":
            return board[i,0]
        if board[0,i] == board[1,i] == board[2,i] != "":
            return board[0,i]
    # 대각선 검사
    if board[0,0] == board[1,1] == board[2,2] != "":
        return board[0,0]
    if board[0,2] == board[1,1] == board[2,0] != "":
        return board[0,2]
    return None

# 보드 UI
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        if cols[j].button(st.session_state.board[i,j] or " ", key=f"{i}-{j}", use_container_width=True):
            if st.session_state.board[i,j] == "" and st.session_state.winner is None:
                st.session_state.board[i,j] = st.session_state.current_player
                winner = check_winner(st.session_state.board)
                if winner:
                    st.session_state.winner = winner
                elif "" not in st.session_state.board:
                    st.session_state.winner = "무승부"
                else:
                    st.session_state.current_player = "O" if st.session_state.current_player == "X" else "X"

# 결과 출력
if st.session_state.winner:
    if st.session_state.winner == "무승부":
        st.success("😮 무승부입니다!")
    else:
        st.success(f"🎉 플레이어 {st.session_state.winner} 승리!")

else:
    st.info(f"👉 현재 차례: {st.session_state.current_player}")

# 재시작 버튼
if st.button("🔄 다시 시작하기"):
    st.session_state.board = np.full((3, 3), "")
    st.session_state.current_player = "X"
    st.session_state.winner = None
    st.rerun()
