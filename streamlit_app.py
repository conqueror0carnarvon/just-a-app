import streamlit as st

st.title("🎈 :rainbow[OKAY..]")
st.write(
    ":rainbow[I want to go home]"
)
st.title("HALOOO")
st.image("https://cdn.mos.cms.futurecdn.net/v2/t:0,l:457,cw:1182,ch:1182,q:80,w:1182/gHfBJ6FBHKnLbW36hEDvgV.png")
st.success("what am i doing here..")
st.info("what time is it now")
st.markdown("""- first
- second
- third""")

st.title("plz I want to go back home")
st.header("I have been here over 10 hours")
st.subheader("when can i go")

st.latex(r"E = mc^2")
st.warning("It's warning")
st.error("This massage will be appeared when something is going wrong")
import pandas as pd
df = pd.DataFrame({"lat" : [37.5], "lon" : [127.0]})
st.map(df, zoom=14)
st.link_button("NAVER", 'https://www.naver.com')

st.code("""
import streamlit as st
st.title("nooo")
""", language = "python")

level = st.slider("something?", 0, 1000, 0)
st.write("nope", level)
# 드롭다운에서 하나 선택
color = st.selectbox("좋아하는 색을 선택하세요", ["빨강", "초록", "파랑"])
st.write("선택한 색상:", color)

# 여러 개 선택
subjects = st.multiselect("관심 있는 과목을 선택하세요", ["수학", "영어", "과학"])
st.write("선택한 과목:", subjects)
# 체크 여부에 따라 분기
agree = st.checkbox("위 조건에 동의합니다")
if agree:
    st.write("감사합니다! 계속 진행합니다.")

# 정수 혹은 실수 입력
age = st.number_input("나이를 입력하세요", min_value=0, max_value=120, step=1)
st.write("입력된 나이:", age)

# 한 줄 텍스트 입력
name = st.text_input("이름을 입력하세요")
st.write("입력된 이름:", name)

# 여러 줄 텍스트 입력
feedback = st.text_area("의견을 입력하세요")
st.write("입력된 의견:", feedback)

# 버튼 클릭 여부에 따라 실행
if st.button("클릭하세요"):
    st.write("버튼이 클릭되었습니다!")

# 카메라로 사진 촬영
image_data = st.camera_input("사진을 찍어보세요")
if image_data:
    st.image(image_data)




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

