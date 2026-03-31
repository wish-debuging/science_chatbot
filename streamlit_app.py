import streamlit as st

st. title("양자역학 학습 챗봇")

name = "이용자님"
topic = "양자역학"

st.write("안녕하세요")
st.write(name)
st.write("오늘의 주제는", topic)

user_input = st.text_input("질문을 입력하세요:")

def make_reply(question):
    if "양자" in question and ("법칙" in question or "역학" in question):
        return "양자역학은 미시 세계에서 물질과 에너지의 행동을 설명하는 이론입니다."
    elif "슈뢰딩거" in question or "고양이" in question:
        st.video("https://youtu.be/A2SG7fKjW48?si=k682R9inpzoPpzeP")
        return "슈뢰딩거의 고양이는 양자역학의 불확정성 원리를 설명하기 위한 사고 실험입니다. 삶과 죽음이 동시에 있는 '중첩'이라는 개념을 설명하고자 만든 사고 실험이지만, 실제로 고양이를 구성하는 입자들은 결맞지 않기 때문에 이런 상태는 존재하기 어렵습니다. 자세한 내용은 아래의 영상을 보세요."
    elif "뉴턴" in question and ("누구" in question or "무슨 사람" in question):
        return "뉴턴은 17세기 영국의 물리학자로, 운동 법칙과 중력 법칙을 발견하여 현대 물리학의 기초를 마련한 인물이지만 양자역학이 만들어지기 전의 학자이므로 양자와는 관련이 없습니다."
    else:
        return "질문을 좀 더 구체적으로 입력해 주세요."

if user_input:
    st.write("질문:", user_input)   
    answer = make_reply(user_input)
    st.write("답변:", answer)
st. title("슈뢰딩거의 고양이 상태 퀴즈")
import streamlit as st

st.title("이미지 기반 생각 쓰기 퀴즈")

# ----------------------------------------
# 1. 상태 저장
# ----------------------------------------
if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "solved" not in st.session_state:
    st.session_state.solved = False

# ----------------------------------------
# 2. 문제 안내
# ----------------------------------------
st.write("아래는 전자의 이중 슬릿 실험을 나타낸 그림이다. 이 실험은 전자의 파동성 또는 입자성 중 어떤 것을 나타내는가? 그리고 그렇게 생각한 이유를 3줄 이내로 서술하시오.") 
st.image("전자 이중슬릿.png")
# ----------------------------------------
# 3. 답변 입력
# ----------------------------------------
user_answer = st.text_area("답을 입력하세요:", height=120)
# ----------------------------------------
# 4. 정답 판정 함수
# ----------------------------------------
# 정답 기준: 먼저 파동성, 입자성 둘다 가진다라는 표현이 있어야 함. 그리고, 파동성은 간섭 무늬, 입자성은 벽에 부딪혀 1개로 자국 찍힘
def check_answer(answer):
    answer = answer.strip()
    #핵심 키워드 정리: 이중성, 간섭무늬, 자국 1개
    이중성_keywords = ["이중성", "파동성과 입자성", "파동과 입자", "둘다", "둘 다", "양면성"]
    파동성_keywords = ["간섭무늬", "간섭 무늬", "간섭", "간섭된"]
    입자성_keywords = ["자국 1개", "1개", "하나만", "한 곳", "하나의 위치"]

    has_이중성 = any(word in answer for word in 이중성_keywords)
    has_파동성 = any(word in answer for word in 파동성_keywords)      
    has_입자성 = any(word in answer for word in 입자성_keywords)

    #case 1. 한번에 완전 정답    
    if has_이중성 and has_파동성 and has_입자성:
        return {
            "score": 3.0,
            "case": "correct",   
            "hint": None,
            "feedback": "정답입니다! 전자의 이중성을 잘 알고 있네요. 입자성과 파동성의 이유를 모두 훌륭하게 설명하였습니다."
        }
    
    #case 2. 입자성만 설명한 경우
    elif has_이중성 and has_입자성 and not has_파동성:
        return {
            "score": 2.4,
            "case": "partially correct",   
            "hint": "파동에서는 입자와는 다른 현상이 일어납니다. 특히 2개의 파동이 만날 때, 더 커지고 작아지기도 하는 현상이 있죠. 이 현상을 바탕으로 전자의 파동으로서의 성질을 설명해보세요.",
            "feedback": "입자성에 대한 성질은 좋았습니다. 둘의 차이에 집중해서 서술해보세요."
        }
    
    #case 3. 파동성만 설명한 경우
    elif has_이중성 and has_파동성 and not has_입자성:
        return {
            "score": 2.6,
            "case": "partially correct",   
            "hint": "입자는 공을 모델로 설명합니다. 하나의 입자는 어느 한 순간에 몇 개의 위치를 가지는 가를 바탕으로 전자의 입자성을 설명해보세요.",
            "feedback": "파동성에 대한 성질은 좋았습니다. 둘의 차이에 집중해서 서술해보세요."
        }
    
    #case 4. 이중성만 외워서 쓰고, 이유는 둘다 설명 못 한 경우
    elif has_이중성 and not has_파동성 and not has_입자성:
        return {
            "score": 1.0,
            "case": "partially correct",   
            "hint": "위치를 확실하게 정의할 수 있으면 입자, 그렇지 않으면 파동입니다. 이 입자의 성질과 파동에만 나타나는 현상을 이 실험에 적용해보세요.",
            "feedback": "이중성의 개념은 알고 있지만, 이유에 대한 설명이 부족합니다. 힌트를 참고해서 다시 서술해보세요."
        }
    else:
        return {
            "score": 0.0,
            "case": "incorrect",   
            "hint": "전자는 입자이면서 동시에 파동의 성질도 가지고 있습니다. 입자성은 전자가 벽에 부딪혀 하나의 자국을 남기는 현상으로 설명할 수 있고, 파동성은 전자가 간섭 무늬를 만드는 현상으로 설명할 수 있습니다. 이 실험에서 나타나는 전자의 성질을 바탕으로 답변을 작성해보세요.",
            "feedback": "핵심 개념부터 다시 정리해봅시다!"
        }
# ----------------------------------------
# 5. 제출 버튼과 힌트주기
# ----------------------------------------
if st.button("제출"):
    st.session_state.attempts += 1
        
    result = check_answer(user_answer)
        
    st.write(f"제출 횟수: {st.session_state.attempts}")
    st.write(f"점수: {result['score']}점")
    st.write(f"피드백: {result['feedback']}")

    if result["case"] == "correct": 
            st.success("축하합니다! 완전 정답입니다!")
    else:
            st.warning("힌트")
            st.write(result["hint"])
# ----------------------------------------
# 6. 다시 시작 버튼
# ----------------------------------------
if st.button("다시 시작"):
    st.session_state.attempts = 0
    st.rerun()
    
